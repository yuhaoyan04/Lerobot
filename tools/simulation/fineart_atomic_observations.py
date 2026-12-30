"""Read simulator evidence for one object's pick-and-place operation."""
from __future__ import annotations

import mujoco
import numpy as np


class PickPlaceEvidence:
    def __init__(self, model: mujoco.MjModel, name: str, arm: str, initial_q: np.ndarray,
                 home: np.ndarray, target: list[float], bin_bounds: list[list[float]]) -> None:
        self.model = model
        self.data = mujoco.MjData(model)
        self.body = model.body(name).id
        self.geom = model.geom("cube_geom" if name == "cube" else name + "_geom").id
        joint = model.body_jntadr[self.body]
        self.qadr = model.jnt_qposadr[joint]
        self.vadr = model.jnt_dofadr[joint]
        self.origin = initial_q[self.qadr:self.qadr + 3].copy()
        self.site = model.site(f"follower_{arm}_ee_site").id
        self.arm = arm
        self.arm_slice = slice(0, 6) if arm == "left" else slice(7, 13)
        self.jaw = self.arm_slice.stop
        self.home = home[self.arm_slice]
        self.arm_q = [model.jnt_qposadr[model.joint(f"follower_{arm}_joint_{i}").id] for i in range(6)]
        self.jaw_q = model.jnt_qposadr[model.joint(f"follower_{arm}_left_carriage_joint").id]
        self.floor = model.geom("bin_floor").id
        self.bin_bounds = np.asarray(bin_bounds)
        self.target = np.asarray(target)
        self.robot = set()
        self.fingers = {}
        for geom in range(model.ngeom):
            if model.body(model.geom_bodyid[geom]).name.startswith("follower_"):
                self.robot.add(geom)
            for side in ("left", "right"):
                if model.geom(geom).name.startswith(f"follower_{arm}_gripper_{side}_"):
                    self.fingers[geom] = side

    def observe(self, qpos: np.ndarray, qvel: np.ndarray) -> dict:
        data = self.data
        data.qpos[:] = qpos
        data.qvel[:] = qvel
        mujoco.mj_forward(self.model, data)
        center = data.xpos[self.body]
        ee = data.site_xpos[self.site]
        object_rot = data.xmat[self.body].reshape(3, 3)
        jaw_axis = data.site_xmat[self.site].reshape(3, 3)[:, 1]
        extent = abs(object_rot) @ self.model.geom_size[self.geom]
        floor_height = data.geom_xpos[self.floor, 2] + self.model.geom_size[self.floor, 2]
        opposing_geoms = set()
        for contact in data.contact:
            if self.geom in (contact.geom1, contact.geom2) and contact.efc_address >= 0 and contact.dist <= 1e-5:
                opposing_geoms.add(contact.geom2 if contact.geom1 == self.geom else contact.geom1)
        return {
            "ee_xyz_m": ee.tolist(),
            "object_xyz_m": center.tolist(),
            "grasp_distance_m": float(np.linalg.norm(ee - (center - [0., 0., .005]))),
            "jaw_alignment_cos": float(max(abs(object_rot.T @ jaw_axis))),
            "jaw_half_opening_m": float(qpos[self.jaw_q]),
            "rise_m": float(center[2] - self.origin[2]),
            "bilateral_contact": len({self.fingers[g] for g in opposing_geoms if g in self.fingers}) == 2,
            "robot_object_contact": bool(opposing_geoms & self.robot),
            "inside_bin": bool(np.all(center[:2] - extent[:2] >= self.bin_bounds[0])
                               and np.all(center[:2] + extent[:2] <= self.bin_bounds[1])),
            "floor_gap_m": float(center[2] - extent[2] - floor_height),
            "floor_contact": self.floor in opposing_geoms,
            "target_xy_error_m": float(np.linalg.norm(center[:2] - self.target)),
            "linear_speed_m_s": float(np.linalg.norm(qvel[self.vadr:self.vadr + 3])),
            "angular_speed_rad_s": float(np.linalg.norm(qvel[self.vadr + 3:self.vadr + 6])),
            "home_error_rad": float(max(abs(qpos[self.arm_q] - self.home))),
        }


def operation_anchors(labels: np.ndarray, controls: np.ndarray, start: int, stop: int, jaw: int) -> dict:
    phase = labels[start:stop, 1]
    close = start + int(np.flatnonzero(phase == 2)[0])
    lift = start + int(np.flatnonzero(phase == 3)[0])
    withdrawal = start + int(np.flatnonzero(phase == 6)[0])
    delta = controls[start:stop, jaw] - controls[start - 1:stop - 1, jaw]
    opening = start + int(np.flatnonzero((phase == 4) & (delta > 1e-8))[0])
    return {
        "before_close": (close, close),
        "lift_window": (lift, opening - 1),
        "before_open": (opening, opening),
        "before_withdraw": (withdrawal, withdrawal),
        "operation_end": (stop, stop),
    }
