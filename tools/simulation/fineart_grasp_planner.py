"""Kinematic clearance screening for parallel-jaw cube pickup and placement.

The scratch copy predicts a rigid grasp only while evaluating candidate paths.
This module never advances or modifies the caller's simulation or controls.
The physical controller still needs to verify pickup and release dynamically.
"""
from __future__ import annotations

from collections.abc import Callable

import mujoco
import numpy as np
from scipy.spatial.transform import Rotation, Slerp


def plan_grasp_candidates(
    model: mujoco.MjModel, data: mujoco.MjData, arm: str, object_body: int,
    cell_xy: np.ndarray, *, hover_z: float, floor_top: float,
    support_clearance: float, ik: Callable, down_rotation: Callable,
    preferred_tilt: float = 15., preferred_yaw: float = 0.,
    max_candidates: int = 3, withdrawal_m: float = .10,
    allow_joint_approach: bool = True, grasp_offset_xy=(0., 0.),
) -> list[dict]:
    """Return feasible paths ranked by worst predicted collision and joint motion.

    Angles are degrees. Yaw offset is relative to the object's local horizontal
    x axis. Arrays are in world coordinates. 'place_object_rotation' is the
    desired cube orientation and 'place_rotation' is the predicted EE rotation.
    Ranking favors paths without penetration exceeding 1 mm. Screened
    penetrations and endpoint errors are kinematic predictions.
    """
    prefix = f'follower_{arm}_'
    site = model.site(prefix + 'ee_site').id
    arm_joints = [model.joint(prefix + f'joint_{j}').id for j in range(6)]
    q_arm = model.jnt_qposadr[arm_joints]
    q_jaw = [model.jnt_qposadr[model.joint(prefix + s + '_carriage_joint').id]
             for s in ('left', 'right')]
    object_geom = model.body_geomadr[object_body]
    object_q = model.jnt_qposadr[model.body_jntadr[object_body]]
    half = model.geom_size[object_geom]
    center = data.qpos[object_q:object_q + 3].copy()
    object_r = Rotation.from_quat(np.roll(data.qpos[object_q + 3:object_q + 7], -1)).as_matrix()
    yaw = np.arctan2(object_r[1, 0], object_r[0, 0])
    pick_p = center + np.r_[grasp_offset_xy, -.005]
    pick_hover = np.r_[pick_p[:2], hover_z]
    bin_hover = np.r_[cell_xy, hover_z]
    geom_is_arm = np.array([model.body(b).name.startswith(prefix) for b in model.geom_bodyid])
    geom_is_finger = np.array(['_gripper_' in model.geom(g).name for g in range(model.ngeom)])
    scratch = mujoco.MjData(model)
    base = data.qpos.copy()
    initial_site = data.site_xpos[site].copy(), data.site_xmat[site].reshape(3, 3).copy()
    def collision(carrying):
        worst_pen, worst_pair = 0., None
        for c in scratch.contact:
            g1, g2 = c.geom1, c.geom2
            if not (geom_is_arm[g1] or geom_is_arm[g2] or
                    (carrying and object_geom in (g1, g2))):
                continue
            if object_geom in (g1, g2):
                other = g2 if g1 == object_geom else g1
                if geom_is_finger[other] and geom_is_arm[other]:
                    continue
            if -float(c.dist) > worst_pen:
                worst_pen = -float(c.dist)
                worst_pair = tuple((model.body(model.geom_bodyid[g]).name,
                                    model.geom(g).name or f'geom_{g}') for g in (g1, g2))
        return worst_pen, worst_pair

    def segment(from_pose, to_pose, pose_object=None):
        p0, r0 = from_pose
        p1, r1 = to_pose
        angle = Rotation.from_matrix(r0.T @ r1).magnitude()
        steps = max(1, int(np.ceil(np.linalg.norm(p1 - p0) / .055)), int(np.ceil(angle / .35)))
        rotations = Slerp([0., 1.], Rotation.from_matrix([r0, r1]))
        worst_pen, worst_pair = 0., None
        path_length = 0.
        for k in range(1, steps + 1):
            t = k / steps
            p = (1. - t) * p0 + t * p1
            r = rotations(t).as_matrix()
            joints, status = ik(model, scratch, arm, p, r, retry=False)
            delta = joints - scratch.qpos[q_arm]
            if not status['converged'] or np.max(np.abs(delta)) >= np.pi:
                return None
            path_length += float(np.linalg.norm(delta))
            scratch.qpos[q_arm] = joints
            if pose_object is not None:
                rel_p, rel_r = pose_object
                scratch.qpos[object_q:object_q + 3] = p + r @ rel_p
                scratch.qpos[object_q + 3:object_q + 7] = np.roll(Rotation.from_matrix(r @ rel_r).as_quat(), 1)
            mujoco.mj_forward(model, scratch)
            pen, pair = collision(pose_object is not None)
            if pen > worst_pen:
                worst_pen, worst_pair = pen, pair
        return worst_pen, path_length, worst_pair

    def approach(pick_r):
        options = []
        scratch.qpos[:] = base
        scratch.qpos[q_jaw] = .044
        result = segment(initial_site, (pick_hover, pick_r))
        if result is not None:
            options.append((*result, 'cartesian', scratch.qpos.copy()))
        if allow_joint_approach and (result is None or result[0] > .001):
            scratch.qpos[:] = base
            scratch.qpos[q_jaw] = .044
            endpoint, status = ik(model, scratch, arm, pick_hover, pick_r, retry=True)
            if status['converged']:
                delta = endpoint - base[q_arm]
                steps = max(2, int(np.ceil(np.max(np.abs(delta)) / .10)))
                worst, pair = 0., None
                for k in range(1, steps + 1):
                    scratch.qpos[q_arm] = base[q_arm] + k / steps * delta
                    mujoco.mj_forward(model, scratch)
                    pen, witness = collision(False)
                    if pen > worst:
                        worst, pair = pen, witness
                options.append((worst, np.linalg.norm(delta), pair, 'joint', scratch.qpos.copy()))
        if not options:
            return None
        selected = min(options, key=lambda v: (max(0., v[0] - .001), v[1]))
        scratch.qpos[:] = selected[4]
        return selected

    candidates = []
    tilts = list(dict.fromkeys([preferred_tilt, 0., 15., 30., 45., 60.]))
    yaws = list(dict.fromkeys([preferred_yaw % 360., 0., 180., 90., 270.]))
    for tilt in tilts:
        for yaw_offset in yaws:
            pick_r = down_rotation(yaw + np.deg2rad(yaw_offset), arm, tilt)
            rel = (pick_r.T @ (center - pick_p), pick_r.T @ object_r)
            first = approach(pick_r)
            if first is None:
                continue
            worst_pick, length_pick, pick_collision, approach_mode, q_hover = first
            previous = (pick_hover, pick_r)
            for next_pose, carrying in [((pick_p, pick_r), False), ((pick_hover, pick_r), True)]:
                if carrying:
                    scratch.qpos[q_jaw] = min(half[0], .044)
                result = segment(previous, next_pose, rel if carrying else None)
                if result is None:
                    break
                if result[0] > worst_pick:
                    worst_pick, pick_collision = result[0], result[2]
                length_pick += result[1]
                previous = next_pose
            else:
                q_lift = scratch.qpos.copy()
                best = None
                for place_yaw in (0., 90., 180., 270.):
                    scratch.qpos[:] = q_lift
                    place_object_r = Rotation.from_euler('z', place_yaw, degrees=True).as_matrix()
                    place_r = place_object_r @ rel[1].T
                    centered_drop = np.r_[cell_xy, floor_top + abs(place_object_r[2]) @ half + support_clearance]
                    target_high = bin_hover - place_r @ rel[0]
                    target_low = centered_drop - place_r @ rel[0]
                    previous = (pick_hover, pick_r)
                    worst, length, worst_pair = worst_pick, length_pick, pick_collision
                    for position, carrying in [(target_high, True), (target_low, True),
                                               (target_low + [0., 0., withdrawal_m], False)]:
                        next_pose = (position, place_r)
                        if not carrying:
                            scratch.qpos[q_jaw] = .044
                        result = segment(previous, next_pose, rel if carrying else None)
                        if result is None:
                            break
                        if result[0] > worst:
                            worst, worst_pair = result[0], result[2]
                        length += result[1]
                        previous = next_pose
                    else:
                        rank = (max(0., worst - .001), length, worst)
                        candidate = dict(arm=arm, rotation=pick_r, tilt_degrees=tilt,
                                         yaw_offset_degrees=yaw_offset, jaw_world_axis=pick_r[:, 1],
                                         approach_mode=approach_mode, approach_joints=q_hover[q_arm].copy(),
                                         grasp_position=pick_p.copy(), hover_position=pick_hover.copy(),
                                         place_rotation=place_r, place_object_rotation=place_object_r,
                                         place_position=target_low, place_hover_position=target_high,
                                         predicted_worst_penetration_m=worst, worst_pair=worst_pair,
                                         joint_path_length_rad=length)
                        if best is None or rank < best[0]:
                            best = rank, candidate
                if best is not None:
                    candidates.append(best)
                    if sum(item[0][0] == 0. for item in candidates) >= max_candidates:
                        return [c for _, c in sorted(candidates, key=lambda pair: pair[0])[:max_candidates]]
    return [c for _, c in sorted(candidates, key=lambda pair: pair[0])[:max_candidates]]
