#!/usr/bin/env python3
"""Execute one decoded same-state grasp fork and its recovery in adapted MuJoCo."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mujoco
import numpy as np
from PIL import Image
from scipy.spatial.transform import Rotation

from build_fineart_atomic_counterfactuals import RATE, digest, restore, robot_indices, save_json, sha256
from build_fineart_object_forks import execute, store_clip
from fineart_action_protocol import decode_carriage, format_command, parse_arm, parse_response, serialize_response, validate_context
from fineart_atomic_observations import PickPlaceEvidence
from retarget_fineart_complete_tasks import ik
from robot_profile import profile_identity

CAMERAS = ("cam_high", "cam_low", "cam_left_wrist", "cam_right_wrist")
FRAME = "fineart_trossen_world"
URDF_TCP_X_M = .156062


def tcp_offset(model, arm):
    return np.array([URDF_TCP_X_M, 0., 0.]) - model.site(f"follower_{arm}_ee_site").pos


def world_origin(model):
    return model.body("follower_right_base_link").pos


def observation(model, checkpoint, qidx):
    data = restore(model, checkpoint)
    mujoco.mj_forward(model, data)
    state = {}
    for arm, jaw in (("left", 6), ("right", 13)):
        site = data.site(f"follower_{arm}_ee_site")
        rotation = site.xmat.reshape(3, 3)
        tcp = site.xpos + rotation @ tcp_offset(model, arm) - world_origin(model)
        state[arm] = {
            "position_mm": np.round(tcp * 1000, 2).tolist(),
            "quaternion_xyzw": np.round(Rotation.from_matrix(rotation).as_quat(), 6).tolist(),
            "carriage_mm": round(np.clip(data.qpos[qidx[jaw]] * 1000, 0., 44.), 2),
        }
    return state


def plan(active_steps, ticks, state, arm="right"):
    effectors = ("left", "right")
    steps = [{name: step if name == arm else ["wait"] for name in effectors} for step in active_steps]
    response = {"progress": None, "steps": steps}
    return {
        "state": state,
        "action_profile": profile_identity(),
        "control": {"source_fps": RATE, "step_ticks": ticks},
        "command_frame": FRAME,
    }, serialize_response(response)


def decode_controls(model, checkpoint, qidx, act, context, action, arm="right"):
    """Decode one active arm's move, grip and wait commands at the fixed clock."""
    response = parse_response(action)
    validate_context(response, context)
    data = restore(model, checkpoint)
    target = data.ctrl[act].copy()
    idle = "left" if arm == "right" else "right"
    first_joint = 7 if arm == "right" else 0
    arm_slice = slice(first_joint, first_joint + 6)
    jaw_index = arm_slice.stop
    pose = context["state"][arm]
    rotation = Rotation.from_quat(pose["quaternion_xyzw"]).as_matrix()
    position = (np.array(pose["position_mm"], dtype=float) / 1000
                + world_origin(model) - rotation @ tcp_offset(model, arm))
    jaw = pose["carriage_mm"]
    controls = []
    for step, ticks in zip(response["steps"], context["control"]["step_ticks"], strict=True):
        if step[idle] != ["wait"]:
            raise ValueError("This recipe requires one idle arm")
        end_position = position.copy()
        for kind, axis, value in parse_arm(step[arm], effector=arm):
            if kind == "move":
                end_position["xyz".index(axis)] += value / 1000
            elif kind not in {"grip", "wait"}:
                raise ValueError(f"Unsupported command in single-arm recipe: {kind}")
        end_jaw = decode_carriage(jaw, step[arm], effector=arm)
        for alpha in np.linspace(0, 1, ticks + 1)[1:]:
            if np.any(position != end_position):
                point = position + alpha * (end_position - position)
                solved, fit = ik(model, data, arm, point, rotation, retry=False)
                if not fit["converged"]:
                    raise ValueError(f"Active arm IK failed: {fit}")
                data.qpos[qidx[arm_slice]] = solved
                target[arm_slice] = solved
            target[jaw_index] = (jaw + alpha * (end_jaw - jaw)) / 1000
            controls.append(target.copy())
        position, jaw = end_position, end_jaw
    return np.array(controls)


def command(kind, axis, value):
    value = format_command(kind, axis, value)
    if value is None:
        raise ValueError("Expected nonzero pilot intervention")
    return value


