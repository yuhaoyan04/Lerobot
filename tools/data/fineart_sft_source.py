"""Adapters from FineART full_episode v1 and executed MuJoCo groups to trajectory windows."""
from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np

from fineart_action_protocol import parse_response, validate_context
from robot_profile import strict_json
from slow_sft import result

FRAME = "fineart_trossen_world"
CAMS = ("cam_high", "cam_low", "cam_left_wrist", "cam_right_wrist")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok: bool, why: str) -> None:
    if not ok:
        raise ValueError(why)


def check_state(state: dict) -> None:
    require(set(state) == {"left", "right"}, "Missing arm")
    for p in state.values():
        require(set(p) == {"position_mm", "carriage_mm", "quaternion_xyzw"}, "Invalid state fields")
        xyz, quat = p["position_mm"], p["quaternion_xyzw"]
        require(np.shape(xyz) == (3,) and np.shape(quat) == (4,)
                and np.isfinite(xyz).all() and abs(np.linalg.norm(quat) - 1) < 1e-5
                and 0 <= p["carriage_mm"] <= 44, "Invalid arm state")


def window(base: dict, before: dict, after: dict, ticks: list[int], action: dict) -> dict:
    duration = after["step"] - before["step"]
    check_state(before["state"])
    if after["state"] is not None:
        check_state(after["state"])
    require(duration == sum(ticks) and 1 <= len(ticks) <= 4, "Window duration mismatch")
    validate_context(action, {"state": before["state"], "action_profile": base["action_profile"],
                              "control": {"step_ticks": ticks, "source_fps": 30}})
    require(action["progress"] is None, "Progress must be separate from commands")
    return {**base, "before": before, "after": after, "action": action, "step_ticks": ticks,
            "source_fps": 30, "command_frame": FRAME, "feedback": {"ticks": duration}}


def real_segments(base: dict, ep: dict, sample: dict, old: list[dict], arrays: Path) -> list[list[dict]]:
    n, first = ep["source_state_count"], ep["first_observable_frame"]
    require(ep["schema"] == "fineart_full_real_episode_sample_v1" and ep["source_fps"] == 30
            and ep["image_camera"] == CAMS[0] and n == sample["source"]["source_state_count"]
            and ep["source_action_count_with_next_observation"] == n-1, "Unsupported source clock")
    with np.load(arrays, allow_pickle=False) as raw:
        q, u, t = raw["states"], raw["actions_with_next_observation"], raw["timestamps_s"]
        require(np.array_equal(raw["frame_indices"], np.arange(n)) and t.shape == (n,)
                and np.allclose(t, np.arange(n)/30, atol=2e-5, rtol=0)
                and q.shape == (n, 14) and np.isfinite(q).all() and np.array_equal(q[1:], u),
                "Invalid FineART clock, states or target alignment")
    windows = ep["control_windows"]
    frames = {}
    cursor = first
    for w, row in zip(windows, old, strict=True):
        a, b = w["source_action_interval"]
        require(a == cursor and a < b < n and w["observation_usable"]
                and abs(w["video_pts_s"] - t[a]) <= .001, "Missing window or misaligned PTS")
        cursor = b
        user = strict_json(row["messages"][1]["content"].splitlines()[-1])
        label = parse_response(row["messages"][2]["content"].splitlines()[-1])
        require(row["sample_id"] == w["id"] and row["images"] == [w["current_rgb"]]
                and user["state"] == w["state"] and label["steps"] == w["control_steps"],
                f"Legacy action mismatch {w['id']}")
        frames[a] = {"step": a, "time": float(t[a]), "state": w["state"], "images": {CAMS[0]: w["current_rgb"]}}
    last = ep["segments"][-1]["fact"]["keyframes"][-1]
    require(cursor == last["frame"] == n-1 and last["observed"] and abs(last["video_pts_s"]-t[-1]) <= .001,
            "Missing final observation")
    frames[cursor] = {"step": cursor, "time": float(t[-1]), "state": None, "images": {CAMS[0]: last["rgb"]}}
    segments = []
    index = boundary = 0
    for seg, review in zip(ep["segments"], sample["timeline"], strict=True):
        lo, hi = seg["source_action_interval"]
        ann = seg["source_annotation"]
        require(lo == boundary < hi and review["source_action_interval"] == [lo, hi]
                and review["segment_id"] == seg["id"] and review["source_annotation"] == ann
                and (ann is None or (ann["frame"] == lo and abs(ann["timestamp_s"]-t[lo]) <= .001)),
                "Invalid subtask boundary")
        boundary = hi
        group = []
        for wid in seg["fact"]["act_window_ids"]:
            w = windows[index]
            index += 1
            a, b = w["source_action_interval"]
            require(wid == w["id"] and w["segment_id"] == seg["id"] and lo <= a < b <= hi,
                    "Window crosses interaction")
            meta = dict(base, window_id=wid, environment="real", episode_id=ep["split_group"],
                        task=ep["task"], subtask=ann["text"] if ann else None, segment_id=seg["id"],
                        object_interaction=seg["role"] == "object_interaction", source_interval=[a, b],
                        initial_state_id=f"{ep['split_group']}/{a}", seed=None, simulator_version=None)
            group.append(window(meta, frames[a], frames[b], w["source_step_ticks"],
                                {"progress": None, "steps": w["control_steps"]}))
        if review["fast"]:
            fast = review["fast"]
            require(group[0]["source_interval"] == fast["source_action_window"]
                    and group[0]["action"] == parse_response(fast["turn"]["messages"][-1]["content"]),
                    "Four-view ACT differs from archive")
        segments.append(group)
    require(index == len(windows) and boundary == n-1, "Partial real episode")
    return segments


