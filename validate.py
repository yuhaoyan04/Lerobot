#!/usr/bin/env python3
"""Check the standalone FineART showcase data and asset links."""
from collections import Counter
import json
from pathlib import Path

import numpy as np


def verify_clip(arrays, clip, folder):
    n = clip["steps"]
    assert arrays[clip["controls_key"]].shape == (n, 14)
    assert all(len(arrays[clip[key]]) == n + 1 for key in ("qpos_key", "qvel_key"))
    assert (folder / clip["after"]["rgb"]).is_file()


def verify_episode(folder):
    data = json.loads((folder / "episode.json").read_text())
    samples = json.loads((folder / data["training_examples"]).read_text())
    stats = json.loads((folder / "summary.json").read_text())
    real = data["real"]
    sim = data["simulation"]
    assert data["alignment"]["frame_alignment"] is None
    assert len(real["object_interactions"]) == len(sim["object_interactions"]) == stats["objects"]
    for path in (real["video_preview"], sim["nominal_preview"], sim["fork_preview"]):
        assert (folder / path).is_file()
    totals = Counter()
    last_clip = None
    with np.load(folder / data["trajectory_arrays"], allow_pickle=False) as arrays:
        start, stop = real["source_action_interval"]
        assert arrays["real_action"].shape == (stop - start, 14)
        assert arrays["real_state"].shape == (stop - start + 1, 14)
        assert np.array_equal(arrays["real_frame_index"], np.arange(start, stop + 1))
        for real_op, sim_op in zip(real["object_interactions"], sim["object_interactions"], strict=True):
            assert real_op["operation"] == sim_op["operation"] and real_op["object"] == sim_op["object"]
            assert real_op["source_subtasks"]
            assert len(sim_op["stages"]) == 5
            for image in real_op["keyframes"]:
                assert (folder / image["rgb"]).is_file()
                np.testing.assert_array_equal(image["proprio"], arrays["real_state"][image["source_frame_index"] - start])
                assert image["alignment_error_s"] <= .51 / 30
            for stage in sim_op["stages"]:
                totals["stages"] += 1
                nominal = stage["nominal"]
                verify_clip(arrays, nominal, folder)
                assert (folder / stage["input"]["rgb"]).is_file()
                assert stage["input"]["integration_state_sha256"] == nominal["start_state_sha256"]
                assert nominal["after"]["world_state"]["local_goal_passed"]
                if last_clip is not None:
                    assert last_clip["end_state_sha256"] == nominal["start_state_sha256"]
                    np.testing.assert_array_equal(arrays[last_clip["qpos_key"]][-1], arrays[nominal["qpos_key"]][0])
                last_clip = nominal
                for fork in stage["counterfactuals"]:
                    totals["counterfactuals"] += 1
                    wrong = fork["prediction_target"]
                    recovery = fork["recovery"]
                    fixed = recovery["executed"]
                    verify_clip(arrays, wrong, folder)
                    verify_clip(arrays, fixed, folder)
                    assert wrong["start_state_sha256"] == nominal["start_state_sha256"]
                    assert wrong["steps"] == nominal["steps"]
                    assert wrong["end_state_sha256"] == fixed["start_state_sha256"]
                    assert not wrong["after"]["world_state"]["local_goal_passed"]
                    assert fixed["after"]["world_state"]["local_goal_passed"]
                    assert recovery["remaining_object_stages_passed"]
                    for field in ("qpos_key", "qvel_key"):
                        cut = fork["first_changed_control"] + 1
                        np.testing.assert_array_equal(arrays[nominal[field]][:cut], arrays[wrong[field]][:cut])
                        np.testing.assert_array_equal(arrays[wrong[field]][-1], arrays[fixed[field]][0])
        for sample in samples:
            totals[sample["task"]] += 1
            assert sample["input"].keys() == {"rgb", "proprio"}
            assert (folder / sample["input"]["rgb"]).is_file()
            assert (folder / sample["target"]["state"]["rgb"]).is_file()
            ref = sample["assets"]["controls_key"] if sample["task"] == "PREDICT" else sample["target"]["controls_key"]
            assert arrays[ref].shape[1] == 14 and np.isfinite(arrays[ref]).all()
    assert totals["stages"] == stats["stages"]
    assert totals["counterfactuals"] == totals["RECOVER"] == stats["counterfactuals"] == stats["recover"]
    assert totals["PREDICT"] == stats["predict"] == totals["stages"] + totals["counterfactuals"]
    return totals


