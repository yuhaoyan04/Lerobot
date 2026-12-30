#!/usr/bin/env python3
"""Generate reviewable grasp and release forks from audited FineART checkpoints."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mujoco
import numpy as np

from build_fineart_atomic_counterfactuals import digest, restore, robot_indices, save_json, sha256
from build_fineart_object_forks import execute, store_clip
from fineart_atomic_observations import PickPlaceEvidence
from run_fineart_guide_grasp import FRAME, RATE, command, decode_controls, observation, plan, render, world_origin


def load_inputs(source_dir):
    source = json.loads((source_dir / "dataset.json").read_text())
    paths = ((source_dir / "rollouts.npz", source["rollouts_sha256"]),
             (Path(source["model_path"]), source["model_sha256"]),
             (Path(source["source_manifest"]), source["source_manifest_sha256"]))
    for path, expected in paths:
        if sha256(path) != expected:
            raise ValueError(f"Changed source artifact: {path}")
    manifest = json.loads(paths[2][0].read_text())
    parent = Path(manifest["parent_run"])
    if sha256(parent / "states.npz") != manifest["parent_states_sha256"]:
        raise ValueError("Parent states changed")
    with np.load(parent / "states.npz") as archive:
        poses = archive["qpos"]
    with np.load(Path(manifest["prepared"]) / "source_references.npz") as archive:
        home = archive["states"][0]
    audit = json.loads((parent / "audit.json").read_text())
    gate = json.loads((parent / "independent_validation.json").read_text())
    model = mujoco.MjModel.from_binary_path(str(paths[1][0]))
    if not np.allclose(model.body("follower_left_base_link").pos - world_origin(model), [0, .915, 0],
                       atol=1e-8, rtol=0):
        raise ValueError("Base offset differs from the action profile")
    return source, manifest, paths[0][0], model, poses, home, audit, gate


def grip_delta(target, current):
    difference = round(target - current, 2)
    return [command("grip", None, difference)] if difference else ["wait"]


def batch(dataset_dir, out):
    source, manifest, archive_path, model, poses, home, audit, gate = load_inputs(dataset_dir)
    source_episode = source["source_episode"]
    qidx, _, _, actuators = robot_indices(model)
    substeps = round(1. / (RATE * model.opt.timestep))
    if not np.isclose(substeps * model.opt.timestep * RATE, 1., atol=1e-10, rtol=0):
        raise ValueError("Incompatible control schedule")
    contacts = np.ones((model.ngeom, model.ngeom), dtype=bool)
    specs = {spec["id"]: spec for spec in manifest["recipe"]["stages"]}
    folder = out / str(source_episode)
    (folder / "images").mkdir(parents=True, exist_ok=True)
    arrays, groups, rejected = {}, [], []

    with np.load(archive_path) as archive, mujoco.Renderer(model, height=360, width=640) as renderer:
        for op in source["operations"]:
            number, arm = op["operation"], op["arm"]
            jaw = 13 if arm == "right" else 6
            initial = poses[op["nominal_control_interval"][0] - 1]
            evidence = PickPlaceEvidence(model, op["object"], arm, initial, home,
                                         audit["kinematic_grasp_plan"][number - 1]["planned_target_cell_m"],
                                         gate["bin_interior_xy_bounds_m"])
            stages = {stage["stage"]: stage for stage in op["stages"]}
            saved = {name: archive[stage["nominal"]["controls_key"]] for name, stage in stages.items()}
            closed = round(float(saved["grasp"][-1, jaw]) * 1000, 2)
            for stage_name in ("grasp", "release"):
                stage = stages[stage_name]
                fork = f"ep{source_episode}_t{number}_{stage_name}_v1"
                checkpoint = archive[stage["checkpoint_key"]]
                if digest(checkpoint) != stage["checkpoint_sha256"]:
                    raise ValueError(f"Changed checkpoint: {fork}")
                initial_state = observation(model, checkpoint, qidx)
                initial_arm = initial_state[arm]
                initial_xyz = initial_arm["position_mm"]
                start_carriage = initial_arm["carriage_mm"]
                traces = {fork + "_shared_start": checkpoint}

                def action_branch(role, start, steps, ticks):
                    state = observation(model, start, qidx)
                    context, action = plan(steps, ticks, state, arm)
                    controls = decode_controls(model, start, qidx, actuators, context, action, arm)
                    run, outcome = execute(model, start, controls, actuators, evidence, contacts, specs[stage_name], substeps)
                    if run is None:
                        raise ValueError(f"{role} rejected by physics checks: {outcome}")
                    clip = store_clip(traces, f"{fork}_{role}", model, start, controls, run, outcome)
                    return {**clip, "context": context, "action": action}, run["terminal_state"]

                try:
                    if stage_name == "grasp":
                        initial_native_z = restore(model, checkpoint)
                        mujoco.mj_kinematics(model, initial_native_z)
                        start_z = initial_native_z.site(f"follower_{arm}_ee_site").xpos[2]
                        end_z = stage["nominal"]["terminal_observation"]["ee_xyz_m"][2]
                        lift_mm = max(41., min(130., (end_z - start_z) * 1000 + 2.))
                        close = grip_delta(closed, start_carriage)
                        if source_episode == 36743 and number == 1:
                            lift = command("move", "z", 130.)
                            positive_steps = [["move y +0.1"], close, [lift]]
                            negative_steps = [["move y -65.0"], close, [lift]]
                            ticks = [30, 36, 60]
                            intervention = "wrong_lateral_offset"
                        else:
                            lift = command("move", "z", lift_mm)
                            positive_steps = [close, [lift]]
                            negative_steps = [grip_delta(44., start_carriage), [lift]]
                            ticks = [36, 52]
                            intervention = "lift_with_open_jaws"
                        nominal, nominal_end = action_branch("nominal", checkpoint, positive_steps, ticks)
                        negative, fail_end = action_branch("negative", checkpoint, negative_steps, ticks)
                        fail_arm = observation(model, fail_end, qidx)[arm]
                        lower = [command("move", "z", initial_xyz[2] - fail_arm["position_mm"][2])]
                        if intervention == "wrong_lateral_offset":
                            shift = command("move", "y", initial_xyz[1] - fail_arm["position_mm"][1])
                            align = [shift] + [cmd for cmd in grip_delta(44., fail_arm["carriage_mm"]) if cmd != "wait"]
                            recovery, recovered = action_branch("recovery", fail_end, [align, lower, grip_delta(closed, 44.), [lift]],
                                                                [30, 56, 36, 60])
                        else:
                            recovery, recovered = action_branch("recovery", fail_end,
                                                                [lower, grip_delta(closed, fail_arm["carriage_mm"]), [lift]],
                                                                [48, 36, 52])
                        failed = negative["terminal_observation"]
                        drift = np.linalg.norm(np.asarray(failed["object_xyz_m"]) - evidence.origin)
                        if failed["robot_object_contact"] or drift > .005:
                            raise ValueError("Missed-grasp outcome moved the object or retained contact")
                    else:
                        lift = "move z +60.0"
                        nominal, nominal_end = action_branch("nominal", checkpoint,
                                                             [grip_delta(44., start_carriage), [lift]], [45, 42])
                        negative, fail_end = action_branch("negative", checkpoint,
                                                           [grip_delta(closed, start_carriage), [lift]], [45, 42])
                        fail_arm = observation(model, fail_end, qidx)[arm]
                        lower = [command("move", "z", initial_xyz[2] - fail_arm["position_mm"][2])]
                        recovery, recovered = action_branch("recovery", fail_end,
                                                            [lower, grip_delta(44., fail_arm["carriage_mm"]), [lift]],
                                                            [42, 45, 42])
                        failed = negative["terminal_observation"]
                        difference = failed["object_xyz_m"][2] - nominal["terminal_observation"]["object_xyz_m"][2]
                        if not failed["bilateral_contact"] or failed["floor_contact"] or difference < .035:
                            raise ValueError("Retained-grasp outcome did not clearly lift the object from the bin floor")
                        intervention = "tighten_then_withdraw"

                    if not nominal["goal"]["passed"] or negative["goal"]["passed"] or not recovery["goal"]["passed"]:
                        states = [clip["goal"]["passed"] for clip in (nominal, negative, recovery)]
                        raise ValueError(f"Unexpected branch goal results (nominal, negative, recovery): {states}")
                    follow = {}
                    placed = {}
                    suffix = ("insert", "release", "return") if stage_name == "grasp" else ("return",)
                    for branch, endpoint in (("nominal", nominal_end), ("recovery", recovered)):
                        follow[branch] = {}
                        for following in suffix:
                            controls = saved[following]
                            if following == suffix[0]:
                                current = restore(model, endpoint).ctrl[actuators]
                                blend = np.linspace(current, controls[0], 34)[1:-1]
                                controls = np.vstack((blend, controls))
                            run, result = execute(model, endpoint, controls, actuators, evidence, contacts,
                                                  specs[following], substeps)
                            if run is None or not result["goal"]["passed"]:
                                raise ValueError(f"{branch} could not complete {following}: {result}")
                            key = f"{fork}_{branch}_follow_{following}"
                            follow[branch][following] = store_clip(traces, key, model, endpoint, controls, run, result)
                            endpoint = run["terminal_state"]
                        placed[branch] = endpoint
                except ValueError as exc:
                    rejected.append({"episode": source_episode, "operation": number, "stage": stage_name, "reason": str(exc)})
                    print(f"{fork} rejected: {exc}", flush=True)
                    continue

                checkpoints = {
                    "start": checkpoint, "nominal_end": nominal_end, "negative_end": fail_end, "recovery_end": recovered,
                    "nominal_placed": placed["nominal"], "recovery_placed": placed["recovery"],
                }
                views = {}
                for role, end in checkpoints.items():
                    data = restore(model, end)
                    measure = evidence.observe(data.qpos, data.qvel)
                    image_paths = render(model, end, folder, f"{fork}_{role}", renderer)
                    views[role] = {
                        "images": {name: f"{source_episode}/{path}" for name, path in image_paths.items()},
                        "state": observation(model, end, qidx), "measurement": measure,
                        "pos_cm": ((np.asarray(measure["object_xyz_m"]) - world_origin(model)) * 100).tolist(),
                        "sha256": digest(end),
                    }
                if nominal["start_sha256"] != negative["start_sha256"] or recovery["start_sha256"] != negative["end_sha256"]:
                    raise RuntimeError(f"Broken fork: {fork}")
                arrays.update(traces)
                groups.append({
                    "source_dataset": source["source_dataset"], "episode": source_episode, "scope": "adapted_simulation_only",
                    "split_group": source["split_group"], "object": op["object"], "operation": number, "arm": arm,
                    "stage": stage_name, "fork_group_id": fork, "intervention": intervention,
                    "source_interaction_interval": op["source_task_control_interval"],
                    "parent_control_interval": stage["parent_control_interval"],
                    "goal_predicate": specs[stage_name]["checks"], "goal_consecutive": specs[stage_name]["consecutive"],
                    "branches": {"nominal": nominal, "negative": negative, "recovery": recovery},
                    "follow_on": follow, "viewpoints": views, "command_frame": FRAME, "seed": None,
                })
                print(f"{fork} accepted", flush=True)
    trace = folder / "sim_trace.npz"
    np.savez_compressed(trace, **arrays)
    save_json(folder / "sim_run.json", {
        "episode": source_episode, "split_group": source["split_group"],
        "guide": "c24f404c2c07d26c2b5adeec07068d177e28106d",
        "mujoco_version": mujoco.__version__, "substeps_per_30hz": substeps,
        "model_sha256": source["model_sha256"], "input_archive_sha256": source["rollouts_sha256"],
        "input_dataset_sha256": sha256(dataset_dir / "dataset.json"),
        "input_recipe_sha256": source["source_manifest_sha256"], "builder_sha256": sha256(Path(__file__)),
        "trace_sha256": sha256(trace), "groups": groups, "rejected": rejected,
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, nargs="+", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    for source in args.sources:
        batch(source, args.out)


if __name__ == "__main__":
    main()
