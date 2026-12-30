#!/usr/bin/env python3
"""Replay recorded position targets on the accepted simulation without retargeting."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mujoco
import numpy as np

from replay_fineart_episode import install_robot_state, sha256
from replay_fineart_modeled_prefix import robot_indices


RATE = 30
LIFT_M = .03
PENETRATION_M = .003
SETTLE_FRAMES = 15
ARMS = [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12]
JAWS = [6, 13]


def model_objects(model, preparation):
    rows = []
    for obj in preparation["objects"]:
        name = obj["name"]
        body = model.body(name).id
        joint = model.body_jntadr[body]
        geom = model.geom("cube_geom" if name == "cube" else name + "_geom").id
        index = preparation["scope"]["target_order"].index(name)
        source_window = preparation["scope"]["goal_frames"][index]
        rows.append((name, model.jnt_qposadr[joint], model.jnt_dofadr[joint], body, geom,
                     np.array(obj["half_size_m"]), source_window))
    return rows


def replay(model, prep, gate, states, actions, times, mode, offset):
    data = mujoco.MjData(model)
    qidx, vidx, mirrors, actuators = robot_indices(model)
    mirror_v = [model.joint(f"follower_{arm}_left_carriage_joint").dofadr[0] for arm in ("left", "right")]
    install_robot_state(model, data, states[0])
    objects = model_objects(model, prep)
    object_indices = [obj[1] for obj in objects]
    data.qpos[object_indices] += offset
    initial_z = data.qpos[np.array(object_indices) + 2].copy()
    mujoco.mj_forward(model, data)
    nsub = round(1 / (RATE * model.opt.timestep))
    if abs(nsub * model.opt.timestep - 1 / RATE) > 1e-10:
        raise ValueError("Unexpected simulation clock")

    geom_owners = [model.body(body).name for body in model.geom_bodyid]
    fingers = {}
    for g in range(model.ngeom):
        for arm in ("left", "right"):
            for finger in ("left", "right"):
                if model.geom(g).name.startswith(f"follower_{arm}_gripper_{finger}_"):
                    fingers[g] = arm, finger
    object_geoms = {obj[4]: i for i, obj in enumerate(objects)}
    inside_low, inside_high = np.asarray(gate["bin_interior_xy_bounds_m"])
    floor = model.geom("bin_floor").id
    clipped = np.clip(actions, *model.actuator_ctrlrange[actuators].T)
    clip_count = int(np.count_nonzero(np.abs(clipped - actions) > 1e-9))
    current_lift_run = [0] * len(objects)
    lift_run = [0] * len(objects)
    rise_in_window = [0.] * len(objects)
    settle_run = [0] * len(objects)
    peak_object, peak_robot = 0., 0.
    errors, sim_times = [], []
    first = prep["scope"]["source_start_frame"]

    for frame, target in enumerate(clipped):
        data.ctrl[actuators] = target
        if mode == "prescribed":
            a, b = states[frame], states[frame + 1]
            v = RATE * (b - a)
        for step in range(nsub):
            if mode == "prescribed":
                position = a + (b - a) * step / nsub
                data.qpos[qidx], data.qpos[mirrors] = position, position[JAWS]
                data.qvel[vidx], data.qvel[mirror_v] = v, v[JAWS]
            previous = float(data.time)
            mujoco.mj_step(model, data)
            if abs(float(data.time) - previous - model.opt.timestep) > 1e-9 or not np.isfinite(data.qpos).all():
                raise ValueError("Numerical reset or nonfinite state")
            for contact in data.contact:
                pair = (contact.geom1, contact.geom2)
                depth = max(0., -float(contact.dist))
                if any(g in object_geoms for g in pair):
                    peak_object = max(peak_object, depth)
                owners = tuple(geom_owners[g] for g in pair)
                if any(x.startswith("follower_") for x in owners) and any(
                        x in ("green_bin_reconstructed", "tabletop_link") for x in owners):
                    peak_robot = max(peak_robot, depth)
        if mode == "prescribed":
            data.qpos[qidx], data.qpos[mirrors] = b, b[JAWS]
        mujoco.mj_forward(model, data)
        touched = [set() for _ in objects]
        supported = [False] * len(objects)
        for contact in data.contact:
            if contact.efc_address < 0 or contact.dist > 1e-5:
                continue
            for target_geom, other in ((contact.geom1, contact.geom2), (contact.geom2, contact.geom1)):
                if target_geom not in object_geoms:
                    continue
                k = object_geoms[target_geom]
                if other in fingers:
                    touched[k].add(fingers[other])
                supported[k] |= other == floor
        for k, (_, q, v, body, _, half, window) in enumerate(objects):
            xyz = data.qpos[q:q + 3]
            extent = abs(data.xmat[body].reshape(3, 3)) @ half
            bilateral = any({(arm, "left"), (arm, "right")} <= touched[k] for arm in ("left", "right"))
            rise = float(xyz[2] - initial_z[k])
            if window[0] < first + frame + 1 <= window[1]:
                rise_in_window[k] = max(rise_in_window[k], rise)
                current_lift_run[k] = current_lift_run[k] + 1 if bilateral and rise >= LIFT_M else 0
                lift_run[k] = max(lift_run[k], current_lift_run[k])
            inside = np.all(xyz[:2] - extent[:2] >= inside_low) and np.all(xyz[:2] + extent[:2] <= inside_high)
            quiet = np.linalg.norm(data.qvel[v:v + 3]) < .03 and np.linalg.norm(data.qvel[v + 3:v + 6]) < .15
            settle_run[k] = settle_run[k] + 1 if inside and supported[k] and quiet else 0
        errors.append(abs(data.qpos[qidx] - states[frame + 1]))
        sim_times.append(float(data.time))

    metrics = [{"object": row[0], "source_frames": row[-1], "max_rise_mm": rise_in_window[i] * 1000,
                "bilateral_lift_run_frames": lift_run[i], "final_supported_in_bin_frames": settle_run[i],
                "passed": lift_run[i] >= 3 and settle_run[i] >= SETTLE_FRAMES}
               for i, row in enumerate(objects)]
    error = np.asarray(errors)
    return {
        "mode": mode, "initial_object_x_offset_m": offset, "clips_action_scalars": clip_count,
        "source_control_frames": len(actions),
        "tracking_joint_p95_rad": float(np.quantile(error[:, ARMS], .95)),
        "tracking_gripper_p95_m": float(np.quantile(error[:, JAWS], .95)),
        "max_clock_error_s": float(np.max(abs(np.array(sim_times) - (times[1:] - times[0])))),
        "peak_object_penetration_m": peak_object, "peak_robot_environment_penetration_m": peak_robot,
        "physical_contact_passed": max(peak_object, peak_robot) <= PENETRATION_M,
        "passed_objects": sum(row["passed"] for row in metrics), "objects": metrics,
    }


def audit(manifest_path):
    meta = json.loads(manifest_path.read_text())
    prepared = Path(meta["prepared"])
    refs = prepared / "source_references.npz"
    model_path = Path(meta["parent_run"]) / "model.mjb"
    if sha256(model_path) != meta["scene_model_sha256"]:
        raise ValueError("Model checksum changed")
    prep = json.loads((prepared / "preparation.json").read_text())
    gate = json.loads((model_path.parent / "independent_validation.json").read_text())
    with np.load(refs) as raw:
        states, actions, times = [raw[key] for key in ("states", "actions", "times")]
    if not np.array_equal(states[1:], actions) or not np.allclose(np.diff(times), 1 / RATE, atol=2e-5, rtol=0):
        raise ValueError("Unexpected source reference convention")
    if not all(np.isfinite(x).all() for x in (states, actions, times)):
        raise ValueError("Nonfinite source values")
    trials = []
    for mode, dx in (("recorded_actions", 0.), ("recorded_actions", -.002), ("recorded_actions", .002),
                     ("prescribed", 0.)):
        model = mujoco.MjModel.from_binary_path(str(model_path))
        trials.append(replay(model, prep, gate, states, actions, times, mode, dx))
    return {
        "episode": prep["scope"]["episode"], "modeled_source_interval": [
            prep["scope"]["source_start_frame"], prep["scope"]["source_end_observation"]],
        "object_count": len(prep["objects"]), "trials": trials, "real_object_pose_error_m": None,
        "source_manifest_sha256": sha256(manifest_path), "scene_sha256": sha256(model_path),
        "source_references_sha256": sha256(refs),
        "all_recorded_action_trials_passed": all(t["passed_objects"] == len(prep["objects"]) and t["physical_contact_passed"]
                                                 for t in trials if t["mode"] == "recorded_actions"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, nargs="+", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    entries = []
    args.out.parent.mkdir(parents=True, exist_ok=True)
    for path in args.manifest:
        entry = audit(path)
        entries.append(entry)
        print(entry["episode"], [(t["mode"], t["initial_object_x_offset_m"], t["passed_objects"]) for t in entry["trials"]],
              flush=True)
        args.out.write_text(json.dumps({
            "schema": "fineart_recorded_action_replay_audit_v1",
            "scope": "four modeled objects per recorded demonstration",
            "prescribed_mode": "overwrites robot joint trajectory for a kinematic diagnostic; object physics still integrated",
            "position_action_mode": "actuator position targets in recorded order, with model range clipping",
            "physical_thresholds": {"lift_m": LIFT_M, "bilateral_lift_frames": 3,
                                    "supported_and_still_frames": SETTLE_FRAMES, "penetration_m": PENETRATION_M},
            "sim_version": mujoco.__version__, "episodes": entries,
        }, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
