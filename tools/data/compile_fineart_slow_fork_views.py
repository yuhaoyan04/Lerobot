#!/usr/bin/env python3
"""Compile stage-aligned FineART pilot pairs to grouped PREDICT/COMPARE views."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import math
import os
from pathlib import Path

import jsonschema
import numpy as np


ACTIONS = "fineart_sim_joint_position_targets_14d_30hz_v1"
CHECKS = {
    "grasp_distance_m": "Check the distance between the gripper and the grasp point.",
    "jaw_alignment_cos": "Check whether the closing axis aligns with an object face.",
    "jaw_half_opening_m": "Check whether the gripper is open enough to approach.",
    "bilateral_contact": "Check for sustained contact on both jaws.",
    "rise_m": "Check whether the object rises with the gripper.",
    "inside_bin": "Check the object's full XY footprint against the bin opening.",
    "floor_gap_m": "Check clearance between the bottom of the object and the bin floor.",
    "target_xy_error_m": "Check XY alignment with the intended bin placement.",
    "floor_contact": "Check contact with the bin floor.",
    "robot_object_contact": "Check separation between the robot and the released object.",
    "linear_speed_m_s": "Check that the object has settled in translation.",
    "angular_speed_rad_s": "Check that the object has settled in rotation.",
    "home_error_rad": "Check the six active arm joints against their home targets.",
}
DETAILS = {
    "approach": "gripper_outside_grasp_distance",
    "grasp": "not_lifted_without_bilateral_contact",
    "insert": "object_above_bin_release_height",
    "release": "object_still_touching_robot",
    "return": "arm_not_at_home",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")


def spatial_state(record: dict, arm: str, name: str) -> dict:
    gripper = f"{arm}_gripper"
    relations = set()
    if record["bilateral_contact"]:
        relations.add((gripper, "bilateral_contact_with", name))
    if record["robot_object_contact"]:
        relations.add(("robot", "touching", name))
    if record["floor_contact"]:
        relations.add((name, "touching", "bin_floor"))
    if record["inside_bin"]:
        relations.add((name, "xy_footprint_inside", "bin"))
        if record["floor_gap_m"] > .008:
            relations.add((name, "above", "bin_floor"))
    if record["grasp_distance_m"] <= .018 and record["jaw_alignment_cos"] >= .97:
        relations.add((gripper, "aligned_at_grasp_pose", name))
    if record["home_error_rad"] <= .025:
        relations.add((f"{arm}_arm", "at_home", "home_pose"))
    stable = record["linear_speed_m_s"] <= .03 and record["angular_speed_rad_s"] <= .15
    return {
        "target_object": name,
        "active_arm": arm,
        "relations": [relation(row) for row in sorted(relations)],
        "held_by": None if record["robot_object_contact"] else "none",
        "active_jaw_half_opening_m": record["jaw_half_opening_m"],
        "object_xy_footprint_inside_bin": record["inside_bin"],
        "object_bottom_gap_from_bin_floor_m": record["floor_gap_m"],
        "grasp_point_distance_m": record["grasp_distance_m"],
        "home_joint_max_error_rad": record["home_error_rad"],
        "object_below_settling_speed_limits": stable,
        "epistemic_status": "derived_from_executed_simulation",
    }


def relation(row: tuple[str, str, str]) -> dict:
    subject, predicate, object_name = row
    return {"subject": subject, "predicate": predicate, "object": object_name}


def transition(before: dict, after: dict, result: dict, stage: str) -> dict:
    def triples(state: dict) -> set[tuple[str, str, str]]:
        return {(r["subject"], r["predicate"], r["object"]) for r in state["relations"]}

    before_rel = triples(before)
    after_rel = triples(after)
    changes = [{"change": change, **relation(row)}
               for change, rows in (("removed", before_rel - after_rel), ("added", after_rel - before_rel))
               for row in sorted(rows)]
    metrics = result["local_check_results"]
    failed = [key for key, value in metrics.items() if not value]
    achieved = result["goal_met"]
    detail = DETAILS[stage] if not achieved else None
    # Keep details conditional on the actual oracle, independent of the intervention name.
    relevant_failures = {
        "approach": "grasp_distance_m" in failed,
        "grasp": {"rise_m", "bilateral_contact"}.issubset(failed),
        "insert": "floor_gap_m" in failed and after["object_bottom_gap_from_bin_floor_m"] > .008,
        "release": "robot_object_contact" in failed,
        "return": "home_error_rad" in failed,
    }
    if not achieved and not relevant_failures[stage]:
        detail = "local_criteria_unmet"
    return {
        "intent_achieved": achieved,
        "outcome_category": "progressed" if achieved else "local_goal_unmet",
        "failure_detail": detail,
        "failed_checks": failed,
        "relation_changes": changes,
        "object_changes": result["spatial_effect"],
        "check_next": [CHECKS[key] for key in (failed or list(metrics))],
        "epistemic_status": "derived_from_executed_simulation",
    }


def asset(root: Path, value: str) -> Path:
    path = Path(value)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Invalid source-relative asset {value}")
    candidate = root / path
    if not candidate.is_file():
        raise ValueError(f"Missing asset {candidate}")
    return candidate


def observation(root: Path, out: Path, rgb: dict, position: list, velocity: list, time_s: float) -> dict:
    return {
        "rgb": {name: os.path.relpath(asset(root, path), out) for name, path in rgb.items()},
        "proprio": position,
        "proprio_velocity": velocity,
        "simulation_time_s": time_s,
    }


def load_pair_arrays(root: Path, row: dict) -> tuple[dict[str, np.ndarray], np.ndarray]:
    fields = {c["id"]: c["controls_ref"] for c in row["input"]["candidates"]}
    fields["checkpoint"] = row["audit"]["checkpoint_ref"]
    files_and_keys = {key: ref.rsplit(":", 1) for key, ref in fields.items()}
    paths = {p for p, _ in files_and_keys.values()}
    if len(paths) != 1:
        raise ValueError("A pair must reference one episode archive")
    with np.load(asset(root, paths.pop()), allow_pickle=False) as archive:
        arrays = {name: archive[key].copy() for name, (_, key) in files_and_keys.items()}
    point = arrays.pop("checkpoint")
    if point.ndim != 1 or not np.isfinite(point).all() or not len(point):
        raise ValueError("Invalid integration checkpoint")
    return arrays, point


def compile_pair(root: Path, out: Path, row: dict, parent_sha256: str) -> tuple[dict, dict, dict]:
    audit = row["audit"]
    inputs = row["input"]
    targets = row["target"]
    start, stop = audit["parent_control_interval"]
    start_time, end_time = audit["start_time_s"], audit["end_time_s"]
    if (stop - start != inputs["horizon_controls"]
            or not math.isclose(end_time - start_time, (stop - start) / 30, abs_tol=1e-8)
            or audit["checkpoint_spec"] != "mjSTATE_INTEGRATION"):
        raise ValueError("Invalid group clock or integration specification")
    arrays, point = load_pair_arrays(root, row)
    if set(arrays) != {"c0", "c1"} or any(v.shape != (stop - start, 14) or not np.isfinite(v).all() for v in arrays.values()):
        raise ValueError("Invalid candidate controls")
    changed = arrays["c0"] != arrays["c1"]
    changed_rows = np.flatnonzero(changed.any(axis=1))
    point_hash = hashlib.sha256(point.tobytes()).hexdigest()
    if (not len(changed_rows) or point_hash != audit["checkpoint_sha256"]
            or not math.isclose(float(point[0]), start_time, abs_tol=1e-9)):
        raise ValueError("Invalid shared checkpoint or missing intervention")
    records = audit["candidates"]
    if set(records) != set(arrays) or set(targets) != set(arrays):
        raise ValueError("Mismatched branch IDs")
    if sum(t["goal_met"] for t in targets.values()) != 1:
        raise ValueError("Expected one local success and one local failure")
    roles = {key: "nominal" if value["generator"] == "parent_continuation" else "counterfactual"
             for key, value in records.items()}
    if sorted(roles.values()) != ["counterfactual", "nominal"]:
        raise ValueError("Expected one audited parent continuation")
    initial = observation(root, out, inputs["rgb"], inputs["proprio"], inputs["proprio_velocity"], start_time)
    before_state = spatial_state(audit["initial_privileged_observation"], inputs["arm"], inputs["target_object"])
    group = hashlib.sha256(f"{row['sample_id']}:{point_hash}".encode()).hexdigest()[:24]
    pair_fields = {"schema_version": "fineart_slow_group_views_v1", "fork_group_id": group,
                   "split_group": row["split_group"], "split_status": row["split_status"]}
    shared = {"stage": audit["stage"], "goal": inputs["goal"], "target_object": inputs["target_object"],
              "arm": inputs["arm"], "before": initial, "action_protocol": ACTIONS,
              "horizon_controls": inputs["horizon_controls"]}
    predict_candidates, compare_candidates, supervision = {}, {}, {}
    observed_paths = set(initial["rgb"].values())
    for candidate in inputs["candidates"]:
        cid = candidate["id"]
        record, result = records[cid], targets[cid]
        if (record["checkpoint_hash"] != point_hash or not 0 <= record["peak_penetration_m"] <= .003
                or record["check_evidence"]["passed"] != result["goal_met"]
                or result["goal_met"] != (roles[cid] == "nominal")):
            raise ValueError("Outcome or quality gate does not agree with branch audit")
        if roles[cid] == "counterfactual" and (
            record["first_changed_local_control"] != int(changed_rows[0])
            or record["changed_control_columns"] != np.flatnonzero(changed.any(axis=0)).tolist()
        ):
            raise ValueError("Intervention differs from the declared prefix")
        terminal = observation(root, out, result["after_rgb"], result["after_proprio"],
                               result["after_proprio_velocity"], end_time)
        if set(terminal["rgb"]) != set(initial["rgb"]) or observed_paths.intersection(terminal["rgb"].values()):
            raise ValueError("Invalid before/after visual evidence mapping")
        observed_paths.update(terminal["rgb"].values())
        path, key = candidate["controls_ref"].rsplit(":", 1)
        action = {"controls_ref": f"{os.path.relpath(asset(root, path), out)}:{key}"}
        predict_candidates[cid] = action
        compare_candidates[cid] = {**action, "after": terminal}
        after_state = spatial_state(record["terminal_privileged_observation"], inputs["arm"], inputs["target_object"])
        supervision[cid] = {"after_state": after_state,
                            "transition": transition(before_state, after_state, result, audit["stage"])}
    predict = {**pair_fields, "task": "PREDICT", "input": {**shared, "candidates": predict_candidates},
               "target": supervision}
    compare = {**pair_fields, "task": "COMPARE", "input": {**shared, "candidates": compare_candidates},
               "target": {cid: v["transition"] for cid, v in supervision.items()}}
    lineage = {**pair_fields, "parent_sample_id": row["sample_id"], "parent_jsonl_sha256": parent_sha256,
               "source_dataset": audit["source_dataset"], "source_episode": audit["source_episode"],
               "source_task_control_interval": audit["source_task_control_interval"],
               "source_alignment": audit["source_alignment"], "scene_domain": audit["state_domain"],
               "sim_control_interval": [start, stop], "checkpoint_sha256": point_hash,
               "first_intervention_control": start + int(changed_rows[0]), "shared_prefix_controls": int(changed_rows[0]),
               "branch_roles": roles, "before_state_audit": before_state,
               "parent_configuration_ref": os.path.relpath(asset(root, audit["configuration_ref"]), out)}
    return predict, compare, lineage


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, required=True, help="Existing atomic samples.jsonl")
    parser.add_argument("--schema-dir", type=Path, default=Path(__file__).resolve().parents[2] / "schemas/slow")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise ValueError("Use a fresh output directory")
    parent_validator = jsonschema.Draft202012Validator(
        json.loads((args.schema_dir / "v0.4/atomic_sample.schema.json").read_text()))
    view_schema = args.schema_dir / "v0.5/group_view.schema.json"
    view_validator = jsonschema.Draft202012Validator(json.loads(view_schema.read_text()))
    parent = args.parent.resolve()
    out = args.out.resolve()
    parent_hash = sha256(parent)
    predicts, compares, lineages = [], [], []
    stages, failures, positive_positions = Counter(), Counter(), Counter()
    episode_groups = {}
    for line in parent.read_text().splitlines():
        row = json.loads(line)
        parent_validator.validate(row)
        predict, compare, lineage = compile_pair(parent.parent, out, row, parent_hash)
        for view in (predict, compare):
            view_validator.validate(view)
        episode_group = episode_groups.setdefault(lineage["source_episode"], row["split_group"])
        if episode_group != row["split_group"]:
            raise ValueError("One source episode has multiple split groups")
        stages[row["audit"]["stage"]] += 1
        predicts.append(predict)
        compares.append(compare)
        lineages.append(lineage)
        for cid, result in predict["target"].items():
            state = result["transition"]
            if state["intent_achieved"]:
                positive_positions[cid] += 1
            else:
                failures[state["failure_detail"]] += 1
    if not predicts or len({row["fork_group_id"] for row in predicts}) != len(predicts):
        raise ValueError("Empty or duplicate fork groups")
    out.mkdir(parents=True)
    write_jsonl(out / "predict_groups.jsonl", predicts)
    write_jsonl(out / "compare_groups.jsonl", compares)
    write_jsonl(out / "lineage.jsonl", lineages)
    manifest = {
        "schema_version": "fineart_slow_group_pack_v1",
        "parent_jsonl": os.path.relpath(parent, out), "parent_jsonl_sha256": parent_hash,
        "compiler_sha256": sha256(Path(__file__)), "view_schema_sha256": sha256(view_schema),
        "source_episode_count": len(episode_groups), "groups": len(predicts),
        "candidate_examples_per_view": len(predicts) * 2, "groups_per_stage": dict(stages),
        "failure_details": dict(failures), "nominal_position_counts": dict(positive_positions),
        "action_protocol": ACTIONS, "action_hz": 30,
        "action_units": ["rad"] * 6 + ["m"] + ["rad"] * 6 + ["m"],
        "action_order": ["left joints 0..5", "left arm jaw carriage", "right joints 0..5", "right arm jaw carriage"],
        "sampling_unit": "fork_group_id", "split_status": "pilot_unassigned", "review_status": "pending",
        "artifacts_sha256": {p.name: sha256(p) for p in sorted(out.glob("*.jsonl"))},
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(manifest, ensure_ascii=False))


if __name__ == "__main__":
    main()
