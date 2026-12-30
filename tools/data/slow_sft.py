"""SLOW v0.6. Project confirmed windows into bounded, causal SFT views."""
from __future__ import annotations

import json
from dataclasses import dataclass

VERSION = "slow_sft_v0.6"
BASE = (
    "Return compact JSON. World XYZ in mm, rotations roll/pitch/yaw in degrees, "
    "positive grip opens the carriage (mm). Each synchronized step is relative to "
    "the current pose then previous target. step_ticks gives durations at source_fps. "
)
PROMPTS = {
    "ACT": "Give the next {step_ticks,action:{progress:null,steps}} (1-4 steps, left/right command arrays).",
    "ROLLOUT2": "Give rollout of two successive windows. Each has step_ticks, action and predicted_change_mm "
                "for left/right [dx,dy,dz,dcarriage] over that window. Do not infer object success.",
    "PREDICT": "Predict the candidate's stage_goal_met, failure_code, object_delta_mm, bilateral_contact, "
               "inside_bin_xy and floor_contact at the end.",
    "COMPARE": "Predict A and B from the same start. Give predictions keyed A,B (stage_goal_met, "
               "failure_code, object_delta_mm, bilateral_contact, inside_bin_xy, floor_contact), "
               "then choice of the one meeting the local goal.",
    "RECOVER": "Diagnose the previous attempt from the current views. Give diagnosis, then "
               "step_ticks, action and check_next for correcting the local failure.",
}


def compact(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


@dataclass(frozen=True)
class View:
    key: str
    kind: str
    row: dict
    evidence: list[str]


def command(w: dict) -> dict:
    return {"step_ticks": w["step_ticks"], "action": w["action"]}


def project(kind: str, w: dict, extra: dict, target: dict, refs: list[str]) -> View:
    """Allowlist the visible fields. No paths, roles, or observation after the cut."""
    before = w["before"]
    context = {"mode": kind, "task": w["task"], "subtask": w["subtask"],
               "state": before["state"], "action_profile": w["action_profile"],
               "source_fps": w["source_fps"], "command_frame": w["command_frame"], **extra}
    prefix = "".join(f"{cam} <image>\n" for cam in before["images"])
    messages = [
        {"role": "system", "content": BASE + PROMPTS[kind]},
        {"role": "user", "content": prefix + compact(context)},
        {"role": "assistant", "content": compact(target)},
    ]
    return View(w["window_id"] + "/" + kind, kind,
                {"messages": messages, "images": list(before["images"].values())}, refs)


def previous(w: dict) -> dict:
    return {"previous": {"state": w["before"]["state"], **command(w)}}


def delta(a: list[float], b: list[float], scale: float = 1) -> list[float]:
    return [round((y - x) * scale, 2) for x, y in zip(a, b, strict=True)]


def forecast(w: dict) -> dict:
    def pose(frame: str, arm: str) -> list[float]:
        p = w[frame]["state"][arm]
        return [*p["position_mm"], p["carriage_mm"]]

    return {**command(w), "predicted_change_mm": {
        arm: delta(pose("before", arm), pose("after", arm)) for arm in ("left", "right")
    }}


def real_views(segment: list[dict]) -> list[list[View]]:
    """Use disjoint two-window targets within one annotated object interaction."""
    groups = []
    for i, w in enumerate(segment):
        prev = segment[i-1] if i else None
        if prev and (prev["episode_id"] != w["episode_id"] or prev["after"] != w["before"]
                     or prev["segment_id"] != w["segment_id"]):
            raise ValueError("Disconnected real history")
        refs = [w["window_id"]]
        if prev:
            refs.insert(0, prev["window_id"])
        groups.append([project("ACT", w, previous(prev) if prev else {}, command(w), refs)])
        if i % 2 and w["object_interaction"] and w["subtask"] and w["after"]["state"] is not None:
            groups.append([project("ROLLOUT2", prev, {}, {"rollout": [forecast(prev), forecast(w)]}, refs)])
    return groups


def result(w: dict) -> dict:
    """The goal receipt determines success. Classify only the two audited failure modes."""
    m = w["measurement"]
    failure = None
    if not w["goal_met"]:
        if w["stage"] == "grasp" and not m["bilateral_contact"] and m["rise_m"] < .03:
            failure = "MISSED_GRASP"
        elif w["stage"] == "release" and m["bilateral_contact"] and not m["floor_contact"]:
            failure = "RETAINED_GRASP"
        else:
            raise ValueError("Unclassified physical failure")
    return {"stage_goal_met": w["goal_met"], "failure_code": failure,
            "object_delta_mm": delta(w["before"]["pos_cm"], w["after"]["pos_cm"], 10),
            "bilateral_contact": m["bilateral_contact"], "inside_bin_xy": m["inside_bin"],
            "floor_contact": m["floor_contact"]}


def comparisons(pair: list[dict]) -> list[View]:
    a, b = pair
    if (a["before"] != b["before"] or a["step_ticks"] != b["step_ticks"]
            or a["action"] == b["action"] or a["goal_met"] == b["goal_met"]
            or any(a[k] != b[k] for k in ("task", "subtask", "fork_group_id", "action_profile"))):
        raise ValueError("Inconsistent pair")
    rows = [project("PREDICT", w, {"candidate": command(w)}, result(w), [w["window_id"]]) for w in pair]
    options = dict(zip("AB", pair, strict=True))
    rows.append(project("COMPARE", a, {"candidates": {k: command(w) for k, w in options.items()}},
                        {"predictions": {k: result(w) for k, w in options.items()},
                         "choice": next(k for k, w in options.items() if w["goal_met"])},
                        [w["window_id"] for w in pair]))
    return rows


def matched_layouts(windows: list[dict]) -> list[View]:
    """Two identical text questions with mutually exclusive measured answers."""
    first, second = comparisons(windows[:2]), comparisons(windows[2:])
    for x, y in zip(first, second, strict=True):
        if x.row["messages"][:2] != y.row["messages"][:2] or x.row["images"] == y.row["images"]:
            raise ValueError("Expected different images with identical questions")
    if windows[0]["goal_met"] == windows[2]["goal_met"]:
        raise ValueError("Choices did not flip")
    return first + second


def fork_views(branches: dict[str, dict], reverse: bool) -> list[View]:
    a, b, r = (branches[k] for k in ("nominal", "negative", "recovery"))
    if (b["after"] != r["before"] or b["fork_group_id"] != r["fork_group_id"]
            or [w["goal_met"] for w in (a, b, r)] != [True, False, True]):
        raise ValueError("Inconsistent fork or recovery")
    rows = [project("ACT", a, {}, command(a), [a["window_id"]])]
    rows.extend(comparisons([b, a] if reverse else [a, b]))
    check = "bilateral_contact_and_lift" if r["stage"] == "grasp" else "stable_in_bin_without_robot_contact"
    rows.append(project("RECOVER", r, previous(b),
                        {"diagnosis": result(b)["failure_code"], **command(r), "check_next": check},
                        [b["window_id"], r["window_id"]]))
    return rows
