#!/usr/bin/env python3
"""Compile one four-view FAST window per source-labeled FineART object interaction."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

from convert_fineart_actions import encode_segments, load_fk, validate_fineart_profile
from export_fineart_full_episode import load_episode
from export_fineart_guide_pilot import CAMERAS, chat, extract_views, jsonl, sha256
from export_fineart_slow_act import ARMS, RATE, SYSTEM, action_windows, kinematics
from fineart_action_protocol import serialize_response, validate_context
from robot_profile import DEFAULT_PROFILE, profile_identity, quantize


def build(source, fk, mapping, output):
    manifest_path = Path(source["source_manifest"])
    if sha256(manifest_path) != source["source_manifest_sha256"]:
        raise ValueError("Source manifest changed since simulation")
    manifest = json.loads(manifest_path.read_text())
    episode = source["source_episode"]
    folder = output / str(episode)
    (folder / "images").mkdir(parents=True, exist_ok=True)
    states, _, times, task, events = load_episode(manifest)
    pts = manifest["source_camera_refs"]
    captures = {camera: cv2.VideoCapture(pts[camera]["path"]) for camera in CAMERAS}
    object_intervals = {tuple(o["source_task_control_interval"]): o for o in source["operations"]}
    # Adjacent repeated labels are multiple annotations of the same interaction.
    starts = []
    repeated = {}
    for frame, label in sorted(events.items()):
        if starts and events[starts[-1]]["text"] == label["text"]:
            repeated[starts[-1]].append(label)
        else:
            starts.append(frame)
            repeated[frame] = []
    boundaries = [*starts, len(states) - 1]
    rows, evidence, annotations, rejected = [], [], [], []
    try:
        if not all(cap.isOpened() and abs(cap.get(cv2.CAP_PROP_FPS) - RATE) < 1e-6 for cap in captures.values()):
            raise ValueError(f"Missing camera or FPS mismatch in episode {episode}")
        for start, end in zip(boundaries, boundaries[1:]):
            label = events[start]
            if "return to home" in label["text"].lower():
                continue
            related = object_intervals.get((start, end))
            annotations.append({"source_interval": [start, end], "source_annotation": label,
                                "repeated_source_annotations": repeated[start], "simulation_operation": None if related is None else related["operation"]})
            last = min(start + 48, end)
            window = states[start:last + 1]
            poses, obs = kinematics(window, fk, mapping, DEFAULT_PROFILE, quantize)
            carriages = {arm: window[:, mapping["order"].index(f"{arm}_gripper_finger")] * 1000 for arm in ARMS}
            try:
                offset, stop, ticks, encoding = next(action_windows(poses, carriages, obs, DEFAULT_PROFILE, encode_segments))
                if offset or not ticks or sum(ticks) != stop:
                    raise ValueError("Unexpected first window schedule")
                paths = extract_views(captures, pts, float(times[start]), RATE, start, folder)
                paths = {camera: f"{episode}/{path}" for camera, path in paths.items()}
                context = {"task": task, "subtask": label["text"], "state": obs[0],
                           "action_profile": profile_identity(), "command_frame": "fineart_trossen_world",
                           "position_unit": "mm", "control": {"source_fps": RATE, "step_ticks": ticks}}
                response = {"progress": None, "steps": encoding["steps"]}
                validate_context(response, context, DEFAULT_PROFILE)
            except ValueError as exc:
                rejected.append({"source_interval": [start, end], "subtask": label["text"], "reason": str(exc)})
                continue
            identifier = f"ep{episode}_f{start:05d}_fast"
            sample_type = "fast_real" if related else "fast_real_fallback"
            row = chat(identifier, sample_type, "real", source["split_group"], paths, SYSTEM, context,
                       serialize_response(response, DEFAULT_PROFILE))
            row.update(scene_id=f"ep{episode}", cot_style="fast")
            rows.append(row)
            evidence.append({
                "sample_id": identifier, "visual_domain": "real", "source_dataset": manifest["source_dataset"],
                "source_episode": episode, "split_group": source["split_group"],
                "source_interaction_interval": [start, end], "source_action_window": [start, start + stop],
                "episode_video_pts_s": float(times[start]), "source_annotation": label,
                "source_parquet": "/".join(Path(manifest["source_parquet"]).parts[-4:]),
                "source_video_paths": {camera: "/".join(Path(pts[camera]["path"]).parts[-4:]) for camera in CAMERAS},
                "images_before": paths, "label_origin": "recorded_demonstration_targets",
                "world_state": None, "label_compiler_errors": encoding["errors_by_arm"],
                "simulation_alignment": "task_related" if related else "no_verified_scene_correspondence",
                "source_manifest_sha256": source["source_manifest_sha256"],
            })
    finally:
        for cap in captures.values():
            cap.release()
    matched = {row["simulation_operation"] for row in annotations if row["simulation_operation"] is not None}
    if matched != {o["operation"] for o in source["operations"]}:
        raise ValueError(f"Source labels do not cover all modeled interactions in episode {episode}: {matched}")
    jsonl(folder / "real_chat.jsonl", rows)
    jsonl(folder / "real_records.jsonl", evidence)
    (folder / "real_index.json").write_text(json.dumps({
        "episode": episode, "task": task, "source_state_count": len(states),
        "source_action_count_with_next_observation": len(states) - 1, "annotations": annotations,
        "rejected_windows": rejected, "exporter_sha256": sha256(Path(__file__)),
    }, ensure_ascii=False, indent=2) + "\n")
    print(episode, "FAST windows:", len(rows), "rejected:", len(rejected), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, nargs="+", required=True)
    parser.add_argument("--geometry-root", type=Path, required=True)
    parser.add_argument("--geometry-lock", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    fk, mapping = load_fk(args.geometry_root, args.geometry_lock)
    validate_fineart_profile(DEFAULT_PROFILE, mapping, fk)
    for directory in args.sources:
        build(json.loads((directory / "dataset.json").read_text()), fk, mapping, args.out)


if __name__ == "__main__":
    main()