def verify_hierarchy(folder):
    task_file = folder / "task_hierarchy.json"
    if not task_file.is_file():
        return
    tasks = json.loads(task_file.read_text())
    episode = json.loads((folder / tasks["episode_ref"]).read_text())
    bundles = json.loads((folder / tasks["stage_samples_ref"]).read_text())
    stage_rows = {s["fork_id"]: s for op in episode["simulation"]["object_interactions"] for s in op["stages"]}
    branches = {branch["id"]: row["fork_id"] for row in stage_rows.values() for branch in row["counterfactuals"]}
    lookup = {bundle["sample_id"]: bundle for bundle in bundles}
    assert len(bundles) == len(lookup) and lookup.keys() == branches.keys()
    hierarchy_stages = [stage["stage_sample_id"] for task in tasks["object_tasks_in_demonstrated_order"]
                        for stage in task["plan_view"]["target"]]
    assert [lookup[ident]["fork_id"] for ident in hierarchy_stages] == list(stage_rows)
    with np.load(folder / episode["trajectory_arrays"], allow_pickle=False) as archive:
        for bundle in bundles:
            assert branches[bundle["sample_id"]] == bundle["fork_id"]
            stage = stage_rows[bundle["fork_id"]]
            forecast = bundle["forecast"]
            assert forecast["input"].keys() == {"rgb", "proprio", "candidates"}
            assert forecast["input"]["rgb"] == stage["input"]["rgb"]
            targets = forecast["target_by_candidate"]
            lineage = bundle["assets"]["candidate_lineage"]
            assert {c["candidate_id"] for c in forecast["input"]["candidates"]} == set(targets) == set(lineage)
            assert sum(t["after"]["world_state"]["local_goal_passed"] for t in targets.values()) == 1
            failures = {cid for cid, target in targets.items() if not target["after"]["world_state"]["local_goal_passed"]}
            assert len(targets) == 2 and len(failures) == len(bundle["recoveries"]) == 1
            assert failures == {r["candidate_id"] for r in bundle["recoveries"]}
            assert {lineage[cid]["counterfactual_id"] for cid in failures} == {bundle["sample_id"]}
            assert len({archive[row["controls_key"]].shape for row in lineage.values()}) == 1
            assert all(s["start_state_sha256"] == stage["input"]["integration_state_sha256"] for s in lineage.values())
            for recovery in bundle["recoveries"]:
                cid = recovery["candidate_id"]
                assert recovery["input"]["executed_control_index"] == int(cid)
                assert recovery["input"]["rgb"] == targets[cid]["after"]["rgb"]
                assert recovery["target"]["object_task_completion_verified"]
                assert archive[recovery["target"]["expert_controls_key"]].shape[1] == 14

    example_path = folder / "object_1_sample.json"
    if not example_path.is_file():
        return
    example = json.loads(example_path.read_text())
    assert example["stages"] == [lookup[ident] for ident in hierarchy_stages[:5]]
    path = folder / example["executed_full_task_comparison"]
    comparison = json.loads(path.read_text())
    assert (path.parent / comparison["preview"]).is_file()
    assert not comparison["without_recovery"]["object_task_passed"]
    assert comparison["after_recovery"]["object_task_passed"]
    pair = next(b for b in stage_rows[comparison["fork_id"]]["counterfactuals"] if b["id"] == comparison["branch"])
    suffix_start = (pair["prediction_target"]["end_state_sha256"], pair["recovery"]["executed"]["end_state_sha256"])
    with np.load(path.parent / comparison["trajectory_arrays"], allow_pickle=False) as arrays:
        suffixes = [comparison[key]["suffix"] for key in ("without_recovery", "after_recovery")]
        for initial_hash, suffix in zip(suffix_start, suffixes, strict=True):
            assert [stage["stage"] for stage in suffix] == ["insert", "release", "return"]
            for row in suffix:
                assert row["valid"] and row["start_state_sha256"] == initial_hash
                assert (path.parent / row["rgb"]).is_file()
                initial_hash = row["end_state_sha256"]
        for a, b in zip(*suffixes, strict=True):
            np.testing.assert_array_equal(arrays[a["controls_key"]], arrays[b["controls_key"]])


