#!/usr/bin/env python3
"""Compile verified FineART forks into outcome prediction and recovery views."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

import mujoco
import numpy as np
from PIL import Image, ImageDraw

from compile_fineart_slow_fork_views import spatial_state, write_jsonl
from export_fineart_complete_review import write_gif
from export_fineart_numbered_review import fonts
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "simulation"))
from build_fineart_atomic_counterfactuals import RATE, digest, robot_indices, sha256


WIDTH, HEIGHT = 320, 200
ROLES = ("nominal", "failure", "recovery")
HEADINGS = ("Shared start", "Nominal result", "Failure result", "Recovery result")
DETAIL = {
    "approach": ("Gripper to grasp point", "grasp_distance_m", 1000, "mm"),
    "grasp": ("Cube rise", "rise_m", 1000, "mm"),
    "insert": ("Gap above bin floor", "floor_gap_m", 1000, "mm"),
    "release": ("Robot touching cube", "robot_object_contact", 1, ""),
    "return": ("Largest home joint error", "home_error_rad", 1, "rad"),
}


def frame(renderer, model, scratch, pose, camera):
    scratch.qpos[:] = pose
    mujoco.mj_kinematics(model, scratch)
    mujoco.mj_camlight(model, scratch)
    renderer.update_scene(scratch, camera=camera)
    renderer.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = 0
    return Image.fromarray(renderer.render().copy())


def stage_camera(model, operation, group, arrays):
    if group["stage"] not in ("grasp", "release"):
        return "cam_high"
    body = model.body(operation["object"]).id
    qadr = model.jnt_qposadr[model.body_jntadr[body]]
    origin = arrays[group["nominal"]["qpos_key"]][0, qadr:qadr + 3]
    camera = mujoco.MjvCamera()
    camera.type = mujoco.mjtCamera.mjCAMERA_FREE
    camera.lookat[:] = origin + [0, 0, .028]
    camera.distance = .37
    camera.azimuth = 35 if operation["arm"] == "right" else 145
    camera.elevation = -19
    if group.get("lift_boundary"):
        camera.lookat[:] = origin + [0, 0, .075]
        camera.distance = .46
        camera.elevation = -12
    return camera


def result_text(group: dict, role: str) -> str:
    row = group[role]
    measurement, field, scale, unit = DETAIL[group["stage"]]
    value = row["terminal_observation"][field]
    if group.get("contrast"):
        field = group["contrast"]["metric"]
        value = row["terminal_observation"][field]
        measurement, scale, unit = {
            "grasp_distance_m": ("Gripper to cube", 1000, "mm"),
            "inside_bin": ("Cube over bin footprint", 1, ""),
            "floor_gap_m": ("Gap above bin floor", 1000, "mm"),
        }[field]
    text = ("yes" if value else "no") if isinstance(value, bool) else f"{round(value * scale, 1) + 0.0:.1f} {unit}"
    return f"{measurement} = {text}"


def observations(row: dict, operation: dict) -> dict:
    observed = row["terminal_observation"]
    return {
        **spatial_state(observed, operation["arm"], operation["object"]),
        "object_xyz_m": observed["object_xyz_m"],
        "gripper_xyz_m": observed["ee_xyz_m"],
        "object_rise_m": observed["rise_m"],
        "local_goal_passed": row["goal"]["passed"],
        "checks": {name: evidence["passed"] for name, evidence in row["goal"]["checks"].items()},
    }


def validate_group(group: dict, archive) -> None:
    start = archive[group["checkpoint_key"]]
    if digest(start) != group["checkpoint_sha256"]:
        raise ValueError("Invalid stage start hash")
    previous = start
    for role in ROLES:
        if role not in group:
            break
        clip = group[role]
        if role == "failure":
            previous = start
        if digest(previous) != clip["start_sha256"]:
            raise ValueError("Branch starts from the wrong checkpoint")
        previous = archive[clip["end_state_key"]]
        if digest(previous) != clip["end_sha256"]:
            raise ValueError("Invalid clip end hash")
        n = len(archive[clip["controls_key"]])
        if n != clip["steps"] or any(len(archive[clip[k]]) != n + 1 for k in ("qpos_key", "qvel_key")):
            raise ValueError("Misaligned controls and observations")
    if "failure" in group:
        nominal = archive[group["nominal"]["qpos_key"]]
        failed = archive[group["failure"]["qpos_key"]]
        if nominal.shape != failed.shape:
            raise ValueError("Counterfactual window must match the nominal horizon")
        cut = group["intervention_first_control"]
        np.testing.assert_array_equal(nominal[:cut + 1], failed[:cut + 1])
        if "recovery" in group:
            repair = archive[group["recovery"]["qpos_key"]]
            np.testing.assert_array_equal(failed[-1], repair[0])


def render_operation(renderer, model, scratch, arrays, operation, folder) -> dict:
    _, normal, small = fonts()
    count = len(operation["stages"])
    row_height = HEIGHT + 51
    sheet = Image.new("RGB", (WIDTH * 4, row_height * count), "#111827")
    draw = ImageDraw.Draw(sheet)
    keyframes = {}
    for index, group in enumerate(operation["stages"]):
        start = arrays[group["nominal"]["qpos_key"]][0]
        poses = {"input": start}
        poses.update({role: arrays[group[role]["qpos_key"]][-1] for role in ROLES if role in group})
        camera = stage_camera(model, operation, group, arrays)
        images = {}
        for column, (role, heading) in enumerate(zip(("input", *ROLES), HEADINGS)):
            x, y = column * WIDTH, index * row_height
            draw.text((x + 7, y + 6), f"{index + 1} {group['stage']} | {heading}", font=normal, fill="white")
            if role not in poses:
                draw.text((x + 7, y + 42), "Unverified", font=small, fill="#fca5a5")
                continue
            image = frame(renderer, model, scratch, poses[role], camera)
            name = f"keyframes/{group['fork_group_id']}_{role}.jpg"
            image.save(folder / name, quality=92)
            images[role] = name
            sheet.paste(image, (x, y + 30))
            if role != "input":
                draw.text((x + 7, y + HEIGHT + 32), result_text(group, role),
                          font=small, fill="#fca5a5" if role == "failure" else "#86efac")
        keyframes[group["fork_group_id"]] = images
    sheet.save(folder / f"object_{operation['operation']:02d}.jpg", quality=92)
    return keyframes


def render_gif(renderer, model, scratch, arrays, operation, folder, *, filename=None) -> None:
    _, normal, small = fonts()
    frames, durations = [], []
    for number, group in enumerate(operation["stages"], 1):
        if "recovery" not in group:
            continue
        nominal, failure, recovery = [arrays[group[role]["qpos_key"]] for role in ROLES]
        camera = stage_camera(model, operation, group, arrays)
        horizon = len(failure) - 1
        end = horizon + len(recovery) - 1
        event_steps = sorted(set(range(0, end, 6)) | {horizon, end, group["intervention_first_control"]})
        for index, step in enumerate(event_steps):
            image = Image.new("RGB", (WIDTH * 2, HEIGHT + 81), "#111827")
            draw = ImageDraw.Draw(image)
            goal = group.get("review_title", group["goal"])
            stage_number = group.get("review_stage_number", number)
            title = f"Object {operation['operation']} | Stage {stage_number}: {goal}"
            draw.text((7, 5), title, fill="white", font=normal)
            if step < horizon:
                right_pose = failure[step]
                phase = "Shared initial state" if step == 0 else f"Counterfactual | {step / RATE:.1f}s"
            else:
                right_pose = recovery[step - horizon]
                if step == horizon:
                    phase = "Failure endpoint"
                elif step == end:
                    phase = "Recovery endpoint"
                else:
                    phase = f"Recovering from failure | {(step - horizon) / RATE:.1f}s"
            draw.text((7, 32), "Nominal" if step < horizon else "Nominal (held at endpoint)", fill="white", font=small)
            draw.text((WIDTH + 7, 32), phase, fill="white", font=small)
            image.paste(frame(renderer, model, scratch, nominal[min(step, horizon)], camera), (0, 53))
            image.paste(frame(renderer, model, scratch, right_pose, camera), (WIDTH, 53))
            if step >= horizon:
                draw.text((7, HEIGHT + 57), result_text(group, "nominal"), fill="#86efac", font=small)
            if step in (horizon, end):
                role = "failure" if step == horizon else "recovery"
                draw.text((WIDTH + 7, HEIGHT + 57), result_text(group, role),
                          fill="#fca5a5" if role == "failure" else "#86efac", font=small)
            frames.append(image)
            delta = event_steps[index + 1] - step if index + 1 < len(event_steps) else 0
            hold = 1100 if step in (horizon, end) else 500 if step == 0 else 0
            durations.append(round(delta * 100 / RATE) * 10 + hold)
    if frames:
        name = filename or f"object_{operation['operation']:02d}_forks.gif"
        write_gif(folder / name, frames, durations, sum(durations))


def render_nominal_sequence(renderer, model, scratch, arrays, operations, folder) -> None:
    """Render every nominal stage in order with continuous simulation time."""
    _, normal, small = fonts()
    frames, indices = [], []
    previous = None
    for operation in operations:
        for number, group in enumerate(operation["stages"], 1):
            start, stop = group["parent_control_interval"]
            poses = arrays[group["nominal"]["qpos_key"]]
            if previous is not None:
                previous_stop, previous_pose = previous
                if previous_stop != start or not np.array_equal(previous_pose, poses[0]):
                    raise ValueError("Nominal sequence contains a gap")
            previous = stop, poses[-1]
            indices_in_stage = list(range(start, stop, 8))
            if operation is operations[-1] and group is operation["stages"][-1]:
                indices_in_stage.append(stop)
            for tick in indices_in_stage:
                image = Image.new("RGB", (WIDTH, HEIGHT + 54), "#111827")
                draw = ImageDraw.Draw(image)
                draw.text((6, 3), f"Object {operation['operation']}/{len(operations)} | {operation['object']}",
                          fill="white", font=normal)
                draw.text((6, 29), f"{number}. {group['goal']} | t={tick / RATE:.1f}s", fill="white", font=small)
                image.paste(frame(renderer, model, scratch, poses[tick - start], "cam_high"), (0, 54))
                frames.append(image)
                indices.append(tick)
    times = np.rint(np.array(indices) * 100 / RATE).astype(int) * 10
    durations = np.diff(times).tolist() + [1300]
    write_gif(folder / "all_objects_nominal.gif", frames, durations, sum(durations))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    gifs = parser.add_mutually_exclusive_group()
    gifs.add_argument("--gif-operation", type=int, default=1)
    gifs.add_argument("--all-gifs", action="store_true", help="Render every object's forks and the continuous nominal sequence")
    args = parser.parse_args()
    folder = args.folder
    data = json.loads((folder / "dataset.json").read_text())
    model_path = Path(data["model_path"])
    rollouts_path = folder / "rollouts.npz"
    if sha256(model_path) != data["model_sha256"] or sha256(rollouts_path) != data["rollouts_sha256"]:
        raise ValueError("Rollout or scene checksum mismatch")
    model = mujoco.MjModel.from_binary_path(str(model_path))
    qidx, vidx, _, _ = robot_indices(model)
    scratch = mujoco.MjData(model)
    (folder / "keyframes").mkdir(exist_ok=True)
    predictions, recoveries = [], []
    with np.load(rollouts_path) as arrays, mujoco.Renderer(model, width=WIDTH, height=HEIGHT) as renderer:
        for operation in data["operations"]:
            for group in operation["stages"]:
                validate_group(group, arrays)
            images = render_operation(renderer, model, scratch, arrays, operation, folder)
            if args.all_gifs or operation["operation"] == args.gif_operation:
                render_gif(renderer, model, scratch, arrays, operation, folder)
            for group in operation["stages"]:
                if "failure" not in group:
                    continue
                ident = group["fork_group_id"]
                fields = {"fork_group_id": ident, "split_group": data["split_group"]}
                context = {"goal": group["goal"], "stage": group["stage"],
                           "object": operation["object"], "arm": operation["arm"]}
                roles = ["nominal", "failure"]
                if hashlib.sha256(ident.encode()).digest()[0] & 1:
                    roles.reverse()
                asset_map, targets = {}, {}
                for candidate, role in enumerate(roles):
                    asset_map[str(candidate)] = group[role]["controls_key"]
                    targets[str(candidate)] = observations(group[role], operation)
                initial_qpos = arrays[group["nominal"]["qpos_key"]][0]
                initial_qvel = arrays[group["nominal"]["qvel_key"]][0]
                predictions.append({
                    "version": "fineart_stage_predict_v1", **fields,
                    "input": {**context, "rgb": images[ident]["input"], "qpos": initial_qpos[qidx].tolist(),
                              "qvel": initial_qvel[vidx].tolist(), "candidate_ids": list(asset_map)},
                    "assets": {"controls_keys": asset_map},
                    "target": targets,
                })
                if group["status"] != "complete":
                    continue
                repair = group["recovery"]
                qpos, qvel = [arrays[repair[field]][0] for field in ("qpos_key", "qvel_key")]
                label = observations(repair, operation)
                recoveries.append({
                    "version": "fineart_stage_recovery_v1", **fields,
                    "input": {**context, "rgb": images[ident]["failure"],
                              "qpos": qpos[qidx].tolist(), "qvel": qvel[vidx].tolist()},
                    "target": {"controls_key": repair["controls_key"], "after": label},
                    "audit": {"failure_state_sha256": repair["start_sha256"], "expert_method": repair["method"],
                              "remaining_object_stages_verified": repair["object_completion_verified"]},
                })
        if args.all_gifs:
            render_nominal_sequence(renderer, model, scratch, arrays, data["operations"], folder)
    write_jsonl(folder / "predict.jsonl", predictions)
    write_jsonl(folder / "recovery_act.jsonl", recoveries)
    print(f"Prediction groups: {len(predictions)}, verified recovery examples: {len(recoveries)}")


if __name__ == "__main__":
    main()
