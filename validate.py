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


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    episodes = sorted((root / "episodes").glob("*/episode.json"))
    assert episodes, "No episode examples found"
    totals = Counter()
    for path in episodes:
        summary = verify_episode(path.parent)
        totals.update(summary)
        print(path.parent.name, dict(summary))
    print("All episodes", dict(totals))