def verify_real_start_candidate(folder):
    candidate_path = folder / "real_start_slow_candidate.json"
    if not candidate_path.is_file():
        return
    candidate = json.loads(candidate_path.read_text())
    audit = json.loads((folder / "real_start_slow_audit.json").read_text())
    episode = json.loads((folder / "episode.json").read_text())
    assert candidate.keys() == {"input", "target_text"}
    prompt = candidate["input"]
    assert prompt.keys() == {"initial_rgb", "task", "initial_proprio"}
    actual = episode["real"]["object_interactions"][audit["operation"] - 1]["keyframes"][0]
    assert actual["epistemic_status"] == "observed"
    assert prompt["initial_rgb"] == actual["rgb"] and (folder / actual["rgb"]).is_file()
    assert prompt["initial_proprio"] == [round(v, 5) for v in actual["proprio"]]
    assert audit["source_frame_index"] == actual["source_frame_index"]
    text = candidate["target_text"]
    assert isinstance(text, str) and len(text.splitlines()) == len(audit["stages"]) == 5
    assert all(ext not in text.lower() for ext in (".jpg", ".png", ".gif", ".npz"))
    sha = episode["simulation"]["scene_sha256"]
    replay = json.loads((folder.parent.parent / "source_action_replay_alignment.json").read_text())
    selected_replay = next(row for row in replay["episodes"] if row["episode"] == episode["episode"])
    assert sha == selected_replay["scene_sha256"]
    assert audit["gate"]["recorded_action_replay_passed"] == selected_replay["all_recorded_action_trials_passed"]
    if not audit["gate"]["recorded_action_replay_passed"] or audit["gate"]["real_object_pose_error_m"] is None:
        assert not audit["training_ready"]
    refs = audit["audit_only"]
    with np.load(folder / refs["trajectory_arrays"], allow_pickle=False) as arrays:
        action, state = (arrays[refs[key]["key"]][slice(*refs[key]["interval"])]
                         for key in ("real_action_rows", "real_state_rows"))
        assert len(state) == len(action) + 1
        np.testing.assert_array_equal(state[0], actual["proprio"])
        np.testing.assert_array_equal(state[1:], action)
    for stage in audit["stages"]:
        assert all(img != prompt["initial_rgb"] and (folder / img).is_file() for img in stage["review_images"].values())


def verify_recorded_act(folder):
    manifest = folder / "real_act_windows_audit.json"
    if not manifest.is_file():
        return
    audit = json.loads(manifest.read_text())
    rows = [json.loads(line) for line in (folder / "real_act_windows.jsonl").read_text().splitlines()]
    first = json.loads((folder / "real_start_slow_act.json").read_text())
    episode = json.loads((folder / "episode.json").read_text())
    assert rows and first == rows[0]
    assert audit["label_origin"] == "recorded_real_joint_targets_transcoded_by_pinned_FK"
    assert audit["source_actions"] == episode["real"]["object_interactions"][0]["source_action_interval"]
    assert first["images"] == [episode["real"]["object_interactions"][0]["keyframes"][0]["rgb"]]
    cursor, end = audit["source_actions"]
    steps = 0
    with np.load(folder / episode["trajectory_arrays"], allow_pickle=False) as archive:
        for row, trace in zip(rows, audit["windows"], strict=True):
            start, stop = trace["source_actions"]
            assert start == cursor < stop
            cursor = stop
            assert row["sample_id"] == trace["sample_id"]
            assert trace["rgb_action_start_error_s"] < .001
            assert len(row["images"]) == 1 and Path(row["images"][0]).name.startswith("real_")
            assert (folder / row["images"][0]).is_file()
            system, user, assistant = row["messages"]
            assert [m["role"] for m in (system, user, assistant)] == ["system", "user", "assistant"]
            assert user["content"].count("<image>") == 1
            prompt = json.loads(user["content"].partition(chr(10))[2])
            assert prompt.keys() == {"task", "state", "action_profile"}
            assert set(prompt["state"]) == {"left", "right"}
            reply = assistant["content"]
            if row["task_type"] == "slow_act":
                assert reply.startswith("<think>") and "</think>" in reply
            reply = json.loads(reply.split("</think>", 1)[-1])
            assert set(reply) == {"progress", "steps"}
            assert len(reply["steps"]) == len(trace["source_step_ticks"])
            assert 1 <= len(reply["steps"]) <= audit["max_steps_per_window"]
            assert all(set(step) == {"left", "right"} for step in reply["steps"])
            assert sum(trace["source_step_ticks"]) == stop - start
            steps += len(reply["steps"])
            origin = episode["real"]["npz_offset_source_frame"]
            np.testing.assert_array_equal(archive["real_state"][start - origin], trace["source_joint_state"])
    assert cursor == end and steps == audit["total_controller_steps"]
    assert audit["serialized_roundtrip"]["checked_windows"] == len(rows)


