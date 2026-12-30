#!/usr/bin/env python3
"""Execute object-level nominal, failure and recovery rollouts from audited stage forks."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mujoco
import numpy as np

from build_fineart_atomic_counterfactuals import (
    RATE, digest, evaluate, replay, restore, robot_indices, save_json, sha256,
)
from fineart_atomic_observations import PickPlaceEvidence
from fineart_visible_interventions import build_visible_intervention, contrast_check


def execute(model, checkpoint, controls, actuators, evidence, contacts, stage, substeps):
    checks = {name: limits for name, limits in stage["checks"].items() if name != "target_xy_error_m"}
    limits = model.actuator_ctrlrange[actuators]
    if not np.isfinite(controls).all() or np.any(controls < limits[:, 0]) or np.any(controls > limits[:, 1]):
        return None, {"valid": False, "reason": "actuator_range"}
    run = replay(model, checkpoint, controls, actuators, evidence, contacts, substeps, stage["consecutive"])
    if not run["valid"]:
        return None, {key: run[key] for key in ("valid", "reason", "peak_penetration_m") if key in run}
    return run, {
        "valid": True,
        "peak_penetration_m": run["peak_penetration_m"],
        "goal": evaluate(checks, run["observations"], stage["consecutive"]),
        "terminal_observation": run["observations"][-1],
    }


def expert_plans(generator: str, nominal: np.ndarray, negative: np.ndarray, jaw: int,
                 initial_control: np.ndarray):
    first_change = int(np.flatnonzero(np.any(nominal != negative, axis=1))[0])
    if generator in {"stop_short", "stop_above_bin", "withdraw_without_homing"}:
        yield "resume_omitted_commands", nominal[first_change:]
        yield "resume_and_settle", np.vstack((nominal[first_change:], np.tile(nominal[-1], (12, 1))))
    elif generator == "keep_jaw_open":
        reverse = np.vstack((nominal[::-1], initial_control))
        reverse[:, jaw] = negative[-1, jaw]
        for speed in (1, 2):
            yield f"retract_open_then_regrasp_x{speed}", np.vstack((
                np.repeat(reverse, speed, axis=0), np.tile(reverse[-1], (12, 1)), nominal,
            ))
    elif generator == "keep_jaw_setpoint":
        yield "complete_release", nominal
        yield "complete_release_and_settle", np.vstack((nominal, np.tile(nominal[-1], (15, 1))))


def store_clip(arrays: dict, key: str, model, start: np.ndarray, commands: np.ndarray,
               run: dict, result: dict) -> dict:
    initial = restore(model, start)
    arrays[key + "_controls"] = commands
    arrays[key + "_qpos"] = np.vstack((initial.qpos, run["qpos"]))
    arrays[key + "_qvel"] = np.vstack((initial.qvel, run["qvel"]))
    arrays[key + "_end"] = run["terminal_state"]
    return {
        **result, "steps": len(commands), "controls_key": key + "_controls",
        "qpos_key": key + "_qpos", "qvel_key": key + "_qvel",
        "end_state_key": key + "_end", "start_sha256": digest(start),
        "end_sha256": digest(run["terminal_state"]),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--visible-interventions", action="store_true")
    args = parser.parse_args()
    parent = args.parent.resolve()
    manifest_path = parent / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    run_dir = Path(manifest["parent_run"])
    model_path = run_dir / "model.mjb"
    for path, expected in [
        (model_path, manifest["scene_model_sha256"]),
        (run_dir / "states.npz", manifest["parent_states_sha256"]),
        *((parent / name, checksum) for name, checksum in manifest["output_sha256"].items()),
    ]:
        if sha256(path) != expected:
            raise ValueError(f"Source changed: {path}")
    model = mujoco.MjModel.from_binary_path(str(model_path))
    _, _, _, act = robot_indices(model)
    steps = round(1 / (RATE * model.opt.timestep))
    if abs(steps * model.opt.timestep - 1 / RATE) > 1e-10:
        raise ValueError("Unexpected control timestep")
    contacts = np.ones((model.ngeom, model.ngeom), dtype=bool)
    with np.load(run_dir / "states.npz") as archive:
        poses = archive["qpos"]
        velocities = archive["qvel"]
    with np.load(Path(manifest["prepared"]) / "source_references.npz") as archive:
        home = archive["states"][0]
    run_audit = json.loads((run_dir / "audit.json").read_text())
    gate = json.loads((run_dir / "independent_validation.json").read_text())
    recipe = manifest["recipe"]["stages"]
    operations = json.loads((parent / "segments.json").read_text())["operations"]
    samples = [json.loads(line) for line in (parent / "samples.jsonl").read_text().splitlines()]
    by_stage = {(sample["audit"]["operation"], sample["audit"]["stage"]): sample for sample in samples}
    if len(by_stage) != len(samples):
        raise ValueError("Duplicate stage fork IDs")

    arrays, task_rows = {}, []
    with np.load(parent / "arrays.npz") as source:
        for operation in operations:
            number = operation["task"]
            start, end = operation["control_interval"]
            evidence = PickPlaceEvidence(
                model, operation["object"], operation["arm"], poses[start - 1], home,
                run_audit["kinematic_grasp_plan"][number - 1]["planned_target_cell_m"],
                gate["bin_interior_xy_bounds_m"],
            )

            def simulate(checkpoint, controls, stage):
                return execute(model, checkpoint, controls, act, evidence, contacts, stage, steps)

            stage_inputs = []
            for spec in recipe:
                sample = by_stage[number, spec["id"]]
                audit = sample["audit"]
                cp = source[audit["checkpoint_ref"].split(":", 1)[1]]
                if digest(cp) != audit["checkpoint_sha256"]:
                    raise ValueError("Checkpoint digest mismatch")
                branches = {
                    audit["candidates"][cand["id"]]["generator"]: source[cand["controls_ref"].split(":", 1)[1]]
                    for cand in sample["input"]["candidates"]
                }
                nominal = branches.pop("parent_continuation")
                (generator, negative), = branches.items()
                a, b = audit["parent_control_interval"]
                if not start <= a < b <= end or len(nominal) != b - a or negative.shape != nominal.shape:
                    raise ValueError("Inconsistent stage intervals")
                stage_inputs.append((spec, sample, cp, nominal, generator, negative))

            trajectory = {spec["id"]: nominal for spec, _, _, nominal, _, _ in stage_inputs}
            stage_rows = []
            previous_end = start
            previous_state = None
            for index, (spec, sample, cp, nominal, generator, negative) in enumerate(stage_inputs):
                stage = sample["audit"]
                a, b = stage["parent_control_interval"]
                if a != previous_end or (previous_state is not None and not np.array_equal(cp, previous_state)):
                    raise ValueError("Discontinuous nominal stage sequence")
                key = sample["sample_id"]
                arrays[key + "_initial"] = cp
                good, nominal_result = simulate(cp, nominal, spec)
                if (good is None or not nominal_result["goal"]["passed"]
                        or not np.array_equal(poses[a:b], good["qpos"])
                        or not np.array_equal(velocities[a:b], good["qvel"])):
                    raise ValueError(f"{key}: nominal rollout failed integrity check: {nominal_result}")
                previous_end, previous_state = b, good["terminal_state"]
                initial_control = restore(model, cp).ctrl[act]
                plans = expert_plans(generator, nominal, negative, evidence.jaw, initial_control)
                if args.visible_interventions:
                    generator, negative, plans = build_visible_intervention(
                        spec["id"], trajectory, initial_control, evidence.jaw,
                    )
                consumed_return_prefix = {}
                if spec["id"] == "release":
                    plans = list(plans)
                    name, release = plans[-1]
                    opened = np.repeat(release[-1:], 24, axis=0)
                    jaw = evidence.jaw
                    opened[:, jaw] = np.linspace(release[-1, jaw], model.actuator_ctrlrange[act[jaw], 1], len(opened))
                    fully_open = np.vstack((release, opened, np.repeat(opened[-1:], 15, axis=0)))
                    plans.append((name + "_and_open_fully", fully_open))
                    retreat = trajectory["return"]
                    for prefix in (12, 24, 36):
                        if prefix >= len(retreat) - 5:
                            continue
                        method = f"release_then_retreat_{prefix}"
                        plans.append((method, np.vstack((fully_open, retreat[:prefix]))))
                        consumed_return_prefix[method] = prefix
                stage_row = {
                    "fork_group_id": key, "stage": spec["id"], "goal": spec["label"],
                    "parent_control_interval": [a, b], "checkpoint_key": key + "_initial",
                    "checkpoint_sha256": digest(cp),
                    "nominal": store_clip(arrays, key + "_nominal", model, cp, nominal, good, nominal_result),
                    "intervention": generator, "recovery_attempts": [],
                }
                stage_rows.append(stage_row)
                bad, failure = simulate(cp, negative, spec)
                if bad is None or failure["goal"]["passed"]:
                    stage_row.update(status="failure_unverified", failure_audit=failure)
                    print(key, stage_row["status"], failure, flush=True)
                    continue
                if args.visible_interventions:
                    contrast = contrast_check(spec["id"], nominal_result["terminal_observation"],
                                              failure["terminal_observation"])
                    stage_row["contrast"] = contrast
                    if not contrast["passed"]:
                        stage_row.update(status="contrast_unverified", failure_audit=failure)
                        print(key, stage_row["status"], contrast, flush=True)
                        continue
                stage_row["failure"] = store_clip(arrays, key + "_failure", model, cp, negative, bad, failure)
                stage_row["intervention_first_control"] = int(np.flatnonzero(np.any(nominal != negative, axis=1))[0])
                failed_state = bad["terminal_state"]
                stage_row["status"] = "recovery_unverified"
                for method, commands in plans:
                    recovered, result = simulate(failed_state, commands, spec)
                    stage_row["recovery_attempts"].append({"method": method, **result})
                    if recovered is None or not result["goal"]["passed"]:
                        continue
                    tail_state = recovered["terminal_state"]
                    suffix = []
                    for later_spec, _, _, later_nominal, _, _ in stage_inputs[index + 1:]:
                        prefix = consumed_return_prefix.get(method, 0) if later_spec["id"] == "return" else 0
                        tail, tail_result = simulate(tail_state, later_nominal[prefix:], later_spec)
                        suffix.append({"stage": later_spec["id"], "controls_consumed_during_recovery": prefix, **tail_result})
                        if tail is None or not tail_result["goal"]["passed"]:
                            break
                        tail_state = tail["terminal_state"]
                    control = store_clip(arrays, key + "_recovery", model, failed_state, commands, recovered, result)
                    suffix_passed = all(record["valid"] and record["goal"]["passed"] for record in suffix)
                    stage_row.update(recovery={**control, "method": method,
                                              "remaining_nominal_stages": suffix,
                                              "object_completion_verified": suffix_passed},
                                     status="complete" if suffix_passed else "local_recovery_only")
                    if suffix_passed:
                        break
                print(key, stage_row["status"], flush=True)
            if previous_end != end:
                raise ValueError("Nominal stages do not span the operation")
            task_rows.append({
                "operation": number, "object": operation["object"], "arm": operation["arm"],
                "source_task_control_interval": operation["source_task_control_interval"],
                "nominal_control_interval": [start, end], "stages": stage_rows,
            })
    args.out.mkdir(parents=True, exist_ok=False)
    np.savez_compressed(args.out / "rollouts.npz", **arrays)
    save_json(args.out / "dataset.json", {
        "schema_version": "fineart_object_stage_forks_v1",
        "source_dataset": manifest["source_dataset"], "source_episode": manifest["source_episode"],
        "split_group": f"FineART-episode-{manifest['source_episode']}",
        "source_alignment": "task_related", "state_source": "executed_adapted_simulation",
        "intervention_profile": "visible_v1" if args.visible_interventions else "atomic_v1",
        "intervention_code_sha256": sha256(Path(__file__).with_name("fineart_visible_interventions.py")),
        "protocol": manifest["protocol"], "mujoco_version": mujoco.__version__,
        "source_manifest": str(manifest_path), "source_manifest_sha256": sha256(manifest_path),
        "model_path": str(model_path), "model_sha256": sha256(model_path),
        "generator_sha256": sha256(Path(__file__)), "rollouts_sha256": sha256(args.out / "rollouts.npz"),
        "operations": task_rows,
    })


if __name__ == "__main__":
    main()
