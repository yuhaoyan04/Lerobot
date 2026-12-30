#!/usr/bin/env python3
"""Segment accepted FineART simulations and execute same-state local comparisons."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

import mujoco
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data"))
from fineart_atomic_recipe import evaluate, segment
from fineart_atomic_observations import PickPlaceEvidence, operation_anchors
from replay_fineart_episode import install_robot_state, sha256
from replay_fineart_modeled_prefix import robot_indices
from retarget_fineart_complete_tasks import ik

STATE = mujoco.mjtState.mjSTATE_INTEGRATION
RATE = 30
CONTACT_LIMIT_M = .003


def snapshot(model: mujoco.MjModel, data: mujoco.MjData) -> np.ndarray:
    value = np.empty(mujoco.mj_stateSize(model, STATE))
    mujoco.mj_getState(model, data, value, STATE)
    return value


def restore(model: mujoco.MjModel, value: np.ndarray) -> mujoco.MjData:
    data = mujoco.MjData(model)
    mujoco.mj_setState(model, data, value, STATE)
    if not np.array_equal(snapshot(model, data), value):
        raise RuntimeError("Checkpoint did not restore exactly")
    return data


def digest(value: np.ndarray) -> str:
    return hashlib.sha256(value.tobytes()).hexdigest()


def save_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def intervention(model, name, nominal, initial_ctrl, evidence, end_pose, phase_labels) -> np.ndarray | None:
    commands = nominal.copy()
    arm = evidence.arm_slice
    jaw = evidence.jaw
    if name == "hold_arm":
        commands[:, arm] = initial_ctrl[arm]
    elif name in {"stop_short", "stop_above_bin", "withdraw_without_homing"}:
        if name == "stop_short":
            cutoff = len(commands) - RATE
        elif name == "stop_above_bin":
            descent = np.flatnonzero(phase_labels == 4)
            cutoff = int(descent[0]) if len(descent) else 0
        else:
            cutoff = round(1.5 * RATE)
        if not 0 < cutoff < len(commands):
            return None
        commands[cutoff:, arm] = nominal[cutoff - 1, arm]
    elif name == "keep_jaw_open":
        commands[:, jaw] = .044
    elif name == "keep_jaw_setpoint":
        commands[:, jaw] = initial_ctrl[jaw]
    elif name == "lateral_grasp_offset":
        scratch = mujoco.MjData(model)
        scratch.qpos[:] = end_pose
        mujoco.mj_forward(model, scratch)
        rotation = scratch.site_xmat[evidence.site].reshape(3, 3).copy()
        # Try offsets along the closing axis in a deterministic order.
        for sign in (1, -1):
            goal = scratch.site_xpos[evidence.site] + sign * .035 * rotation[:, 1]
            joints, status = ik(model, scratch, evidence.arm, goal, rotation, retry=False)
            delta = joints - nominal[-1, arm]
            if status["converged"] and max(abs(delta)) <= .35:
                length = min(len(commands), RATE)
                alpha = np.linspace(0., 1., length)[:, None]
                commands[-length:, arm] += alpha**2 * (3 - 2 * alpha) * delta
                break
        else:
            return None
    else:
        raise ValueError(f"Unknown intervention {name}")
    return commands


def replay(model, checkpoint, controls, actuators, evidence, relevant, substeps, observation_tail):
    data = restore(model, checkpoint)
    trace, qpos, qvel, peak = [], [], [], 0.
    for index, control in enumerate(controls):
        data.ctrl[actuators] = control
        for _ in range(substeps):
            time = data.time
            mujoco.mj_step(model, data)
            if abs(data.time - time - model.opt.timestep) > 1e-9 or not (
                np.isfinite(data.qpos).all() and np.isfinite(data.qvel).all()
            ):
                return {"valid": False, "reason": "numerical_reset_or_nonfinite"}
            for contact in data.contact:
                if relevant[contact.geom1, contact.geom2]:
                    peak = max(peak, -float(contact.dist))
        qpos.append(data.qpos.copy())
        qvel.append(data.qvel.copy())
        if index >= len(controls) - observation_tail:
            trace.append(evidence.observe(data.qpos, data.qvel))
    return {"valid": peak <= CONTACT_LIMIT_M, "peak_penetration_m": peak,
            "qpos": np.array(qpos), "qvel": np.array(qvel), "observations": trace,
            "terminal_state": snapshot(model, data)}


def render_keyframes(model, renderer, evidence, initial, ends, out, pair_id):
    data = mujoco.MjData(model)
    refs = {}
    for name, pose in {"input": initial, **ends}.items():
        data.qpos[:] = pose
        mujoco.mj_forward(model, data)
        cameras = {}
        for camera in ("cam_high", f"cam_{evidence.arm}_wrist"):
            renderer.update_scene(data, camera=camera)
            renderer.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = 0
            filename = f"{pair_id}_{name}_{camera}.jpg"
            Image.fromarray(renderer.render().copy()).save(out / "keyframes" / filename, quality=90)
            cameras[camera] = f"keyframes/{filename}"
        refs[name] = cameras
    return refs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("run", "prepared", "recipe", "out"):
        parser.add_argument("--" + argument, type=Path, required=True)
    parser.add_argument("--operations", nargs="+", type=int, help="Optional subset of operation numbers")
    args = parser.parse_args()
    run = args.run.resolve()
    audit = json.loads((run / "audit.json").read_text())
    gate = json.loads((run / "independent_validation.json").read_text())
    integration = json.loads((run / "integration_validation.json").read_text())
    hashes = {name: sha256(run / name) for name in ("model.mjb", "states.npz")}
    for record, key in ((gate, "evidence_provenance"), (integration, "provenance")):
        if any(record[key].get(name.replace(".", "_").rsplit("_", 1)[0] + "_sha256") != value
               for name, value in hashes.items()):
            raise ValueError("Validation artifacts refer to a different trajectory")
    if not (gate["sampled_rigid_contact_quality_passed"] and integration["integration_contact_gate_passed"]
            and integration["deterministic_control_replay_passed"] and integration["all_checkpoints_continuation_passed"]):
        raise ValueError("The parent trajectory must pass physical and replay checks")
    prep_path = args.prepared / "preparation.json"
    references = args.prepared / "source_references.npz"
    if sha256(prep_path) != audit["preparation_json_sha256"] or sha256(references) != audit["source_references_sha256"]:
        raise ValueError("Preparation or initial robot state differs from audited run")
    prep = json.loads(prep_path.read_text())
    recipe = json.loads(args.recipe.read_text())
    model = mujoco.MjModel.from_binary_path(str(run / "model.mjb"))
    qidx, vidx, _, actuators = robot_indices(model)
    with np.load(references) as refs:
        home = refs["states"][0].copy()
    with np.load(run / "states.npz") as archive:
        controls = np.clip(archive["executed_references"], *model.actuator_ctrlrange[actuators].T)
        labels = archive["task_and_phase"].copy()
        expected_q = archive["qpos"].copy()
        expected_v = archive["qvel"].copy()
        times = archive["simulation_times_s"].copy()
    substeps = round(1 / (RATE * model.opt.timestep))
    if (not np.allclose(times, np.arange(1, len(times) + 1) / RATE, atol=1e-8, rtol=0)
            or abs(substeps * model.opt.timestep - 1 / RATE) > 1e-10):
        raise ValueError("Unexpected parent trajectory clock")
    data = mujoco.MjData(model)
    install_robot_state(model, data, home)
    mujoco.mj_forward(model, data)
    qpos = np.vstack((data.qpos.copy(), expected_q))
    qvel = np.vstack((data.qvel.copy(), expected_v))
    tasks, instrument, wanted = [], {}, set()
    episode = audit["source_episode"]
    operations = set(args.operations or range(1, len(audit["task_object_order"]) + 1))
    if not operations.issubset(range(1, len(audit["task_object_order"]) + 1)):
        raise ValueError("Operation selector is outside the source run")
    for ordinal, name in enumerate(audit["task_object_order"], 1):
        if ordinal not in operations:
            continue
        indices = np.flatnonzero(labels[:, 0] == ordinal)
        start, stop = int(indices[0]), int(indices[-1]) + 1
        if not np.array_equal(indices, np.arange(start, stop)) or start < 1:
            raise ValueError("Noncontiguous operation or missing settling frames")
        arm = "left" if audit["arm_plan"][ordinal - 1] == "L" else "right"
        target = audit["kinematic_grasp_plan"][ordinal - 1]["planned_target_cell_m"]
        evidence = PickPlaceEvidence(model, name, arm, qpos[start], home, target, gate["bin_interior_xy_bounds_m"])
        anchors = operation_anchors(labels, controls, start, stop, evidence.jaw)
        observations = [{}] * start + [evidence.observe(qpos[i], qvel[i]) for i in range(start, stop + 1)]
        result = segment(recipe, observations, start, stop, anchors)
        tasks.append({"task": ordinal, "object": name, "arm": arm, "control_interval": [start, stop],
                      "source_task_control_interval": prep["scope"]["goal_frames"][ordinal - 1],
                      "alignment": "task_related", **result})
        instrument[ordinal] = evidence
        wanted.update(row["control_interval"][0] for row in result.get("stages", []))
    checkpoint_path = run / "task_checkpoints.npz"
    with np.load(checkpoint_path, allow_pickle=False) as archive:
        if int(archive["state_spec"]) != int(STATE):
            raise ValueError("Task checkpoints lack full integration state")
        parent_checkpoints = dict(zip(archive["next_control_indices"], archive["integration_states"]))
    checkpoints = {}
    for task in tasks:
        start, stop = task["control_interval"]
        data = restore(model, parent_checkpoints[start])
        if not (np.array_equal(data.qpos, qpos[start]) and np.array_equal(data.qvel, qvel[start])
                and abs(data.time - times[start - 1]) < 1e-9):
            raise ValueError(f"Task checkpoint disagrees with the parent trajectory at {start}")
        for i in range(start, stop):
            if i in wanted:
                checkpoints[i] = snapshot(model, data)
            data.ctrl[actuators] = controls[i]
            mujoco.mj_step(model, data, nstep=substeps)
            if not (np.array_equal(data.qpos, expected_q[i]) and np.array_equal(data.qvel, expected_v[i])
                    and abs(data.time - times[i]) < 1e-9):
                raise ValueError(f"Parent control recovery diverged at {i}")

    objects = {model.geom("cube_geom" if name == "cube" else name + "_geom").id
               for name in audit["task_object_order"]}
    robot = set.union(*(item.robot for item in instrument.values()))
    environment = {g for g in range(model.ngeom) if model.body(model.geom_bodyid[g]).name
                   in {"green_bin_reconstructed", "tabletop_link"} or model.geom(g).name == "tabletop"}
    relevant = np.array([[g in objects or h in objects or
                          (g in robot and h in environment | robot) or (h in robot and g in environment)
                          for h in range(model.ngeom)] for g in range(model.ngeom)])
    args.out.mkdir(parents=True)
    (args.out / "keyframes").mkdir()
    renderer = mujoco.Renderer(model, width=320, height=180)
    arrays, samples, rejected = {}, [], []
    specs = {stage["id"]: stage for stage in recipe["stages"]}
    protocol = {"control_hz": RATE, "layout": "left 6 joint targets + jaw, right 6 joint targets + jaw",
                "joint_order": "follower_{arm}_joint_0 through joint_5; right_carriage_joint",
                "units": ["rad"] * 6 + ["m"] + ["rad"] * 6 + ["m"],
                "frame_interval_semantics": "controls[a:b] act from boundary a, saved row a-1, to b, saved row b-1",
                "scene_domain": "adapted_native_simulation", "object_coordinates": "MuJoCo world XYZ metres"}
    try:
        for task in tasks:
            evidence = instrument[task["task"]]
            for row in task.get("stages", []):
                stage = specs[row["stage"]]
                start, stop = row["control_interval"]
                identifier = f"ep{episode}_t{task['task']}_{stage['id']}"
                checkpoint = checkpoints[start]
                initial_data = restore(model, checkpoint)
                nominal = controls[start:stop]
                good = replay(model, checkpoint, nominal, actuators, evidence, relevant, substeps, stage["consecutive"])
                if not good["valid"] or not np.array_equal(good["qpos"], qpos[start + 1:stop + 1]):
                    raise ValueError(f"Reference branch rejected: {identifier}")
                positives = evaluate(stage["checks"], good["observations"], stage["consecutive"])
                if not positives["passed"]:
                    raise ValueError(f"Reference branch disagrees with selected boundary: {identifier}")
                for name in stage["interventions"]:
                    altered = intervention(model, name, nominal, initial_data.ctrl[actuators], evidence, qpos[stop], labels[start:stop, 1])
                    if altered is None:
                        rejected.append({"pair": identifier, "intervention": name, "reason": "no_reachable_ik"})
                        continue
                    if (not np.isfinite(altered).all()
                            or np.any(altered < model.actuator_ctrlrange[actuators, 0])
                            or np.any(altered > model.actuator_ctrlrange[actuators, 1])):
                        rejected.append({"pair": identifier, "intervention": name, "reason": "actuator_limit"})
                        continue
                    bad = replay(model, checkpoint, altered, actuators, evidence, relevant, substeps, stage["consecutive"])
                    negative = evaluate(stage["checks"], bad.get("observations", []), stage["consecutive"])
                    if not bad["valid"] or negative["passed"]:
                        rejected.append({"pair": identifier, "intervention": name,
                                         "reason": bad.get("reason", "physical_gate" if not bad["valid"] else "effect_not_separated"),
                                         "peak_penetration_m": bad.get("peak_penetration_m"), "outcome": negative})
                        continue
                    candidates = [(nominal, good, positives, "parent_continuation"), (altered, bad, negative, name)]
                    if hashlib.sha256(identifier.encode()).digest()[0] % 2:
                        candidates.reverse()
                    arrays[f"{identifier}_checkpoint"] = checkpoint
                    ends = {f"c{i}": branch["qpos"][-1] for i, (_, branch, _, _) in enumerate(candidates)}
                    images = render_keyframes(model, renderer, evidence, qpos[start], ends, args.out, identifier)
                    inputs, targets, lineage = [], {}, {}
                    for i, (commands, branch, outcome, generator) in enumerate(candidates):
                        cid = f"c{i}"
                        key = f"{identifier}_{cid}_controls"
                        arrays[key] = commands
                        inputs.append({"id": cid, "controls_ref": f"arrays.npz:{key}"})
                        targets[cid] = {"goal_met": outcome["passed"], "after_rgb": images[cid],
                                        "after_proprio": branch["qpos"][-1, qidx].tolist(),
                                        "after_proprio_velocity": branch["qvel"][-1, vidx].tolist(),
                                        "local_check_results": {k: v["passed"] for k, v in outcome["checks"].items()},
                                        "epistemic_status": "derived_from_executed_simulation"}
                        changed = np.flatnonzero(np.any(commands != nominal, axis=1))
                        lineage[cid] = {"generator": generator, "check_evidence": outcome,
                                        "terminal_privileged_observation": branch["observations"][-1],
                                        "peak_penetration_m": branch["peak_penetration_m"],
                                        "first_changed_local_control": int(changed[0]) if len(changed) else None,
                                        "changed_control_columns": np.flatnonzero(np.any(commands != nominal, axis=0)).tolist(),
                                        "checkpoint_hash": digest(checkpoint)}
                    samples.append({"schema_version": "fineart_atomic_counterfactual_v1", "sample_id": identifier,
                                    "split_group": f"FineART-episode-{episode}", "split_status": "pilot_unassigned",
                                    "input": {"goal": stage["label"], "target_object": task["object"],
                                              "arm": task["arm"], "rgb": images["input"],
                                              "proprio": qpos[start, qidx].tolist(), "proprio_velocity": qvel[start, vidx].tolist(),
                                              "horizon_controls": stop - start, "candidates": inputs},
                                    "target": targets,
                                    "audit": {"source_dataset": "FineART", "source_episode": episode,
                                              "source_task_control_interval": task["source_task_control_interval"],
                                              "source_alignment": "task_related", "state_domain": "adapted_native_simulation",
                                              "parent_control_interval": [start, stop], "start_time_s": float(checkpoint[0]),
                                              "end_time_s": float(times[stop - 1]), "operation": task["task"], "stage": stage["id"],
                                              "checkpoint_ref": f"arrays.npz:{identifier}_checkpoint", "checkpoint_spec": "mjSTATE_INTEGRATION",
                                              "checkpoint_sha256": digest(checkpoint), "candidates": lineage,
                                              "baseline_matches_parent": True, "initial_privileged_observation": evidence.observe(qpos[start], qvel[start]),
                                              "configuration_ref": "manifest.json", "scope": "local_goal_only"}})
                    break
            print(json.dumps({"operation": task["task"], "segment_status": task["status"], "pairs_so_far": len(samples)}), flush=True)
    finally:
        renderer.close()
    np.savez_compressed(args.out / "arrays.npz", **arrays)
    (args.out / "samples.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n" for row in samples))
    save_json(args.out / "segments.json", {"task_family": recipe["task_family"], "episode": episode, "operations": tasks})
    save_json(args.out / "manifest.json", {"schema_version": "fineart_atomic_pilot_manifest_v1",
              "accepted_pairs": len(samples), "rejected_candidates": rejected, "parent_run": str(run),
              "prepared": str(args.prepared.resolve()), "source_dataset": "FineART", "source_episode": episode,
              "source_parquet": prep["source_parquet"], "source_camera_refs": prep["source_camera_refs"],
              "protocol": protocol, "mujoco_version": mujoco.__version__, "timestep_s": model.opt.timestep,
              "scene_model_sha256": hashes["model.mjb"], "parent_states_sha256": hashes["states.npz"],
              "parent_task_checkpoints_sha256": sha256(checkpoint_path),
              "recipe": recipe, "recipe_sha256": sha256(args.recipe), "generator_sha256": sha256(Path(__file__)),
              "observation_code_sha256": sha256(Path(__file__).with_name("fineart_atomic_observations.py")),
              "segmenter_sha256": sha256(Path(__file__).parents[1] / "data/fineart_atomic_recipe.py"),
              "penetration_limit_m": CONTACT_LIMIT_M, "random_seed": None, "human_review_status": "pending",
              "output_sha256": {name: sha256(args.out / name) for name in ("arrays.npz", "samples.jsonl", "segments.json")}})
    print(json.dumps({"episode": episode, "resolved": sum(t["status"] == "resolved" for t in tasks),
                      "pairs": len(samples), "rejected": len(rejected)}))


if __name__ == "__main__":
    main()