def verify_full_episode(folder):
    directory = folder / "full_episode"
    source = directory / "full_episode_sample.json"
    if not source.is_file():
        return
    episode = json.loads(source.read_text())
    assert (directory / episode["video"]).is_file()
    initial = episode["initial_observation"]
    assert (directory / initial["rgb"]).is_file()
    assert initial["frame"] == episode["first_observable_frame"]
    windows = {row["id"]: row for row in episode["control_windows"]}
    rows = [json.loads(line) for line in (directory / episode["act_training_projection"]).read_text().splitlines()]
    assert len(rows) == episode["unrolled_action_sample_count"]
    assert {row["sample_id"] for row in rows} == {
        key for key, item in windows.items() if item["observation_usable"]
    }
    cursor = 0
    seen_windows = set()
    fallbacks = set()
    with np.load(directory / episode["source_arrays"], allow_pickle=False) as arrays:
        state = arrays["states"]
        actions = arrays["actions_with_next_observation"]
        assert state.shape == (episode["source_state_count"], 14)
        assert actions.shape == (episode["source_action_count_with_next_observation"], 14)
        assert len(actions) + 1 == len(state)
        assert arrays["terminal_action_without_next_observation"].shape == (14,)
        np.testing.assert_array_equal(arrays["frame_indices"], np.arange(len(state)))
        np.testing.assert_array_equal(state[1:], actions)
        for segment in episode["segments"]:
            lo, hi = segment["source_action_interval"]
            assert lo == cursor < hi <= len(actions)
            cursor = hi
            assert segment["fact"]["action_rows"] == [lo, hi]
            assert segment["fact"]["state_rows"] == [lo, hi + 1]
            for obs in segment["fact"]["keyframes"]:
                assert lo <= obs["frame"] <= hi and (directory / obs["rgb"]).is_file()
                assert abs(obs["timestamp_s"] - float(arrays["timestamps_s"][obs["frame"]])) < 1e-6
            act_interval = segment["fact"].get("act_source_interval")
            current = act_interval[0] if act_interval else lo
            for ident in segment["fact"]["act_window_ids"]:
                window = windows[ident]
                start, end = window["source_action_interval"]
                assert start == current < end <= hi and window["segment_id"] == segment["id"]
                current = end
                assert ident not in seen_windows
                seen_windows.add(ident)
                assert sum(window["source_step_ticks"]) == end - start
                assert len(window["control_steps"]) == len(window["source_step_ticks"])
                assert 1 <= len(window["control_steps"]) <= episode["max_control_steps_per_window"]
                assert (directory / window["current_rgb"]).is_file()
            if segment["fact"]["act_status"] == "compiled_recorded_targets":
                assert act_interval == [max(lo, episode["first_observable_frame"]), hi] and current == hi
            if segment["annotation_status"] == "unlabeled":
                assert segment["source_annotation"] is None
                fallbacks.update(segment["fact"]["act_window_ids"])
            sim = segment["simulation_review"]
            assert not sim["real_conditioned_counterfactual_accepted"]
            if sim["status"] == "fact_only":
                assert "stages" not in sim
                continue
            assert sim["status"] == "adapted_simulation_review_only"
            assert len(sim["stages"]) == 5
            with np.load(directory / sim["trajectory_arrays"], allow_pickle=False) as sim_arrays:
                for stage in sim["stages"]:
                    assert (directory / stage["shared_start_rgb"]).is_file()
                    for key in ("nominal", "counterfactual", "recovery"):
                        branch = stage[key]
                        assert (directory / branch["after_rgb"]).is_file()
                        assert sim_arrays[branch["controls_key"]].shape[1] == 14
    assert cursor == episode["source_action_count_with_next_observation"]
    assert seen_windows == set(windows)
    for row in rows:
        window = windows[row["sample_id"]]
        assert row["images"] == [window["current_rgb"]]
        prompt = json.loads(row["messages"][1]["content"].partition(chr(10))[2])
        assert set(prompt) == {"task", "state", "action_profile"}
        assert row["messages"][1]["content"].count("<image>") == 1
        assert prompt["state"] == window["state"]
        decoded = json.loads(row["messages"][-1]["content"].split("</think>", 1)[-1])
        assert decoded["steps"] == window["control_steps"]
        if row["sample_id"] in fallbacks:
            assert prompt["task"] == episode["task"] and decoded["progress"] is None


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    episodes = sorted((root / "episodes").glob("*/episode.json"))
    assert episodes, "No episode examples found"
    totals = Counter()
    for path in episodes:
        summary = verify_episode(path.parent)
        verify_hierarchy(path.parent)
        verify_real_start_candidate(path.parent)
        verify_recorded_act(path.parent)
        verify_full_episode(path.parent)
        totals.update(summary)
        print(path.parent.name, dict(summary))
    print("All episodes", dict(totals))
