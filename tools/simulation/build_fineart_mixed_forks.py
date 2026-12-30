#!/usr/bin/env python3
"""Build a stratified pool of executed, recoverable counterfactuals."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

import mujoco
import numpy as np

from build_fineart_atomic_counterfactuals import RATE, digest, restore, robot_indices, save_json, sha256
from build_fineart_object_forks import execute, store_clip
from fineart_atomic_observations import PickPlaceEvidence
from fineart_mixed_interventions import late_close_paths, spatial_paths, spatial_projection


CACHED_TYPES = {
    "stop_short": "undershoot",
    "approach_then_retreat": "rollback",
    "keep_jaw_open": "no_close",
    "retreat_then_close_in_empty_space": "off_target_close",
    "stop_above_bin": "insufficient_descent",
    "carry_then_turn_back": "wrong_destination",
    "keep_jaw_setpoint": "no_release",
    "lift_again_before_releasing": "lift_before_release",
    "withdraw_without_homing": "incomplete_return",
    "withdraw_then_return_toward_bin": "reverse_after_withdrawal",
}
CLIP_KEYS = ("controls_key", "qpos_key", "qvel_key", "end_state_key")


def read_source(folder: Path) -> dict:
    data = json.loads((folder / "dataset.json").read_text())
    if sha256(folder / "rollouts.npz") != data["rollouts_sha256"]:
        raise ValueError(f"Rollout archive changed: {folder}")
    return data


def copy_clip(clip: dict, source, arrays: dict, prefix: str) -> dict:
    copied = dict(clip)
    for field in CLIP_KEYS:
        key = f"{prefix}_{field.removesuffix('_key')}"
        arrays[key] = source[clip[field]]
        copied[field] = key
    return copied


def cached_candidate(group, source, arrays, group_id, profile):
    if group["status"] != "complete":
        return None
    name = CACHED_TYPES[group["intervention"]]
    return {
        "id": f"{group_id}_{name}", "family": name, "origin": profile,
        "intervention_first_control": group["intervention_first_control"],
        "failure": copy_clip(group["failure"], source, arrays, f"{group_id}_{name}_failure"),
        "recovery": copy_clip(group["recovery"], source, arrays, f"{group_id}_{name}_recovery"),
    }


def mixing_plan(operations: list[dict], recipe: dict) -> dict:
    """Assign at most one branch per family to each group using weighted counts."""
    capacity = recipe["branches_per_group"]
    if type(capacity) is not int or capacity < 1:
        raise ValueError("branches_per_group must be positive")
    results = {}
    for stage, weights in recipe["weights"].items():
        if not weights or any(type(weight) is not int or weight < 0 for weight in weights.values()):
            raise ValueError(f"Invalid family weights: {stage}")
        available, selected = Counter(), Counter()
        groups = [next(row for row in op["stages"] if row["stage"] == stage) for op in operations]
        enabled = [{c["family"]: c["id"] for c in group["counterfactuals"] if weights.get(c["family"], 0) > 0}
                   for group in groups]
        slots = sum(min(capacity, len(candidates)) for candidates in enabled)
        total_weight = sum(weights.values())
        quotas = {family: slots * weight / total_weight for family, weight in weights.items()} if total_weight else {}
        for group, candidates in zip(groups, enabled, strict=True):
            available.update(row["family"] for row in group["counterfactuals"])
            families = list(candidates)
            chosen = []
            for _ in range(min(capacity, len(families))):
                family = min(families, key=lambda k: (selected[k] - quotas[k], selected[k], k))
                chosen.append(candidates[family])
                families.remove(family)
                selected[family] += 1
            group["selected_counterfactual_ids"] = chosen
        results[stage] = {"weights": weights, "accepted_pool": dict(available), "selected": dict(selected)}
    return results


def attempt_variant(family, variants, group, operation, arrays, cp, nominal, simulate,
                    evidence, model, stakeholders):
    """Select the first candidate that realizes the intervention and can be recovered."""
    reference = group["nominal"]["terminal_observation"]
    attempts = []
    for negative, repair, motion_ref, meta in variants:
        bad, failure = simulate(cp, negative, group["stage"])
        audit = {"design": meta, "failure": failure}
        attempts.append(audit)
        if bad is None or failure["goal"]["passed"]:
            continue
        observed = failure["terminal_observation"]
        if family == "late_close":
            pose = bad["qpos"][motion_ref - 1]
            vel = bad["qvel"][motion_ref - 1]
            before_close = evidence.observe(pose, vel)
            gap = before_close["ee_xyz_m"][2] - before_close["object_xyz_m"][2]
            closure = before_close["jaw_half_opening_m"] - observed["jaw_half_opening_m"]
            contrast = {"ee_above_cube_at_close_m": gap, "executed_half_closure_m": closure}
            passed = gap >= .020 and closure >= .005 and not observed["robot_object_contact"]
        else:
            contrast = spatial_projection(reference, observed, motion_ref)
            along = contrast["along_axis_error_m"]
            across = abs(contrast["cross_axis_error_m"])
            passed = across >= .050 and along <= -.020 if family == "wrong_direction" else along >= .040 and across <= .025
            passed = passed and not observed["robot_object_contact"]
        audit["contrast"] = {**contrast, "passed": bool(passed)}
        if not passed:
            continue
        fixed, recovered = simulate(bad["terminal_state"], repair, group["stage"])
        audit["recovery"] = recovered
        if fixed is None or not recovered["goal"]["passed"]:
            continue
        # Measure contact-induced motion using every saved state in both executed clips.
        initial = arrays[group["nominal"]["qpos_key"]][0]
        limit_indices = [*stakeholders, evidence.qadr]
        displacement = max(
            float(np.linalg.norm(run["qpos"][:, i:i + 3] - initial[i:i + 3], axis=1).max())
            for i in limit_indices for run in (bad, fixed) if run is not fixed or i != evidence.qadr
        )
        audit["max_unintended_displacement_m"] = displacement
        if displacement > .003:
            continue
        tail_state, suffix = fixed["terminal_state"], []
        current_index = next(i for i, row in enumerate(operation["stages"]) if row["stage"] == group["stage"])
        for later in operation["stages"][current_index + 1:]:
            tail, result = simulate(tail_state, arrays[later["nominal"]["controls_key"]], later["stage"])
            suffix.append({"stage": later["stage"], **result})
            if tail is None or not result["goal"]["passed"]:
                break
            tail_state = tail["terminal_state"]
        audit["suffix"] = suffix
        if not all(result["valid"] and result["goal"]["passed"] for result in suffix):
            continue
        key = f"{group['fork_group_id']}_{family}"
        method = "reopen_lower_and_regrasp" if family == "late_close" else "retrace_then_realign"
        return {
            "id": key, "family": family, "origin": "new_execution",
            "intervention_first_control": int(np.flatnonzero(np.any(negative != nominal, axis=1))[0]),
            "contrast": contrast,
            "failure": store_clip(arrays, key + "_failure", model, cp, negative, bad, failure),
            "recovery": {
                **store_clip(arrays, key + "_recovery", model, bad["terminal_state"], repair, fixed, recovered),
                "method": method, "object_completion_verified": True, "remaining_nominal_stages": suffix,
            },
        }, attempts
    return None, attempts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("baseline", "visible", "config", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    baseline, visible = (read_source(path) for path in (args.baseline, args.visible))
    for field in ("model_sha256", "source_manifest_sha256", "source_episode"):
        if baseline[field] != visible[field]:
            raise ValueError(f"Different source for {field}")
    recipe = json.loads(args.config.read_text())
    model_path = Path(baseline["model_path"])
    source_manifest_path = Path(baseline["source_manifest"])
    if sha256(model_path) != baseline["model_sha256"] or sha256(source_manifest_path) != baseline["source_manifest_sha256"]:
        raise ValueError("Scene or upstream manifest changed")
    model = mujoco.MjModel.from_binary_path(str(model_path))
    _, _, _, actuators = robot_indices(model)
    substeps = round(1 / (RATE * model.opt.timestep))
    if abs(substeps * model.opt.timestep * RATE - 1) > 1e-10:
        raise ValueError("Unexpected control clock")
    manifest = json.loads(source_manifest_path.read_text())
    specs = {row["id"]: row for row in manifest["recipe"]["stages"]}
    if recipe["weights"].keys() != specs.keys():
        raise ValueError("Mixing recipe must cover the task stages")
    source_run = Path(manifest["parent_run"])
    run_audit = json.loads((source_run / "audit.json").read_text())
    gate = json.loads((source_run / "independent_validation.json").read_text())
    with np.load(Path(manifest["prepared"]) / "source_references.npz") as refs:
        home = refs["states"][0]
    arrays, operations = {}, []
    contacts = np.ones((model.ngeom, model.ngeom), dtype=bool)
    with np.load(args.baseline / "rollouts.npz") as a, np.load(args.visible / "rollouts.npz") as b:
        for base, wide in zip(baseline["operations"], visible["operations"], strict=True):
            if base["object"] != wide["object"] or base["operation"] != wide["operation"]:
                raise ValueError("Operation orders disagree")
            operation = {**base, "stages": []}
            initial = a[base["stages"][0]["nominal"]["qpos_key"]][0]
            evidence = PickPlaceEvidence(model, base["object"], base["arm"], initial, home,
                run_audit["kinematic_grasp_plan"][base["operation"] - 1]["planned_target_cell_m"],
                gate["bin_interior_xy_bounds_m"])
            stakeholders = []
            for other in baseline["operations"]:
                if other["object"] != base["object"]:
                    body = model.body(other["object"]).id
                    stakeholders.append(model.jnt_qposadr[model.body_jntadr[body]])

            def simulate(cp, controls, stage):
                return execute(model, cp, controls, actuators, evidence, contacts, specs[stage], substeps)

            for first, second in zip(base["stages"], wide["stages"], strict=True):
                ident = first["fork_group_id"]
                cp = a[first["checkpoint_key"]]
                if (ident != second["fork_group_id"] or digest(cp) != first["checkpoint_sha256"]
                        or not np.array_equal(cp, b[second["checkpoint_key"]])
                        or first["nominal"]["end_sha256"] != second["nominal"]["end_sha256"]):
                    raise ValueError("The cached branches must share the same nominal segment")
                arrays[first["checkpoint_key"]] = cp
                operation["stages"].append({
                    **{k: first[k] for k in ("stage", "goal", "fork_group_id", "checkpoint_key",
                                             "checkpoint_sha256", "parent_control_interval")},
                    "nominal": copy_clip(first["nominal"], a, arrays, ident + "_nominal"),
                    "counterfactuals": [
                        row for row in (cached_candidate(first, a, arrays, ident, "atomic_v1"),
                                        cached_candidate(second, b, arrays, ident, "visible_v1")) if row
                    ],
                    "new_attempts": {},
                })
            for group in operation["stages"]:
                stage = group["stage"]
                if stage not in {"approach", "grasp"}:
                    continue
                cp = arrays[group["checkpoint_key"]]
                nominal = arrays[group["nominal"]["controls_key"]]
                poses = arrays[group["nominal"]["qpos_key"]]
                if stage == "approach":
                    families = {
                        name: spatial_paths(model, nominal, poses, group["nominal"]["terminal_observation"], evidence, name)
                        for name in ("wrong_direction", "overshoot")
                    }
                else:
                    families = {"late_close": late_close_paths(model, nominal, poses, restore(model, cp).ctrl[actuators],
                                                            evidence)}
                for family, designs in families.items():
                    row, attempts = attempt_variant(family, designs, group, operation, arrays, cp, nominal,
                                                    simulate, evidence, model, stakeholders)
                    group["new_attempts"][family] = attempts
                    print(group["fork_group_id"], family, "accepted" if row else "rejected", flush=True)
                    if row:
                        group["counterfactuals"].append(row)
            operations.append(operation)

    summary = mixing_plan(operations, recipe)
    args.out.mkdir(parents=True, exist_ok=False)
    archive = args.out / "rollouts.npz"
    np.savez_compressed(archive, **arrays)
    save_json(args.out / "dataset.json", {
        **{k: baseline[k] for k in ("source_dataset", "source_episode", "split_group", "state_source",
                                     "source_alignment", "source_manifest", "source_manifest_sha256", "model_path",
                                     "model_sha256", "protocol", "mujoco_version")},
        "schema_version": "fineart_mixed_object_forks_v1", "operations": operations,
        "mixing_recipe": recipe, "mixing_summary": summary,
        "source_packages": [
            {"path": str(p.resolve()), "dataset_sha256": sha256(p / "dataset.json")}
            for p in (args.baseline, args.visible)
        ],
        "rollouts_sha256": sha256(archive), "builder_sha256": sha256(Path(__file__)),
        "interventions_sha256": sha256(Path(__file__).with_name("fineart_mixed_interventions.py")),
    })
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
