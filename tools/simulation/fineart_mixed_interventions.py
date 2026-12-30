"""Spatial and temporal interventions for the reviewed FineART pick-place recipe."""
from __future__ import annotations

import mujoco
import numpy as np

from retarget_fineart_complete_tasks import ik


def blend(start: np.ndarray, end: np.ndarray, count: int) -> np.ndarray:
    t = np.linspace(0., 1., count)[:, None]
    smooth = t * t * (3 - 2 * t)
    return start + smooth * (end - start)


def spatial_projection(reference: dict, current: dict, start_xyz: np.ndarray) -> dict:
    target = np.array(reference["ee_xyz_m"][:2])
    axis = target - start_xyz[:2]
    axis /= np.linalg.norm(axis)
    error = np.array(current["ee_xyz_m"][:2]) - target
    return {
        "axis_xy": axis.tolist(),
        "along_axis_error_m": float(error @ axis),
        "cross_axis_error_m": float(error @ np.array([-axis[1], axis[0]])),
    }


def spatial_paths(model, nominal, poses, reference, evidence, family):
    """Generate waypoint alternatives from the nominal late-approach motion axis."""
    count = min(54, len(nominal) // 2)
    split = len(nominal) - count
    data = mujoco.MjData(model)
    data.qpos[:] = poses[split]
    mujoco.mj_forward(model, data)
    start_xyz = data.site_xpos[evidence.site].copy()
    axis = np.array(spatial_projection(reference, reference, start_xyz)["axis_xy"])
    endpoint = np.array(reference["ee_xyz_m"])
    data.qpos[:] = poses[-1]
    mujoco.mj_forward(model, data)
    rotation = data.site_xmat[evidence.site].reshape(3, 3).copy()
    lateral = np.array([-axis[1], axis[0]])
    offsets = ([(-.055 * axis + .095 * sign * lateral, .035) for sign in (1, -1)]
               if family == "wrong_direction" else [(.075 * axis, .045), (.055 * axis, .060)])
    for offset, clearance in offsets:
        target = endpoint + [*offset, clearance]
        joints, status = ik(model, data, evidence.arm, target, rotation, retry=False)
        if not status["converged"]:
            continue
        begin = nominal[split - 1]
        end = begin.copy()
        end[evidence.arm_slice] = joints
        outward = blend(begin, end, count - 12)
        wrong = np.vstack((nominal[:split], outward, np.repeat(end[None], 12, axis=0)))
        recovery = np.vstack((outward[::-1], nominal[split:]))
        yield wrong, recovery, start_xyz, {"target_ee_xyz_m": target.tolist(), "ik": status}


def late_close(nominal, initial, jaw):
    """Wait until the arm has risen, then command closure at the raised pose."""
    # Finish the arm motion early enough to leave a visible open-gripper pause.
    moving = len(nominal) - 18
    source_ticks = np.arange(len(nominal))
    earlier_ticks = np.linspace(0, len(nominal) - 1, moving)
    earlier = np.column_stack([np.interp(earlier_ticks, source_ticks, col) for col in nominal.T])
    altered = np.vstack((earlier, np.repeat(nominal[-1:], 18, axis=0)))
    altered[:, jaw] = initial[jaw]
    altered[-12:, jaw] = blend(initial[jaw], nominal[-1, jaw], 12).ravel()
    reverse = np.vstack((nominal[::-1], initial))
    reverse[:, jaw] = initial[jaw]
    reopen = blend(altered[-1], reverse[0], 15)
    return altered, np.vstack((reopen, reverse, nominal)), len(nominal) - 12


def late_close_paths(model, nominal, poses, initial, evidence):
    jaw = evidence.jaw
    altered, recovery, delayed = late_close(nominal, initial, jaw)
    yield altered, recovery, delayed, {"closure_starts_at_control": delayed, "requested_extra_lift_m": 0.}
    data = mujoco.MjData(model)
    data.qpos[:] = poses[-1]
    mujoco.mj_forward(model, data)
    endpoint = data.site_xpos[evidence.site].copy()
    rotation = data.site_xmat[evidence.site].reshape(3, 3).copy()
    moving = len(nominal) - 18
    arm = evidence.arm_slice
    for lift in (.040, .055):
        joints, status = ik(model, data, evidence.arm, endpoint + [0, 0, lift], rotation, retry=False)
        if not status["converged"]:
            continue
        wrong = altered.copy()
        wrong[12:moving, arm] += blend(np.zeros(6), joints - nominal[-1, arm], moving - 12)
        wrong[moving:, arm] = joints
        opened = wrong[delayed - 1].copy()
        reopen = blend(wrong[-1], opened, 15)
        reverse = np.vstack((wrong[:moving][::-1], initial))
        recovery = np.vstack((reopen, reverse, nominal))
        yield wrong, recovery, delayed, {"closure_starts_at_control": delayed, "requested_extra_lift_m": lift,
                                         "ik": status}