def audit_clip(clip: dict, archive: np.lib.npyio.NpzFile, start: str) -> str:
    require(clip["valid"] and clip["start_sha256"] == start and clip["steps"] > 0, "Disconnected rollout")
    for key in ("controls", "qpos", "qvel", "end_state"):
        values = archive[clip[key + "_key"]]
        require(np.isfinite(values).all(), "Nonfinite trace")
        if key == "end_state":
            require(hashlib.sha256(values.tobytes()).hexdigest() == clip["end_sha256"], "Invalid endpoint")
        elif key == "controls":
            require(values.shape == (clip["steps"], 14), "Invalid control shape")
        else:
            require(values.ndim == 2 and len(values) == clip["steps"] + 1, "Invalid state trace")
    return clip["end_sha256"]


def single_change(left: dict, right: dict, arm: str) -> dict:
    changed = []
    for i, (a, b) in enumerate(zip(left["steps"], right["steps"], strict=True)):
        for side in ("left", "right"):
            if a[side] != b[side]:
                changed.append((i, side, a[side], b[side]))
    require(len(changed) == 1, "Expected one changed arm-step")
    i, side, a, b = changed[0]
    axes = {cmd.rsplit(" ", 1)[0] for cmd in a+b if cmd != "wait"}
    require(side == arm and len(axes) == 1, "Not a single-axis intervention")
    return {"step_index": i, "arm": side, "from": a, "to": b}


