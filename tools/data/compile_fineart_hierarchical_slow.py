#!/usr/bin/env python3
"""Compile full-task records and joint forecast/recovery examples from the public showcase."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def clip_target(clip: dict) -> dict:
    return {"after": clip["after"], "change": clip["change"], "checks": clip["verification"]}


PREFERRED_DEMO_FAMILY = {
    "approach": "wrong_direction",
    "grasp": "no_close",
    "insert": "wrong_destination",
    "release": "lift_before_release",
    "return": "reverse_after_withdrawal",
}


def stage_sample(episode: dict, operation: dict, stage: dict, source_path: str, variant: dict) -> dict:
    nominal = stage["nominal"]
    rows = [(nominal, None), (variant["prediction_target"], variant)]
    rows.sort(key=lambda row: hashlib.sha256(row[0]["controls_key"].encode()).digest())
    forecast, candidates, repairs, lineage = {}, [], [], {}
    for n, (clip, branch) in enumerate(rows):
        cid = str(n)
        candidates.append({"candidate_id": cid, "control_index": n})
        forecast[cid] = clip_target(clip)
        lineage[cid] = {
            "controls_key": clip["controls_key"],
            "counterfactual_id": branch["id"] if branch else None,
            "start_state_sha256": clip["start_state_sha256"],
            "end_state_sha256": clip["end_state_sha256"],
        }
        if branch is None:
            continue
        recovery = branch["recovery"]
        failed_view = recovery["input"]
        if failed_view != clip["after"] or clip["end_state_sha256"] != recovery["executed"]["start_state_sha256"]:
            raise ValueError("Recovery observation disagrees with its candidate outcome")
        repairs.append({
            "candidate_id": cid, "visibility": "after_this_candidate_executes",
            "input": {"rgb": failed_view["rgb"], "proprio": failed_view["proprio"], "executed_control_index": n},
            "target": {
                "diagnosis": branch["diagnosis"],
                "expert_plan": recovery["expert_action_description"],
                "expert_controls_key": recovery["executed"]["controls_key"],
                "result": clip_target(recovery["executed"]),
                "object_task_completion_verified": recovery["remaining_object_stages_passed"],
            },
        })
    return {
        "schema": "fineart_slow_stage_pair_v2", "sample_id": variant["id"], "fork_id": stage["fork_id"],
        "episode": episode["episode"], "episode_ref": source_path, "split_group": episode["split_group"],
        "context": {"episode_goal": episode["task"], "operation": operation["operation"],
                    "object": operation["object"], "arm": operation["arm"],
                    "object_goal": f"将当前目标骰子 {operation['object']} 放入容器并让机械臂撤离",
                    "stage": stage["stage"], "stage_goal": stage["goal"]},
        "forecast": {
            "input": {**{k: stage["input"][k] for k in ("rgb", "proprio")}, "candidates": candidates},
            "target_by_candidate": forecast,
        },
        "recoveries": repairs,
        "assets": {"trajectories": episode["trajectory_arrays"], "candidate_lineage": lineage},
    }


def episode_views(folder: Path, object_example_episode: int | None) -> tuple[int, int]:
    source = folder / "episode.json"
    episode = json.loads(source.read_text())
    tasks, stages = [], []
    for real, sim in zip(episode["real"]["object_interactions"],
                         episode["simulation"]["object_interactions"], strict=True):
        if real["operation"] != sim["operation"] or real["object"] != sim["object"]:
            raise ValueError("Unaligned object interaction")
        local = []
        for stage in sim["stages"]:
            variants = stage["counterfactuals"]
            if not variants:
                raise ValueError(f"Stage has no verified negative: {stage['fork_id']}")
            preferred = PREFERRED_DEMO_FAMILY[stage["stage"]]
            chosen = next((v for v in variants if v["intervention_family"] == preferred), variants[0])
            stage_pairs = [stage_sample(episode, sim, stage, source.name, variant) for variant in variants]
            stages.extend(stage_pairs)
            local.append(next(pair for pair in stage_pairs if pair["sample_id"] == chosen["id"]))
        tasks.append({
            "task_id": f"ep{episode['episode']}_object_{sim['operation']}", "object": sim["object"],
            "goal": local[0]["context"]["object_goal"],
            "real_evidence": {"source_action_interval": real["source_action_interval"],
                              "source_subtasks": real["source_subtasks"],
                              "first_rgb": real["keyframes"][0]["rgb"],
                              "last_rgb": real["keyframes"][-1]["rgb"]},
            "plan_view": {
                "input": {
                    **{k: local[0]["forecast"]["input"][k] for k in ("rgb", "proprio")},
                    "goal": local[0]["context"]["object_goal"],
                },
                "target": [{"order": index, "stage": row["context"]["stage"], "goal": row["context"]["stage_goal"],
                            "outcome_checks": list(s["nominal"]["verification"]),
                            "stage_sample_id": row["sample_id"]}
                           for index, (row, s) in enumerate(zip(local, sim["stages"], strict=True), 1)],
            },
        })
    write_json(folder / "joint_stage_examples.json", stages)
    write_json(folder / "task_hierarchy.json", {
        "schema": "fineart_slow_task_hierarchy_v1", "episode": episode["episode"], "split_group": episode["split_group"],
        "goal": episode["task"], "episode_ref": source.name, "stage_samples_ref": "joint_stage_examples.json",
        "object_tasks_in_demonstrated_order": tasks,
    })
    if episode["episode"] == object_example_episode:
        first = tasks[0]
        first_stage_ids = {row["stage_sample_id"] for row in first["plan_view"]["target"]}
        write_json(folder / "object_1_sample.json", {
            "schema": "fineart_slow_object_example_v2", "episode": episode["episode"],
            "split_group": episode["split_group"], "episode_goal": episode["task"], "task": first,
            "stages": [stage for stage in stages if stage["sample_id"] in first_stage_ids],
            "executed_full_task_comparison": "full_object_comparison/comparison.json",
        })
    return len(tasks), len(stages)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("showcase", type=Path)
    parser.add_argument("--object-example-episode", type=int)
    args = parser.parse_args()
    for path in sorted((args.showcase / "episodes").iterdir()):
        if (path / "episode.json").exists():
            print(path.name, episode_views(path, args.object_example_episode))


if __name__ == "__main__":
    main()
