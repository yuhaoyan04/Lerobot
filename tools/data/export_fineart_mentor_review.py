#!/usr/bin/env python3
"""Project verified FineART windows into a self-contained mentor review."""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil

import numpy as np
from tokenizers import Tokenizer

from export_fineart_guide_pilot import (
    CAMERAS, SUBTASK, TARGET, TASK, chat, compact, jsonl, read_json, sha256, validate_rows,
)
from fineart_action_protocol import parse_response, validate_context

GUIDE_REVISION = "c24f404c2c07d26c2b5adeec07068d177e28106d"
RELEASE = "Set the right big violet die down in the green bin, release it, and lift the right gripper clear."
PHRASINGS = {
    "Put the yellow dice into the green bin": "Place the yellow dice inside the green bin.",
    SUBTASK: "Using the right arm, pick up and raise the large violet die on the right.",
    RELEASE: "Use the right gripper to put down the right big violet die inside the green bin, then open the jaws and raise them clear.",
}
PREDICT_PROMPT = (
    "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict "
    "the local physical result. Return JSON with outcome_category, failure_code, and after_state. "
    "Object positions are in cm in the named frame. Command and robot position units are mm."
)
CONTROL_PROMPT = (
    "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. "
    "Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. "
    "Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. "
    "Briefly state the observation and action check in <think>, then output JSON with progress and "
    "synchronized left and right steps. Use wait for an unchanged arm."
)


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def split_user(row):
    return row["messages"][1]["content"].rsplit("\n", 1)


def attach_metadata(row, evidence, fork=None):
    row["scene_id"] = "ep36743" if row["visual_domain"] == "real" else "ep36743_obj1"
    if row["sample_type"] == "predict":
        row["sample_type"] = "counterfactual_predict"
    if row["sample_type"] == "counterfactual_predict":
        row["messages"][0]["content"] = PREDICT_PROMPT
        row["branch_type"] = "nominal" if evidence["branch_role"] == "nominal" else "counterfactual"
    else:
        row["cot_style"] = "fast" if row["visual_domain"] == "real" else "free"
    if fork:
        row["fork_group_id"] = fork
    return row


def release_outcome(point, passed):
    measure = point["measurement"]
    category = "progressed" if passed else "stalled_or_noop"
    return {
        "outcome_category": category, "failure_code": None if passed else "RETAINED_GRASP",
        "after_state": {
            "object_frame": "fineart_trossen_world",
            "objects": [{
                "name": TARGET, "pos_cm": [round(x, 1) for x in point["object_position_trossen_cm"]],
                "held_by": "right" if measure["bilateral_contact"] else "none",
                "zone": None, "major_axis": None, "grasp_part": None, "stabilized_by": "none",
                "inside_bin_xy_extent": measure["inside_bin"], "supported_by_bin_floor": measure["floor_contact"],
            }],
        },
    }