def sim_fork(base: dict, run: dict, g: dict, stage: dict, archive: np.lib.npyio.NpzFile) -> dict[str, dict]:
    fork, points = g["fork_group_id"], g["viewpoints"]
    start = points["start"]["sha256"]
    shared = archive[fork + "_shared_start"]
    require(np.isfinite(shared).all() and hashlib.sha256(shared.tobytes()).hexdigest() == start
            and g["episode"] == base["source_episode"] and g["split_group"] == base["split_group"]
            and g["scope"] == "adapted_simulation_only" and g["stage"] in ("grasp", "release")
            and stage["stage"] == g["stage"] and g["command_frame"] == FRAME, "Invalid shared checkpoint")
    old_act, old_a, old_b, old_r = stage["training_turns"]
    user = strict_json(old_act["messages"][1]["content"].splitlines()[-1])
    meta = dict(base, environment="sim", task=user["task"], subtask=user["subtask"], fork_group_id=fork,
                stage=g["stage"], source_interval=g["source_interaction_interval"], seed=g["seed"],
                simulator_version=run["mujoco_version"], model_sha256=run["model_sha256"],
                parent_control_interval=g["parent_control_interval"], shared_start_sha256=start,
                goal_predicate=g["goal_predicate"], consecutive_ticks=g["goal_consecutive"])

    def frame(name: str, step: int) -> dict:
        point = points[name]
        require(set(point["images"]) == set(CAMS) and np.shape(point["pos_cm"]) == (3,)
                and np.isfinite(point["pos_cm"]).all(), "Invalid snapshot")
        return {"step": step, "time": step/30, "state": point["state"], "pos_cm": point["pos_cm"],
                "images": {c: point["images"][c] for c in CAMS}, "checkpoint": point["sha256"]}

    branches = {}
    for role in ("nominal", "negative", "recovery"):
        clip = g["branches"][role]
        ctx = clip["context"]
        before = branches["negative"]["after"] if role == "recovery" else frame("start", 0)
        end = role + "_end"
        after = frame(end, before["step"] + clip["steps"])
        cursor = audit_clip(clip, archive, before["checkpoint"])
        require(cursor == after["checkpoint"] and ctx["state"] == before["state"]
                and ctx["command_frame"] == FRAME and ctx["action_profile"] == base["action_profile"]
                and ctx["control"]["source_fps"] == 30 and clip["terminal_observation"] == points[end]["measurement"],
                "Execution context differs from snapshot")
        goal = clip["goal"]
        require(goal["passed"] is (role != "negative") and goal["passed"] == all(
            check["passed"] for check in goal["checks"].values())
            and {k: v["limits"] for k, v in goal["checks"].items()} == g["goal_predicate"], "Unexpected oracle")
        if role != "negative":
            follow = g["follow_on"][role]
            require(list(follow) == (["insert", "release", "return"] if g["stage"] == "grasp" else ["return"]),
                    "Missing continuation")
            for next_clip in follow.values():
                cursor = audit_clip(next_clip, archive, cursor)
                require(next_clip["goal"]["passed"], "Failed continuation")
            placed = points[role + "_placed"]
            m = placed["measurement"]
            require(cursor == placed["sha256"] and m["inside_bin"] and m["floor_contact"]
                    and not m["robot_object_contact"], "Unverified placement")
        data = dict(meta, window_id=f"{fork}/{role}", branch=role, initial_state_id=before["checkpoint"],
                    episode_id=fork + ("/a" if role == "nominal" else "/b"), goal_met=goal["passed"],
                    measurement=clip["terminal_observation"], controls_key=clip["controls_key"])
        branches[role] = window(data, before, after, ctx["control"]["step_ticks"], parse_response(clip["action"]))
    a, b, r = (branches[k] for k in ("nominal", "negative", "recovery"))
    change = single_change(a["action"], b["action"], g["arm"])
    for w in branches.values():
        w["intervention"] = {**change, "tick": sum(a["step_ticks"][:change["step_index"]]),
                             "rule": g["intervention"]}
    for w, old in ((a, old_act), (r, old_r)):
        require(w["action"] == parse_response(old["messages"][-1]["content"].splitlines()[-1]), "ACT drift")
    for w, old in ((a, old_a), (b, old_b)):
        query = strict_json(old["messages"][1]["content"].splitlines()[-1])
        target = strict_json(old["messages"][-1]["content"])
        obj = target["after_state"]["objects"][0]
        pred = result(w)
        require(query["candidate"] == w["action"] and query["control"]["step_ticks"] == w["step_ticks"]
                and query["subtask"] == w["subtask"] and pred["failure_code"] == target["failure_code"]
                and pred["stage_goal_met"] == target["stage_goal_met"]
                and [round(v, 1) for v in w["after"]["pos_cm"]] == obj["pos_cm"]
                and pred["bilateral_contact"] == (obj["held_by"] != "none")
                and pred["inside_bin_xy"] == obj["inside_bin_xy_extent"]
                and pred["floor_contact"] == obj["supported_by_bin_floor"], "Prediction evidence drift")
    return branches
