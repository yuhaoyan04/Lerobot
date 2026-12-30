#!/usr/bin/env python3
"""Replay a release fork from the validated adapted-simulation insert endpoint."""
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grasp-pilot", type=Path, required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    source_file = args.source / "dataset.json"
    source = json.loads(source_file.read_text())
    model_path = Path(source["model_path"])
    model = mujoco.MjModel.from_binary_path(str(model_path))
    grasp_file = args.grasp_pilot / "sim_grasp_run.json"
    grasp = json.loads(grasp_file.read_text())
    trace = args.grasp_pilot / "sim_grasp_trace.npz"
    model_sha = sha256(model_path)
    if model_sha != source["model_sha256"] or model_sha != grasp["model_sha256"] or sha256(trace) != grasp["trace_sha256"]:
        raise ValueError("Grasp archive or scene model differs from validated inputs")
    operation = source["operations"][0]
    if source["source_episode"] != 36743 or operation["arm"] != "right":
        raise ValueError("Pilot release recipe is calibrated for the first object of 36743")
    previous = grasp["follow_on"]["recovery"]["insert"]
    original_return = grasp["follow_on"]["recovery"]["return"]
    with np.load(trace) as saved:
        start = saved[previous["end_state_key"]]
        return_controls = saved[original_return["controls_key"]]
        initial_pose = saved["nominal_qpos"][0]
    if digest(start) != previous["end_sha256"] or not previous["goal"]["passed"]:
        raise ValueError("Release start is not the accepted insert endpoint")
    manifest_file = Path(source["source_manifest"])
    if sha256(manifest_file) != source["source_manifest_sha256"]:
        raise ValueError("Unexpected source manifest")
    manifest = json.loads(manifest_file.read_text())
    parent = Path(manifest["parent_run"])
    audit = json.loads((parent / "audit.json").read_text())
    gate = json.loads((parent / "independent_validation.json").read_text())
    with np.load(Path(manifest["prepared"]) / "source_references.npz") as saved:
        home = saved["states"][0]
    evidence = PickPlaceEvidence(model, operation["object"], operation["arm"], initial_pose, home,
                                 audit["kinematic_grasp_plan"][0]["planned_target_cell_m"],
                                 gate["bin_interior_xy_bounds_m"])
    states = {spec["id"]: spec for spec in manifest["recipe"]["stages"]}
    qidx, _, _, actuators = robot_indices(model)
    substeps = grasp["substeps"]
    if not np.isclose(substeps * model.opt.timestep * RATE, 1., atol=1e-10, rtol=0):
        raise ValueError("Physics and action clocks differ")
    contacts = np.ones((model.ngeom, model.ngeom), dtype=bool)
    arrays = {"shared_start": start}

    def replay_clip(name, stage, checkpoint, controls):
        trial, result = execute(model, checkpoint, controls, actuators, evidence, contacts, states[stage], substeps)
        if trial is None:
            raise ValueError(f"Invalid {name}: {result}")
        return store_clip(arrays, name, model, checkpoint, controls, trial, result), trial["terminal_state"]

    def action_clip(name, checkpoint, state, steps, ticks):
        context, action = plan(steps, ticks, state)
        controls = decode_controls(model, checkpoint, qidx, actuators, context, action)
        row, end = replay_clip(name, "release", checkpoint, controls)
        return {**row, "context": context, "action": action}, end

    initial = observation(model, start, qidx)
    opening = command("grip", None, 44. - initial["right"]["carriage_mm"])
    tightening = command("grip", None, 27.86 - initial["right"]["carriage_mm"])
    lift = "move z +60.0"
    nominal, nominal_end = action_clip("nominal", start, initial, [[opening], [lift]], [45, 42])
    negative, failure = action_clip("negative", start, initial, [[tightening], [lift]], [45, 42])
    failed = observation(model, failure, qidx)
    return_z = command("move", "z", initial["right"]["position_mm"][2] - failed["right"]["position_mm"][2])
    open_again = command("grip", None, 44. - failed["right"]["carriage_mm"])
    recovery, recovery_end = action_clip("recovery", failure, failed, [[return_z], [open_again], [lift]], [42, 45, 42])
    neg_measure = negative["terminal_observation"]
    z_difference = neg_measure["object_xyz_m"][2] - nominal["terminal_observation"]["object_xyz_m"][2]
    if (not nominal["goal"]["passed"] or not recovery["goal"]["passed"] or negative["goal"]["passed"]
            or not neg_measure["bilateral_contact"] or neg_measure["floor_contact"] or z_difference < .035):
        raise ValueError(f"Release fork did not isolate retained grasp: {nominal} {negative} {recovery}")

    def finish(name, checkpoint):
        data = restore(model, checkpoint)
        current = data.ctrl[actuators]
        # Join the accepted 30 Hz return controls without a positional-control jump.
        blend = np.linspace(current, return_controls[0], 34)[1:-1]
        clip, end = replay_clip(f"{name}_return", "return", checkpoint, np.vstack((blend, return_controls)))
        if not clip["goal"]["passed"]:
            raise ValueError(f"Could not finish the episode after {name}")
        return clip, end

    nominal_return, placed_nominal = finish("nominal", nominal_end)
    recovery_return, placed_recovery = finish("recovery", recovery_end)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "images").mkdir(exist_ok=True)
    viewpoints = {}
    with mujoco.Renderer(model, height=360, width=640) as renderer:
        points = (("release_start", start), ("release_nominal_end", nominal_end),
                  ("release_negative_end", failure), ("release_recovery_end", recovery_end),
                  ("release_nominal_placed", placed_nominal), ("release_recovery_placed", placed_recovery))
        for name, checkpoint in points:
            data = restore(model, checkpoint)
            measurement = evidence.observe(data.qpos, data.qvel)
            pos = (np.asarray(measurement["object_xyz_m"]) - world_origin(model)) * 100
            viewpoints[name] = {
                "images": render(model, checkpoint, args.out, name, renderer),
                "state": observation(model, checkpoint, qidx), "measurement": measurement,
                "object_position_trossen_cm": pos.tolist(), "checkpoint_sha256": digest(checkpoint),
            }
    output_trace = args.out / "sim_release_trace.npz"
    np.savez_compressed(output_trace, **arrays)
    save_json(args.out / "sim_release_run.json", {
        "scope": "adapted_simulation_only", "source_dataset": source["source_dataset"],
        "source_episode": source["source_episode"], "split_group": source["split_group"],
        "source_task_control_interval": operation["source_task_control_interval"], "fork_group_id": "ep36743_t1_release_decoded",
        "command_frame": FRAME, "branch_intervention": "tighten_instead_of_open_before_withdrawal",
        "branches": {"nominal": nominal, "negative": negative, "recovery": recovery},
        "follow_on": {"nominal": nominal_return, "recovery": recovery_return}, "viewpoints": viewpoints,
        "source_checkpoint_sha256": previous["end_sha256"], "source_grasp_run_sha256": sha256(grasp_file),
        "goal_spec": states["release"]["checks"], "goal_consecutive": states["release"]["consecutive"],
        "target_qpos_xyz_start": int(evidence.qadr), "target_qpos_unit": "m",
        "mujoco_version": mujoco.__version__, "control_hz": RATE, "substeps": substeps,
        "model_sha256": model_sha, "trace_sha256": sha256(output_trace),
        "script_sha256": sha256(Path(__file__)), "seed": None,
    })
    print(f"Release contrast: {z_difference * 1000:.2f} mm; both accepted branches finished in bin.")


if __name__ == "__main__":
    main()