def release_rows(run):
    branches = run["branches"]
    points = run["viewpoints"]
    fork = run["fork_group_id"]
    rows, records = [], []
    recipes = [
        ("act", "slow_start_plan", "nominal", "release_start",
         "The die is at the bin floor while the right jaws still hold it. Open the jaws before lifting clear. "
         "Check that the die stays in the bin."),
        ("predict_a", "counterfactual_predict", "nominal", "release_start", None),
        ("predict_b", "counterfactual_predict", "negative", "release_start", None),
        ("recover", "slow_perturbation_replan", "recovery", "release_negative_end",
         "The die rose with the right jaws and is above the bin floor. Lower it to the floor, then open and "
         "lift the gripper away. Check that the die stays supported."),
    ]
    for suffix, sample_type, name, input_name, reasoning in recipes:
        branch = branches[name]
        current = points[input_name]
        next_point = points[f"release_{name}_end"]
        if branch["start_sha256"] != current["checkpoint_sha256"] or branch["end_sha256"] != next_point["checkpoint_sha256"]:
            raise ValueError(f"Release checkpoint chain broke at {name}")
        context = {"task": TASK, "subtask": RELEASE, "position_unit": "mm", **branch["context"]}
        action = parse_response(branch["action"])
        validate_context(action, context)
        if context["state"] != current["state"]:
            raise ValueError("Release action and observation origin differ")
        result = release_outcome(next_point, branch["goal"]["passed"])
        if sample_type == "counterfactual_predict":
            context.update(candidate=action, object_frame=run["command_frame"])
            system, answer = PREDICT_PROMPT, compact(result)
        else:
            system, answer = CONTROL_PROMPT, f"<think>{reasoning}</think>\n{branch['action']}"
        row_id = f"{fork}_{suffix}"
        evidence = {
            "schema": "fineart_mentor_evidence_v1", "sample_id": row_id, "visual_domain": "sim",
            "source_dataset": run["source_dataset"], "source_episode": run["source_episode"],
            "split_group": run["split_group"], "source_interaction_interval": run["source_task_control_interval"],
            "images_before": current["images"], "images_after_audit": next_point["images"],
            "fork_group_id": fork, "stage": "release", "branch_role": name,
            "initial_sha256": branch["start_sha256"], "terminal_sha256": branch["end_sha256"],
            "observed_outcome": result, "outcome_vocabulary": "wmllm_guide_c24f404c",
            "label_origin": "executed_mujoco_outcome", "scope": run["scope"],
            "physical_measurement": next_point["measurement"],
            "before_robot_state": current["state"], "after_robot_state": next_point["state"],
            "trace": {"file": "sim_release_trace.npz", "qpos_key": branch["qpos_key"],
                      "qvel_key": branch["qvel_key"], "controls_key": branch["controls_key"],
                      "end_state_key": branch["end_state_key"]},
        }
        rows.append(attach_metadata(chat(row_id, sample_type, "sim", run["split_group"], current["images"],
                                         system, context, answer), evidence, fork))
        records.append(evidence)
    group = {
        "fork_group_id": fork, "split_group": run["split_group"], "stage": "release",
        "act_sample": rows[0]["sample_id"], "nominal_sample": rows[1]["sample_id"],
        "negative_sample": rows[2]["sample_id"], "recovery_sample": rows[3]["sample_id"],
        "start_sha256": points["release_start"]["checkpoint_sha256"],
        "failure_sha256": points["release_negative_end"]["checkpoint_sha256"],
        "negative_count": 1,
    }
    return rows, records, group


def load_grasp_and_real(pilot, out):
    real = next(row for row in read_jsonl(pilot / "sft_chat_real.jsonl") if row["sample_id"] == "ep36743_f03087_act")
    sim = read_jsonl(pilot / "sft_chat_sim_preview.jsonl")
    group, = read_jsonl(pilot / "fork_groups.jsonl")
    group["stage"] = "grasp"
    source_records = {row["sample_id"]: row for row in read_jsonl(pilot / "world_state_records.jsonl")}
    records = [source_records[row["sample_id"]] for row in (real, *sim)]
    for row, evidence in zip((real, *sim), records, strict=True):
        for relative in list(evidence["images_before"].values()) + list(evidence.get("images_after_audit", {}).values()):
            shutil.copyfile(pilot / relative, out / relative)
        fork = group["fork_group_id"] if row["visual_domain"] == "sim" else None
        attach_metadata(row, evidence, fork)
        if row["sample_type"] == "counterfactual_predict":
            output = json.loads(row["messages"][2]["content"])
            output["failure_code"] = "MISSED_GRASP" if row["branch_type"] == "counterfactual" else None
            row["messages"][2]["content"] = compact(output)
    return real, sim, records, group


def validate_pairs(rows, records, groups, out):
    row_by_id = {row["sample_id"]: row for row in rows}
    by_id = {record["sample_id"]: record for record in records}
    for group in groups:
        positive_id, negative_id, recovery_id = (group[name] for name in ("nominal_sample", "negative_sample", "recovery_sample"))
        positive, negative, recovery = (row_by_id[s] for s in (positive_id, negative_id, recovery_id))
        user_a, user_b = (json.loads(split_user(r)[1]) for r in (positive, negative))
        action_a, action_b = (u.pop("candidate") for u in (user_a, user_b))
        if (user_a != user_b or positive["images"] != negative["images"] or action_a == action_b
                or positive["messages"][0] != negative["messages"][0]):
            raise ValueError("Positive and negative differ outside their candidate in model input")
        if (by_id[positive_id]["initial_sha256"] != by_id[negative_id]["initial_sha256"]
                or by_id[negative_id]["terminal_sha256"] != by_id[recovery_id]["initial_sha256"]
                or recovery["images"] != [by_id[negative_id]["images_after_audit"][key] for key in CAMERAS]):
            raise ValueError("Prediction or recovery no longer uses the actual physical origin")
        if not all((out / image).is_file() for image in recovery["images"]):
            raise ValueError("Missing recovery input view")


