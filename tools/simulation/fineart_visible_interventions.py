"""Stage-specific large-motion interventions and replay-based recovery plans."""
from __future__ import annotations

import numpy as np


def hold_tail(controls: np.ndarray, horizon: int) -> np.ndarray:
    return np.vstack((controls, np.repeat(controls[-1:], horizon - len(controls), axis=0)))


def build_visible_intervention(
    stage: str, trajectory: dict[str, np.ndarray], initial_control: np.ndarray, jaw: int,
) -> tuple[str, np.ndarray, list[tuple[str, np.ndarray]]]:
    """Keep the nominal horizon and change only control commands."""
    normal = trajectory[stage]
    horizon = len(normal)
    if stage in {"approach", "insert"}:
        if stage == "approach":
            length = min(100, (horizon - 12) // 2)
            route = normal[-length:] if length == horizon else normal[:length]
            label = "approach_then_retreat"
        else:
            length = min(75, (horizon - 12) // 2)
            route = normal[:length]
            label = "carry_then_turn_back"
        wrong = hold_tail(np.vstack((route, route[-2::-1], initial_control)), horizon)
        restart = np.vstack((np.repeat(initial_control[None, :], 12, axis=0), normal))
        return label, wrong, [("settle_then_retry_stage", restart)]
    if stage == "grasp":
        retreat = trajectory["approach"][-36:][::-1].copy()
        retreat[:, jaw] = initial_control[jaw]
        close = np.repeat(retreat[-1:], 12, axis=0)
        close[:, jaw] = np.linspace(initial_control[jaw], normal[-1, jaw], len(close))
        wrong = hold_tail(np.vstack((retreat, close)), horizon)
        reopen = np.repeat(retreat[-1:], 15, axis=0)
        repair = np.vstack((reopen, retreat[::-1], normal))
        return "retreat_then_close_in_empty_space", wrong, [("reopen_realign_then_grasp", repair)]
    if stage == "release":
        lift = trajectory["insert"][-(horizon - 7):][::-1].copy()
        lift[:, jaw] = initial_control[jaw]
        wrong = hold_tail(lift, horizon)
        repair = np.vstack((lift[::-1], normal))
        return "lift_again_before_releasing", wrong, [("lower_held_cube_then_release", repair)]
    if stage == "return":
        stop = 16
        out = normal[:min(62, (horizon + stop - 12) // 2)]
        back = out[-2:stop - 1:-1]
        wrong = hold_tail(np.vstack((out, back)), horizon)
        return "withdraw_then_return_toward_bin", wrong, [("redirect_to_home", normal[stop:])]
    raise ValueError(f"No visible intervention for stage {stage}")


def contrast_check(stage: str, before: dict, after: dict) -> dict:
    """Measure an observable contrast in the executed terminal state."""
    if stage in {"approach", "grasp"}:
        metric = "grasp_distance_m"
        threshold = .10 if stage == "approach" else .055
        passed = after[metric] >= threshold and not after["robot_object_contact"]
    elif stage == "insert":
        metric = "inside_bin"
        threshold = False
        passed = before[metric] and not after[metric] and after["bilateral_contact"]
    elif stage == "release":
        metric = "floor_gap_m"
        threshold = .025
        passed = after[metric] >= threshold and after["bilateral_contact"]
    elif stage == "return":
        metric = "grasp_distance_m"
        threshold = .080
        passed = after[metric] <= threshold and not after["robot_object_contact"]
    else:
        raise ValueError(f"No contrast check for stage {stage}")
    return {"metric": metric, "nominal": before[metric], "failure": after[metric],
            "threshold": threshold, "passed": bool(passed)}