def render(model, checkpoint, out, key, renderer):
    data = restore(model, checkpoint)
    mujoco.mj_forward(model, data)
    files = {}
    for camera in CAMERAS:
        renderer.update_scene(data, camera=camera)
        path = Path("images") / f"sim_{key}_{camera}.jpg"
        Image.fromarray(renderer.render()).save(out / path, quality=90)
        files[camera] = path.as_posix()
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    dataset_path = args.source / "dataset.json"
    source = json.loads(dataset_path.read_text())
    op = source["operations"][0]
    grasp = next(stage for stage in op["stages"] if stage["stage"] == "grasp")
    model_path = Path(source["model_path"])
    archive_path = args.source / "rollouts.npz"
    if sha256(model_path) != source["model_sha256"] or sha256(archive_path) != source["rollouts_sha256"]:
        raise ValueError("Unexpected model or rollout archive")
    model = mujoco.MjModel.from_binary_path(str(model_path))
    base_displacement = model.body("follower_left_base_link").pos - world_origin(model)
    if not np.allclose(base_displacement, [0., .915, 0.], atol=1e-8, rtol=0):
        raise ValueError("Adapted robot bases do not match the FineART frame")
    with np.load(archive_path) as archive:
        start = archive[grasp["checkpoint_key"]]
        jaw_goal = round(float(archive[grasp["nominal"]["controls_key"]][-1, 13]) * 1000, 2)
        suffix_controls = {
            stage["stage"]: archive[stage["nominal"]["controls_key"]]
            for stage in op["stages"] if stage["stage"] in ("insert", "release", "return")
        }
    if digest(start) != grasp["checkpoint_sha256"]:
        raise ValueError("Unexpected checkpoint")
    manifest_path = Path(source["source_manifest"])
    if sha256(manifest_path) != source["source_manifest_sha256"]:
        raise ValueError("Unexpected source manifest")
    manifest = json.loads(manifest_path.read_text())
    run_dir = Path(manifest["parent_run"])
    states_path = run_dir / "states.npz"
    if sha256(states_path) != manifest["parent_states_sha256"]:
        raise ValueError("Unexpected adapted parent states")
    with np.load(states_path) as archive:
        initial_pose = archive["qpos"][op["nominal_control_interval"][0] - 1]
    with np.load(Path(manifest["prepared"]) / "source_references.npz") as archive:
        home = archive["states"][0]
    audit = json.loads((run_dir / "audit.json").read_text())
    gate = json.loads((run_dir / "independent_validation.json").read_text())
    spec = next(stage for stage in manifest["recipe"]["stages"] if stage["id"] == "grasp")
    evidence = PickPlaceEvidence(model, op["object"], op["arm"], initial_pose, home,
                                 audit["kinematic_grasp_plan"][0]["planned_target_cell_m"],
                                 gate["bin_interior_xy_bounds_m"])
    qidx, _, _, act = robot_indices(model)
    contacts = np.ones((model.ngeom, model.ngeom), dtype=bool)
    nsteps = round(1 / (RATE * model.opt.timestep))
    if not np.isclose(nsteps * model.opt.timestep * RATE, 1., atol=1e-10, rtol=0):
        raise ValueError("Physics and command clocks are incompatible")
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "images").mkdir(exist_ok=True)
    initial = observation(model, start, qidx)
    closing = command("grip", None, jaw_goal - initial["right"]["carriage_mm"])
    lift = ["move z +130.0"]
    counters = {}
    arrays = {"shared_start": start}

    def simulate(label, checkpoint, action_plan):
        context, action = action_plan
        controls = decode_controls(model, checkpoint, qidx, act, context, action)
        run, result = execute(model, checkpoint, controls, act, evidence, contacts, spec, nsteps)
        if run is None:
            raise ValueError(f"{label} invalid: {result}")
        print(label, result["goal"]["passed"], result["terminal_observation"], flush=True)
        row = store_clip(arrays, label, model, checkpoint, controls, run, result)
        return {"context": context, "action": action, **row}, run["terminal_state"]

    def recover(checkpoint, axis):
        state = observation(model, checkpoint, qidx)
        now = state["right"]
        origin = initial["right"]
        lower = command("move", "z", origin["position_mm"][2] - now["position_mm"][2])
        index = "xyz".index(axis)
        align = command("move", axis, origin["position_mm"][index] - now["position_mm"][index])
        opening = command("grip", None, 44. - now["carriage_mm"])
        context = plan([[align, opening], [lower], [closing], lift], [30, 56, 36, 60], state)
        return simulate("recovery", checkpoint, context)

    nominal, nominal_end = simulate("nominal", start, plan([["move y +0.1"], [closing], lift], [30, 36, 60], initial))
    if not nominal["goal"]["passed"]:
        raise RuntimeError("Decoded nominal did not lift and hold the object")
    candidates = [("x", value) for value in (-60., 60., -48., 48.)]
    candidates.extend(("y", value) for value in (-65., 65.))
    for offset in candidates:
        attempt_key = f"spatial_{offset[0]}_{offset[1]:g}"
        try:
            negative, failed_end = simulate("negative", start, plan(
                [[command("move", *offset)], [closing], lift], [30, 36, 60], initial))
            measurement = negative["terminal_observation"]
            drift = np.linalg.norm(np.subtract(measurement["object_xyz_m"], evidence.origin))
            if negative["goal"]["passed"] or measurement["robot_object_contact"] or drift > .005:
                raise ValueError("Counterfactual did not isolate a missed grasp")
            recovery, recovered_end = recover(failed_end, offset[0])
            if not recovery["goal"]["passed"]:
                raise ValueError("Decoded recovery did not lift and hold the object")
        except ValueError as exc:
            counters[attempt_key] = str(exc)
            continue
        counters[attempt_key] = "accepted"
        break
    else:
        raise RuntimeError(f"No accepted decoded counterfactual: {counters}")

    suffix_results = {}
    for label, checkpoint in (("nominal", nominal_end), ("recovery", recovered_end)):
        suffix_results[label] = {}
        for stage, controls in suffix_controls.items():
            stage_spec = next(item for item in manifest["recipe"]["stages"] if item["id"] == stage)
            run, result = execute(model, checkpoint, controls, act, evidence, contacts, stage_spec, nsteps)
            if run is None:
                suffix_results[label][stage] = result
                break
            print(f"{label}_{stage}", result["goal"]["passed"], result["terminal_observation"], flush=True)
            suffix_results[label][stage] = store_clip(arrays, f"{label}_suffix_{stage}", model, checkpoint,
                                                      controls, run, result)
            if not result["goal"]["passed"]:
                break
            checkpoint = run["terminal_state"]

    viewpoints = {}
    endpoints = [("start", start), ("nominal_end", nominal_end),
                 ("negative_end", failed_end), ("recovery_end", recovered_end)]
    for label, result in suffix_results.items():
        returned = result.get("return", {})
        if returned.get("goal", {}).get("passed"):
            endpoints.append((f"{label}_placed", arrays[returned["end_state_key"]]))
    with mujoco.Renderer(model, height=360, width=640) as renderer:
        for key, checkpoint in endpoints:
            viewpoints[key] = render(model, checkpoint, args.out, key, renderer)
    for key, checkpoint in endpoints:
        data = restore(model, checkpoint)
        point = evidence.observe(data.qpos, data.qvel)
        object_position_cm = (np.asarray(point["object_xyz_m"]) - world_origin(model)) * 100
        viewpoints[key] = {"images": viewpoints[key], "state": observation(model, checkpoint, qidx),
                           "object_position_trossen_cm": object_position_cm.tolist(),
                           "measurement": point, "checkpoint_sha256": digest(checkpoint)}
    if nominal["start_sha256"] != negative["start_sha256"] or recovery["start_sha256"] != negative["end_sha256"]:
        raise RuntimeError("Fork or recovery lost exact checkpoint identity")
    np.savez_compressed(args.out / "sim_grasp_trace.npz", **arrays)
    save_json(args.out / "sim_grasp_run.json", {
        "scope": "adapted_simulation_only", "command_frame": FRAME, "tier": "adapted_preview",
        "robot_frame_mapping": {"right_base_native_m": world_origin(model).tolist(),
                                "native_to_trossen_axes": "identity",
                                "right_tcp_offset_local_m": tcp_offset(model, "right").tolist(),
                                "left_tcp_offset_local_m": tcp_offset(model, "left").tolist(),
                                "contact_measurement_frame": "adapted_mujoco_world"},
        "source_episode": source["source_episode"], "split_group": source["split_group"],
        "source_task_control_interval": op["source_task_control_interval"], "parent_control_interval": grasp["parent_control_interval"],
        "fork_group_id": grasp["fork_group_id"], "attempts": counters,
        "selected_intervention": {"type": "spatial_offset", "axis": offset[0], "distance_mm": offset[1]},
        "branches": {"nominal": nominal, "negative": negative, "recovery": recovery},
        "viewpoints": viewpoints, "goal_spec": spec["checks"], "goal_consecutive": spec["consecutive"],
        "follow_on": suffix_results, "follow_on_control_source": "accepted_simulation_joint_targets",
        "model_sha256": source["model_sha256"], "input_rollouts_sha256": source["rollouts_sha256"],
        "input_dataset_sha256": sha256(dataset_path), "input_manifest_sha256": sha256(manifest_path),
        "script_sha256": sha256(Path(__file__)),
        "trace_sha256": sha256(args.out / "sim_grasp_trace.npz"),
        "mujoco_version": mujoco.__version__, "substeps": nsteps, "seed": None,
    })


if __name__ == "__main__":
    main()