def render_variants(rows):
    variants = []
    for base in rows:
        row = deepcopy(base)
        prefix, original = split_user(row)
        context = json.loads(original)
        original_task = context["subtask"]
        context["subtask"] = PHRASINGS[original_task]
        row["messages"][1]["content"] = prefix + "\n" + compact(context)
        row["template_id"] = "audited_subtask_paraphrase_v1"
        row["base_sample_id"] = base["sample_id"]
        base_context = json.loads(original)
        if base_context.pop("subtask") == context.pop("subtask") or base_context != context:
            raise ValueError("Language variants may only alter the subtask phrasing")
        if row["messages"][0] != base["messages"][0] or row["messages"][2] != base["messages"][2]:
            raise ValueError("Language variant changed system or assistant")
        if row["images"] != base["images"]:
            raise ValueError("Language variant changed the current images")
        variants.append(row)
    return variants


def audit_release(run, out):
    trace = out / "sim_release_trace.npz"
    if sha256(trace) != run["trace_sha256"]:
        raise ValueError("Release audit trace changed")
    with np.load(trace) as stored:
        for name in ("nominal", "negative", "recovery"):
            branch = run["branches"][name]
            result = run["viewpoints"][f"release_{name}_end"]["measurement"]
            terminal = stored[branch["end_state_key"]]
            if branch["end_sha256"] != hashlib.sha256(terminal.tobytes()).hexdigest():
                raise ValueError("Release terminal checksum differs")
            if branch["goal"]["passed"] != (name != "negative"):
                raise ValueError("Unexpected release outcome")
            if name == "negative":
                if not result["bilateral_contact"] or result["floor_contact"]:
                    raise ValueError("Negative does not represent retained grasp")
            else:
                follow = run["follow_on"][name]
                if not follow["goal"]["passed"] or follow["start_sha256"] != branch["end_sha256"]:
                    raise ValueError("Disconnected or failed subsequent return")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--tokenizer", type=Path, required=True)
    args = parser.parse_args()
    out = args.out
    run = read_json(out / "sim_release_run.json")
    audit_release(run, out)
    real, grasp, source_records, grasp_group = load_grasp_and_real(args.pilot, out)
    for name in ("sim_grasp_trace.npz", "sim_grasp_run.json"):
        shutil.copyfile(args.pilot / name, out / name)
    for point in read_json(out / "sim_grasp_run.json")["viewpoints"].values():
        for relative in point["images"].values():
            target = out / relative
            if not target.is_file():
                shutil.copyfile(args.pilot / relative, target)
    release, release_records, release_group = release_rows(run)
    rows, records = [real, *grasp, *release], source_records + release_records
    groups = [grasp_group, release_group]
    variant = render_variants(rows)
    tokenizer = Tokenizer.from_file(str(args.tokenizer))
    group_id = run["split_group"]
    for batch in (rows, variant):
        validate_pairs(batch, records, groups, out)
        counts = validate_rows(batch, records, tokenizer, out, group_id)
    jsonl(out / "sft_chat_real.jsonl", [real])
    jsonl(out / "sft_chat_sim_preview.jsonl", grasp + release)
    jsonl(out / "sft_chat_wording_preview.jsonl", variant)
    jsonl(out / "world_state_records.jsonl", records)
    jsonl(out / "fork_groups.jsonl", groups)
    (out / "validation.json").write_text(json.dumps({
        "guide_revision": GUIDE_REVISION, "episode": run["source_episode"], "split_group": group_id,
        "canonical_rows": len(rows), "wording_variants_same_observations": len(variant),
        "physical_forks": len(groups), "new_replayed_release_rows": len(release),
        "max_assistant_tokens": max(counts.values()), "assistant_tokens": counts,
        "tokenizer_sha256": sha256(args.tokenizer), "exporter_sha256": sha256(Path(__file__)),
        "image_size": [640, 360], "source_grasp_run_sha256": run["source_grasp_run_sha256"],
        "training_status": "not_started", "variant_policy": "choose one wording per physical row",
    }, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(rows)} base rows, {len(variant)} variants of the same rows, {len(groups)} verified forks.")


if __name__ == "__main__":
    main()
