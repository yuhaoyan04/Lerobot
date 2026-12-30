#!/usr/bin/env python3
"""Package paired real recordings and simulated decision forks as portable SLOW examples."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

import mujoco
import numpy as np
import pyarrow.parquet as pq
from PIL import Image, ImageDraw

from export_fineart_complete_review import save_json, write_gif
from export_fineart_object_forks import (
    HEIGHT, WIDTH, RATE, fonts, frame, observations, render_gif, render_nominal_sequence,
    robot_indices,
)
from export_fineart_object_forks import digest, sha256, stage_camera, validate_group
from read_fineart_segment import episode_arrays
from replay_fineart_episode import decode_frames
from fineart_atomic_observations import PickPlaceEvidence


FAMILIES = {
    "wrong_direction": ("横向偏离目标", "退回偏离前的位置，再对准抓取点"),
    "overshoot": ("沿接近方向越过目标", "沿偏移路径退回，再到达抓取点"),
    "rollback": ("接近后折返", "稳定后重新靠近"),
    "undershoot": ("提前停住，未到抓取点", "补完接近动作"),
    "late_close": ("抬臂后才闭夹", "先张开，下降重新抓取，再抬臂"),
    "off_target_close": ("从目标退开后闭夹", "先张开，回到目标抓取位再抓起"),
    "no_close": ("保持夹爪张开并抬臂", "张开回退至抓取位，再闭合并抬升"),
    "wrong_destination": ("持物搬运途中折返", "保持夹持，重新搬入并下降"),
    "insufficient_descent": ("搬到框上方但下降不足", "继续下降至可放置高度"),
    "lift_before_release": ("未松手便重新抬升", "把持有的物体降回框底后松开"),
    "no_release": ("到达框底仍保持夹持", "继续执行松夹直至脱离物体"),
    "reverse_after_withdrawal": ("撤离后向框边折返", "重走撤离路径并回位"),
    "incomplete_return": ("撤离途中提前停住", "补完撤离和回位"),
}
STAGES = {"approach": "靠近并对准", "grasp": "抓住并抬升", "insert": "搬入并下降",
          "release": "在框底释放", "return": "撤离并回位"}


def attach_source_subtasks(real, parquet, episode, times):
    table = pq.read_table(parquet, filters=[("episode_index", "=", episode)], columns=["language_persistent"])
    if len(table) == 0:
        raise ValueError(f"No source annotations for {episode}")
    subtasks = table["language_persistent"][0].as_py()
    for operation in real["object_interactions"]:
        lo, hi = operation["source_action_interval"]
        margin = .5 / RATE
        operation["source_subtasks"] = [
            {"text": row["content"], "start_time_s": row["timestamp"], "source": "FineART_human_annotation"}
            for row in subtasks if row["style"] == "subtask" and times[lo] - margin <= row["timestamp"] < times[hi] - margin
        ]


def real_observations(manifest, episode, operations, folder, stored):
    source = episode_arrays(manifest["source_parquet"], episode)
    times = source["timestamp"]
    camera = manifest["source_camera_refs"]["cam_high"]
    intervals = [o["source_task_control_interval"] for o in operations]
    if any(left[1] != right[0] for left, right in zip(intervals, intervals[1:])):
        raise ValueError("Source intervals must be continuous")
    low, high = intervals[0][0], intervals[-1][1]
    indices = set(range(low, high + 1, 10))
    keyframes = []
    for start, stop in intervals:
        keys = sorted(set(np.linspace(start, stop, 5, dtype=int)))
        keyframes.append(keys)
        indices.update(keys)
    indices = sorted(indices)
    view = Path(camera["path"])
    frames, images = [], {}
    wanted = set(i for keys in keyframes for i in keys)
    _, normal, small = fonts()
    for tick, (rgb, pts, error) in zip(indices, decode_frames(view, times[indices], camera["episode_pts_origin_s"], RATE), strict=True):
        image = Image.fromarray(rgb).resize((384, 216), Image.Resampling.LANCZOS)
        if tick in wanted:
            filename = f"images/real_{tick:05d}.jpg"
            image.save(folder / filename, quality=86)
            images[tick] = {"rgb": filename, "source_frame_index": int(tick), "source_time_s": float(times[tick]),
                            "video_pts_s": pts, "alignment_error_s": error, "camera": "cam_high",
                            "epistemic_status": "observed", "proprio": source["state"][tick].tolist()}
        number = next((i for i, (_, stop) in enumerate(intervals, 1) if tick < stop), len(intervals))
        preview = Image.new("RGB", (384, 260), "#111827")
        draw = ImageDraw.Draw(preview)
        draw.text((6, 3), f"Real | ep {episode} | object {number}", font=normal, fill="white")
        draw.text((6, 28), f"Frame {tick} | {float(times[tick]):.2f} s", font=small, fill="white")
        preview.paste(image, (0, 44))
        frames.append(preview)
    display_ticks = np.rint((times[indices] - times[low]) * 100).astype(int) * 10
    durations = np.diff(display_ticks).tolist() + [1000]
    write_gif(folder / "real_sequence.gif", frames, durations, sum(durations))
    stored.update(real_state=source["state"][low:high + 1], real_action=source["action"][low:high],
                  real_time_s=times[low:high + 1], real_frame_index=source["frame_index"][low:high + 1])
    real = {
        "role": "recorded_demonstration", "video_preview": "real_sequence.gif", "camera": "cam_high",
        "source_action_interval": [low, high], "npz_offset_source_frame": low,
        "source_video_path": "/".join(view.parts[-4:]),
        "source_parquet_path": "/".join(Path(manifest["source_parquet"]).parts[-3:]),
        "object_interactions": [
            {"operation": o["operation"], "object": o["object"], "source_action_interval": bounds,
             "source_observation_end_inclusive": bounds[1],
             "keyframes": [images[i] for i in keys]}
            for o, bounds, keys in zip(operations, intervals, keyframes, strict=True)
        ],
    }
    attach_source_subtasks(real, manifest["source_parquet"], episode, times)
    return real


def simulation_clip(renderer, model, scratch, arrays, folder, stored, row, ident, camera, operation, qidx, before):
    poses = arrays[row["qpos_key"]]
    commands = arrays[row["controls_key"]]
    velocities = arrays[row["qvel_key"]]
    action_key = ident + "_controls"
    stored[action_key] = commands
    stored[ident + "_qpos"] = poses
    stored[ident + "_qvel"] = velocities
    name = f"images/{ident}.jpg"
    frame(renderer, model, scratch, poses[-1], camera).save(folder / name, quality=84)
    observed = row["terminal_observation"]
    state = observations(row, operation)
    delta = {
        "object_translation_m": (np.array(observed["object_xyz_m"]) - before["object_xyz_m"]).tolist(),
        "gripper_translation_m": (np.array(observed["ee_xyz_m"]) - before["ee_xyz_m"]).tolist(),
        "floor_contact": [before["floor_contact"], observed["floor_contact"]],
        "bilateral_contact": [before["bilateral_contact"], observed["bilateral_contact"]],
        "robot_object_contact": [before["robot_object_contact"], observed["robot_object_contact"]],
        "bin_footprint_inside": [before["inside_bin"], observed["inside_bin"]],
    }
    return {
        "start_state_sha256": row["start_sha256"], "end_state_sha256": row["end_sha256"],
        "steps": len(commands), "duration_s": len(commands) / RATE,
        "controls_key": action_key, "qpos_key": ident + "_qpos", "qvel_key": ident + "_qvel",
        "after": {"rgb": name, "proprio": poses[-1, qidx].tolist(), "world_state": state},
        "change": delta, "verification": row["goal"]["checks"],
    }


def simulation_operations(data, manifest, renderer, model, scratch, arrays, folder, stored, *, render_previews=True):
    qidx, _, _, _ = robot_indices(model)
    output, counts = [], Counter()
    first_preview = None
    last_hash = None
    run = Path(manifest["parent_run"])
    audit = json.loads((run / "audit.json").read_text())
    gate = json.loads((run / "independent_validation.json").read_text())
    with np.load(Path(manifest["prepared"]) / "source_references.npz") as refs:
        home = refs["states"][0]
    for operation in data["operations"]:
        initial = arrays[operation["stages"][0]["nominal"]["qpos_key"]][0]
        evidence = PickPlaceEvidence(model, operation["object"], operation["arm"], initial, home,
                                     audit["kinematic_grasp_plan"][operation["operation"] - 1]["planned_target_cell_m"],
                                     gate["bin_interior_xy_bounds_m"])
        stage_rows = []
        for group in operation["stages"]:
            ident = group["fork_group_id"]
            source = arrays[group["checkpoint_key"]]
            if digest(source) != group["checkpoint_sha256"]:
                raise ValueError("Damaged starting state")
            if last_hash is not None and last_hash != group["checkpoint_sha256"]:
                raise ValueError("The nominal sequence must have a continuous state chain")
            last_hash = group["nominal"]["end_sha256"]
            pose = arrays[group["nominal"]["qpos_key"]][0]
            camera = stage_camera(model, operation, group, arrays)
            path = f"images/{ident}_start.jpg"
            frame(renderer, model, scratch, pose, camera).save(folder / path, quality=84)
            vel = arrays[group["nominal"]["qvel_key"]][0]
            source_state = evidence.observe(pose, vel)
            selected = set(group["selected_counterfactual_ids"])
            variants = [v for v in group["counterfactuals"] if v["id"] in selected]
            for branch in variants:
                validate_group({**group, **branch}, arrays)
            before = {"rgb": path, "proprio": pose[qidx].tolist(), "integration_state_sha256": group["checkpoint_sha256"]}
            positive = simulation_clip(renderer, model, scratch, arrays, folder, stored, group["nominal"],
                                       ident + "_nominal", camera, operation, qidx, source_state)
            row = {
                "fork_id": ident, "stage": group["stage"], "goal": STAGES[group["stage"]],
                "nominal_simulation_control_interval": group["parent_control_interval"],
                "input": before, "nominal": positive, "counterfactuals": [],
            }
            if "lift_boundary" in group:
                row["lift_boundary"] = group["lift_boundary"]
            for variant in variants:
                action_text, repair_text = FAMILIES[variant["family"]]
                wrong = simulation_clip(renderer, model, scratch, arrays, folder, stored, variant["failure"],
                                        variant["id"] + "_wrong", camera, operation, qidx, source_state)
                repair = simulation_clip(renderer, model, scratch, arrays, folder, stored, variant["recovery"],
                                         variant["id"] + "_repair", camera, operation, qidx,
                                         variant["failure"]["terminal_observation"])
                if not variant["recovery"]["object_completion_verified"]:
                    raise ValueError("Recovery must complete the object interaction")
                method = variant["recovery"]["method"]
                suffix = variant["recovery"]["remaining_nominal_stages"]
                if method.startswith("release_then_retreat_"):
                    repair_text += "，然后沿撤离路径拉开夹爪与骰子的间距"
                row["counterfactuals"].append({
                    "id": variant["id"], "intervention_family": variant["family"], "action_description": action_text,
                    "first_changed_control": variant["intervention_first_control"], "prediction_target": wrong,
                    "diagnosis": {"failed_checks": [k for k, v in wrong["verification"].items() if not v["passed"]]},
                    "recovery": {"input": wrong["after"], "expert_action_description": repair_text,
                                 "method": method, "executed": repair,
                                 "remaining_object_stages_passed": True,
                                 "controls_consumed_from_next_stage": sum(
                                     part.get("controls_consumed_during_recovery", 0) for part in suffix
                                 )},
                    "spatial_intervention_measurement": variant.get("contrast"),
                })
                counts[variant["family"]] += 1
                if first_preview is None and group["stage"] == "grasp":
                    first_preview = {**operation, "stages": [{**group, **variant, "contrast": None,
                                                               "review_stage_number": 2}]}
            stage_rows.append(row)
        output.append({"object": operation["object"], "operation": operation["operation"], "arm": operation["arm"],
                       "stages": stage_rows})
    if render_previews and first_preview:
        render_gif(renderer, model, scratch, arrays, first_preview, folder, filename="grasp_fork.gif")
    if render_previews:
        render_nominal_sequence(renderer, model, scratch, arrays, data["operations"], folder)
    return output, counts


def make_tasks(operations, episode):
    """Portable task records keep privileged predictions and future frames under target."""
    tasks = []
    for op in operations:
        for stage in op["stages"]:
            common = {"episode": episode, "fork_id": stage["fork_id"], "goal": stage["goal"], "object": op["object"], "active_arm": op["arm"]}
            for result in [stage["nominal"], *(branch["prediction_target"] for branch in stage["counterfactuals"])]:
                tasks.append({"task": "PREDICT", **common,
                              "input": {k: stage["input"][k] for k in ("rgb", "proprio")},
                              "assets": {"controls_key": result["controls_key"]},
                              "target": {"state": result["after"], "change": result["change"],
                                         "checks": result["verification"]}})
            for branch in stage["counterfactuals"]:
                example = branch["recovery"]
                failed = example["input"]
                result = example["executed"]
                tasks.append({"task": "RECOVER", **common,
                              "input": {k: failed[k] for k in ("rgb", "proprio")},
                              "target": {"diagnosis": branch["diagnosis"],
                                         "plan": example["expert_action_description"],
                                         "controls_key": result["controls_key"], "state": result["after"],
                                         "change": result["change"]}})
    return tasks


def export_episode(package, out):
    source = json.loads((package / "dataset.json").read_text())
    episode = source["source_episode"]
    model_path = Path(source["model_path"])
    manifest_path = Path(source["source_manifest"])
    manifest = json.loads(manifest_path.read_text())
    if (sha256(model_path) != source["model_sha256"] or sha256(manifest_path) != source["source_manifest_sha256"]
            or sha256(package / "rollouts.npz") != source["rollouts_sha256"]):
        raise ValueError("Local source checksum changed")
    folder = out / "episodes" / str(episode)
    (folder / "images").mkdir(parents=True, exist_ok=True)
    stored = {}
    real = real_observations(manifest, episode, source["operations"], folder, stored)
    model = mujoco.MjModel.from_binary_path(str(model_path))
    scratch = mujoco.MjData(model)
    with np.load(package / "rollouts.npz") as arrays, mujoco.Renderer(model, width=WIDTH, height=HEIGHT) as renderer:
        operations, mix = simulation_operations(source, manifest, renderer, model, scratch, arrays, folder, stored)
    np.savez_compressed(folder / "trajectories.npz", **stored)
    tasks = make_tasks(operations, episode)
    save_json(folder / "episode.json", {
        "schema": "fineart_branching_world_v1", "episode": episode, "split_group": source["split_group"],
        "task": "依次将四枚已建模的大骰子放入容器",
        "source": {"dataset": "lerobot/FineART", "license": "CC-BY-4.0",
                   "url": "https://huggingface.co/datasets/lerobot/FineART",
                   "source_manifest_sha256": source["source_manifest_sha256"]},
        "alignment": {"granularity": "object_interaction", "join_key": "operation", "paired_by": "reviewed_source_scope",
                      "frame_alignment": None, "sim_controls": "adapted_trajectory"},
        "real": real,
        "simulation": {"domain": "MuJoCo", "version": source["mujoco_version"],
                       "epistemic_status": "derived_from_executed_simulation", "scene_sha256": source["model_sha256"],
                       "nominal_preview": "all_objects_nominal.gif", "fork_preview": "grasp_fork.gif",
                       "control_protocol": source["protocol"], "object_interactions": operations},
        "trajectory_arrays": "trajectories.npz",
        "training_examples": "examples.json",
        "excluded_source_after_objects": json.loads((Path(manifest["prepared"]) / "preparation.json").read_text())
            ["scope"]["unsupported_next_goal"],
    })
    save_json(folder / "examples.json", tasks)
    summary = {"episode": episode, "objects": len(operations), "stages": sum(len(o["stages"]) for o in operations),
               "counterfactuals": sum(mix.values()), "selected_families": dict(mix),
               "predict": sum(t["task"] == "PREDICT" for t in tasks),
               "recover": sum(t["task"] == "RECOVER" for t in tasks)}
    save_json(folder / "summary.json", summary)
    print(json.dumps(summary), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    export_episode(args.package, args.out)


if __name__ == "__main__":
    main()
