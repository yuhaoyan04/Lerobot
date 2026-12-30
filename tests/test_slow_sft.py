"""Invariants of the short-view projection. Fixtures are synthetic, never physics evidence."""
import json
import sys
from copy import deepcopy
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/data"))
from export_slow_sft import admit, project_windows
from fineart_sft_source import check_state, single_change
from slow_sft import fork_views, matched_layouts, real_views, result


def frame(i):
    pose = {"position_mm": [i, 0, 0], "carriage_mm": i, "quaternion_xyzw": [0, 0, 0, 1]}
    return dict(state={"left": pose, "right": pose}, images={"cam": f"{i}.jpg"},
                pos_cm=[0, 0, i], checkpoint=f"hidden{i}")


def item(i, name, success=True):
    return dict(window_id=name, episode_id="one", segment_id="interaction", environment="real",
                object_interaction=True, task="lift", subtask="lift die", action_profile={},
                source_fps=30, command_frame="world", step_ticks=[5], before=frame(i), after=frame(i+1),
                action={"steps": [{"left": ["wait"], "right": ["move y +1.0" if success else "move y -1.0"]}]},
                fork_group_id="secret", stage="grasp", goal_met=success,
                measurement=dict(bilateral_contact=success, inside_bin=False, floor_contact=False, rise_m=0))


def answer(view):
    return json.loads(view.row["messages"][-1]["content"])


def test_causal_rollout_and_history():
    w = [item(i, str(i)) for i in range(3)]
    groups = real_views(w)
    assert [g[0].kind for g in groups] == ["ACT", "ACT", "ROLLOUT2", "ACT"]
    rollout = groups[2][0]
    assert rollout.row["images"] == ["0.jpg"]
    assert answer(rollout)["rollout"][1]["predicted_change_mm"]["right"] == [1, 0, 0, 1]
    assert "step_ticks" not in rollout.row["messages"][1]["content"]
    assert groups[-1][0].evidence == ["1", "2"]
    w[1]["after"]["state"]["left"]["position_mm"][0] = 42
    revised = real_views(w[:2])[2][0]
    assert rollout.row["messages"][:2] == revised.row["messages"][:2]
    assert answer(rollout) != answer(revised)


def test_segment_reset_and_gap():
    w = [item(i, str(i)) for i in range(2)]
    w[1]["segment_id"] = "other"
    assert len(project_windows(w)) == 2
    w[1]["segment_id"] = "interaction"
    w[1]["before"]["checkpoint"] = "disconnected"
    with pytest.raises(ValueError, match="Disconnected"):
        real_views(w)


def test_fork_visibility_recovery_and_budget():
    fork = dict(nominal=item(0, "a"), negative=item(0, "b", False), recovery=item(1, "r"))
    views = fork_views(fork, True)
    assert answer(views[3])["choice"] == "B"
    assert answer(views[4])["diagnosis"] == "MISSED_GRASP"
    assert views[4].row["images"] == ["1.jpg"]
    for view in views:
        text = json.dumps(view.row["messages"][:2])
        assert all(k not in text for k in ("secret", "hidden", "MISSED_GRASP", "negative"))
    class Meter:
        def measure(self, row, root):
            return {"total": 11 if row == views[2].row else 10}
    rows, lineage, rejects = admit([views], Meter(), Path("."), 10)
    assert not rows and not lineage and len(rejects[0]["ids"]) == 5
    assert len(admit([views], Meter(), Path("."), 11)[0]) == 5
    fork["recovery"]["before"]["checkpoint"] = "other"
    with pytest.raises(ValueError, match="recovery"):
        fork_views(fork, False)


def test_layout_requires_flip_identical_text_and_different_images():
    pair = [item(0, "a"), item(0, "b", False)]
    new = deepcopy(pair[::-1])
    for w, old in zip(new, pair):
        w["action"] = old["action"]
        w["before"]["images"]["cam"] = "new.jpg"
    assert len(matched_layouts(pair + new)) == 6
    new[1]["subtask"] = new[0]["subtask"] = "leak"
    with pytest.raises(ValueError, match="identical"):
        matched_layouts(pair + new)
    with pytest.raises(ValueError, match="different images"):
        matched_layouts(pair * 2)


def test_release_requires_physical_outcome_and_valid_state():
    w = item(0, "neg", False)
    w["stage"] = "release"
    w["measurement"]["inside_bin"] = True
    with pytest.raises(ValueError, match="Unclassified"):
        result(w)
    w["measurement"]["bilateral_contact"] = True
    assert result(w)["failure_code"] == "RETAINED_GRASP"
    state = w["before"]["state"]
    state["left"]["carriage_mm"] = float("nan")
    with pytest.raises(ValueError, match="arm"):
        check_state(state)
    a = item(0, "a")["action"]
    b = item(0, "b", False)["action"]
    assert single_change(a, b, "right")["step_index"] == 0
    b["steps"][0]["right"].append("grip -1.00")
    with pytest.raises(ValueError, match="single-axis"):
        single_change(a, b, "right")
