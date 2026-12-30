#!/usr/bin/env python3
"""Export a complete recorded episode with selective simulated branch evidence."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import pyarrow.parquet as pq

from export_fineart_slow_act import ARMS, MAX_STEPS, RATE, REVIEW_LIMITS, THINK, action_windows, digest, kinematics, sft_record


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def load_episode(manifest):
    file = Path(manifest["source_parquet"])
    columns = ["frame_index", "timestamp", "observation.state", "action", "task_index", "language_persistent"]
    table = pq.read_table(file, columns=columns, filters=[("episode_index", "=", manifest["source_episode"])])
    ticks = table["frame_index"].to_numpy()
    t = table["timestamp"].to_numpy()
    q = np.asarray(table["observation.state"].to_pylist())
    u = np.asarray(table["action"].to_pylist())
    if not (np.array_equal(ticks, np.arange(len(t))) and q.shape == u.shape == (len(t), 14)
            and all(np.isfinite(x).all() for x in (q, u, t))
            and np.allclose(np.diff(t), 1 / RATE, atol=2e-5, rtol=0)):
        raise ValueError("Incomplete or invalid source episode")
    if not np.array_equal(u[:-1], q[1:]):
        raise ValueError("This exporter requires source position targets to equal the next recorded joint row")
    indices = set(table["task_index"].to_pylist())
    if len(indices) != 1:
        raise ValueError("Inconsistent task indices")
    task_table = pq.read_table(file.parents[2] / "meta/tasks.parquet", filters=[("task_index", "=", indices.pop())])
    if len(task_table) != 1:
        raise ValueError("Unable to identify episode task")
    task = task_table["task"][0].as_py()
    events = {}
    for row in table["language_persistent"][0].as_py() or []:
        if row.get("style") != "subtask":
            continue
        frame = int(round(row["timestamp"] * RATE))
        if not 0 <= frame <= int(ticks[-1]) or abs(t[frame] - row["timestamp"]) > 1e-3:
            raise ValueError("Source subtask timestamp is not on the saved clock")
        label = {"text": row["content"], "timestamp_s": row["timestamp"],
                 "frame": frame, "source": "FineART_human_annotation"}
        if frame in events and label != events[frame]:
            raise ValueError(f"Conflicting source annotations at frame {frame}")
        events[frame] = label
    return q, u, t, task, events


def simulation_reviews(public, hierarchy, pairs):
    by_id = {pair["sample_id"]: pair for pair in pairs}
    reviews = {}
    for real, planned, sim in zip(public["real"]["object_interactions"],
                                  hierarchy["object_tasks_in_demonstrated_order"],
                                  public["simulation"]["object_interactions"], strict=True):
        if real["operation"] != sim["operation"] or planned["object"] != sim["object"]:
            raise ValueError("Ambiguous source to simulation correspondence")
        rows = []
        for stage, spec in zip(sim["stages"], planned["plan_view"]["target"], strict=True):
            pair = by_id[spec["stage_sample_id"]]
            negative = next(v for v in stage["counterfactuals"] if v["id"] == pair["sample_id"])
            failure = negative["prediction_target"]
            repair = negative["recovery"]["executed"]
            nominal = stage["nominal"]
            if (nominal["start_state_sha256"] != failure["start_state_sha256"]
                    or failure["end_state_sha256"] != repair["start_state_sha256"]
                    or not negative["recovery"]["remaining_object_stages_passed"]):
                raise ValueError("Invalid saved fork")
            rows.append({
                "stage": stage["stage"], "goal": stage["goal"], "fork_id": stage["fork_id"],
                "negative_id": negative["id"], "shared_start_rgb": "../" + stage["input"]["rgb"],
                "nominal": {"after_rgb": "../" + nominal["after"]["rgb"],
                            "controls_key": nominal["controls_key"], "change": nominal["change"]},
                "counterfactual": {"action": negative["action_description"],
                                   "after_rgb": "../" + failure["after"]["rgb"],
                                   "controls_key": failure["controls_key"], "change": failure["change"]},
                "recovery": {"action": negative["recovery"]["expert_action_description"],
                             "after_rgb": "../" + repair["after"]["rgb"],
                             "controls_key": repair["controls_key"], "change": repair["change"]},
            })
        reviews[tuple(real["source_action_interval"])] = {
            "status": "adapted_simulation_review_only",
            "object_id": sim["object"], "source_correspondence": "reviewed_object_interaction",
            "raw_real_replay_passed": False, "real_conditioned_counterfactual_accepted": False,
            "episode_ref": "../episode.json", "trajectory_arrays": "../trajectories.npz",
            "stages": rows,
        }
    return reviews


def first_observable_frame(source):
    cap = cv2.VideoCapture(source["path"], cv2.CAP_FFMPEG, [cv2.CAP_PROP_N_THREADS, 2])
    try:
        i = 0
        while cap.isOpened():
            ok, raw = cap.read()
            if not ok:
                break
            if float(raw.mean()) >= 3.:
                return i
            i += 1
    finally:
        cap.release()
    raise ValueError("Camera has no usable starting image")


def export_video(source, times, wanted, anchors, labels, out):
    """Decode once and preserve original PTS for facts and training windows."""
    cap = cv2.VideoCapture(source["path"], cv2.CAP_FFMPEG, [cv2.CAP_PROP_N_THREADS, 2])
    if not cap.isOpened():
        raise ValueError("Source camera could not be opened")
    drawn = sorted(set(range(0, len(times), 20)) | anchors | {len(times) - 1})
    render_ticks = set(drawn)
    font_file = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    font = ImageFont.truetype(str(font_file), 13) if font_file.exists() else ImageFont.load_default()
    images, frames, pts_rows = {}, [], {}
    first_visible = None
    try:
        for i, source_t in enumerate(times):
            if not cap.grab():
                raise ValueError(f"Missing source camera frame {i}")
            # Decode until the first usable image is known, even between sampled frames.
            if i not in render_ticks and i not in wanted and first_visible is not None:
                continue
            ok, raw = cap.retrieve()
            pts = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
            error = abs(pts - source["episode_pts_origin_s"] - float(source_t))
            if not ok or error > .001:
                raise ValueError(f"Source RGB/robot PTS mismatch at {i}")
            if first_visible is None and float(raw.mean()) >= 3.:
                first_visible = i
                wanted.add(i)
            rgb = cv2.cvtColor(cv2.resize(raw, (384, 216), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
            image = Image.fromarray(rgb)
            if i in wanted:
                name = f"images/frame_{i:05d}.jpg"
                image.save(out / name, quality=86)
                images[i], pts_rows[i] = name, pts
            if i in render_ticks:
                card = Image.new("RGB", (384, 261), "#111827")
                draw = ImageDraw.Draw(card)
                draw.text((6, 3), f"Real | frame {i} | {float(source_t):.2f} s", fill="white", font=font)
                draw.text((6, 23), labels[i], fill="#bfe3ee", font=font)
                card.paste(image, (0, 45))
                frames.append(card.quantize(colors=128, method=Image.Quantize.FASTOCTREE))
    finally:
        cap.release()
    ticks = np.rint(times[drawn] * 100).astype(int) * 10
    durations = np.diff(ticks).tolist() + [1000]
    frames[0].save(out / "real_full_episode.gif", append_images=frames[1:], save_all=True,
                   duration=durations, loop=0, disposal=2, optimize=False)
    with Image.open(out / "real_full_episode.gif") as gif:
        if gif.n_frames != len(drawn):
            raise ValueError("The preview did not preserve the annotated boundaries")
    return images, pts_rows, first_visible


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("episode-dir", "source-manifest", "wmllm-root", "geometry-root", "out"):
        parser.add_argument("--" + flag, required=True, type=Path)
    args = parser.parse_args()
    public = json.loads((args.episode_dir / "episode.json").read_text())
    manifest = json.loads(args.source_manifest.read_text())
    if digest(args.source_manifest) != public["source"]["source_manifest_sha256"]:
        raise ValueError("Episode source does not match the showcase")
    review = simulation_reviews(public, json.loads((args.episode_dir / "task_hierarchy.json").read_text()),
                                json.loads((args.episode_dir / "joint_stage_examples.json").read_text()))
    q, u, times, task, events = load_episode(manifest)
    end = len(q) - 1
    boundaries = sorted({0, *events, end})
    sys.path.insert(0, str(args.wmllm_root / "tools/data"))
    from convert_fineart_actions import encode_segments, load_fk, validate_fineart_profile
    from fineart_action_protocol import serialize_response, validate_context
    from robot_profile import load_profile, profile_identity, quantize

    config = args.wmllm_root / "configs/protocols/action/ee_delta_mm_deg_v3/fineart_trossen"
    lock = config / "geometry.lock.json"
    profile = load_profile(config / "action_profile_v1.json")
    fk, mapping = load_fk(args.geometry_root, lock)
    validate_fineart_profile(profile, mapping, fk)
    identity = profile_identity(profile)
    poses, state = kinematics(q, fk, mapping, profile, quantize)
    jaws = {arm: q[:, mapping["order"].index(f"{arm}_gripper_finger")] * 1000 for arm in ARMS}
    observed_start = first_observable_frame(manifest["source_camera_refs"]["cam_high"])
    segments, windows = [], []
    required = set(boundaries)
    labels = [""] * len(times)
    for number, (start, stop) in enumerate(zip(boundaries, boundaries[1:])):
        annotation = events.get(start)
        segment_id = f"interval_{number:02d}"
        sim = review.get((start, stop))
        role = ("unlabeled_context" if annotation is None else
                "return_and_terminal_context" if "return to home" in annotation["text"].lower() else
                "object_interaction")
        cover = sim if sim else {"status": "fact_only",
                "reason": "missing_verified_scene_object" if role == "object_interaction" else "no_verified_object_fork",
                "real_conditioned_counterfactual_accepted": False}
        segment = {
            "id": segment_id, "role": role, "annotation_status": "source_labeled" if annotation else "unlabeled",
            "source_annotation": annotation, "instance_status": "reviewed_to_sim" if sim else "unverified",
            "source_action_interval": [start, stop], "observation_end_frame": stop,
            "source_time_s": [float(times[start]), float(times[stop])],
            "fact": {"action_rows": [start, stop], "state_rows": [start, stop + 1],
                     "act_window_ids": [], "observed_trajectory_origin": "real_demonstration"},
            "simulation_review": cover,
        }
        segments.append(segment)
        mid = (start + stop) // 2
        segment["fact"]["observation_frames"] = sorted({start, mid, stop})
        required.update(segment["fact"]["observation_frames"])
        label = annotation["text"] if annotation else "No source subtask annotation"
        labels[start:stop] = [label] * (stop - start)
        observation_start = max(start, observed_start)
        if observation_start >= stop:
            segment["fact"]["act_status"] = "raw_facts_only_no_usable_image"
            continue
        local_poses = {arm: v[observation_start:stop + 1] for arm, v in poses.items()}
        local_jaws = {arm: v[observation_start:stop + 1] for arm, v in jaws.items()}
        try:
            candidates = list(action_windows(local_poses, local_jaws,
                                             state[observation_start:stop + 1], profile, encode_segments))
        except ValueError as exc:
            segment["fact"].update(act_status="raw_facts_only_codec_rejected", codec_reason=str(exc))
            continue
        segment["fact"].update(act_status="compiled_recorded_targets",
                               act_source_interval=[observation_start, stop])
        for a, b, ticks, encoded in candidates:
            frame = observation_start + a
            sample_id = f"ep{public['episode']}_f{frame:05d}_act"
            window = {"id": sample_id, "segment_id": segment_id, "source_action_interval": [frame, observation_start + b],
                      "source_step_ticks": ticks, "control_steps": encoded["steps"],
                      "errors_by_arm": encoded["errors_by_arm"]}
            windows.append(window)
            segment["fact"]["act_window_ids"].append(sample_id)
            required.add(frame)
        print(segment_id, start, stop, segment["fact"]["act_status"], len(candidates), flush=True)
    labels[-1] = labels[-2]

    out = args.out
    (out / "images").mkdir(parents=True, exist_ok=False)
    images, pts_rows, visible = export_video(manifest["source_camera_refs"]["cam_high"], times, required,
                                             set(boundaries), labels, out)
    if visible != observed_start:
        raise ValueError("First observable frame changed between source reads")
    samples = []
    segment_map = {s["id"]: s for s in segments}
    for window in windows:
        frame, _ = window["source_action_interval"]
        segment = segment_map[window["segment_id"]]
        subtask = (segment["source_annotation"] or {}).get("text")
        window.update(current_rgb=images[frame], video_pts_s=pts_rows[frame], state=state[frame],
                      observation_usable=visible is not None and frame >= visible)
        if not window["observation_usable"]:
            continue
        first = frame == public["real"]["object_interactions"][0]["source_action_interval"][0]
        user = {"task": task + ". " + subtask if subtask else task, "state": state[frame], "action_profile": identity,
                "current_images": {"cam_high": "<image>"}}
        response = {"progress": subtask, "steps": window["control_steps"]}
        validate_context(response, user, profile)
        serialized = serialize_response(response, profile)
        assistant = f"<think>{THINK}</think>\n{serialized}" if first else serialized
        samples.append(sft_record({"sample_id": window["id"], "task_type": "slow_act" if first else "act",
                                   "images": [images[frame]], "user": user, "assistant": assistant}))
    for segment in segments:
        fact = segment["fact"]
        fact["keyframes"] = [{"frame": i, "timestamp_s": float(times[i]), "video_pts_s": pts_rows[i],
                              "rgb": images[i], "observed": True} for i in fact.pop("observation_frames")]

    np.savez_compressed(out / "real_episode_30hz.npz", states=q, actions_with_next_observation=u[:-1],
                        terminal_action_without_next_observation=u[-1], timestamps_s=times, frame_indices=np.arange(len(q)))
    write_json(out / "full_episode_sample.json", {
        "schema": "fineart_full_real_episode_sample_v1", "episode": public["episode"], "task": task,
        "split_group": public["split_group"], "source": public["source"],
        "unrolled_action_sample_count": len(samples), "source_state_count": len(q),
        "source_action_count_with_next_observation": len(q) - 1,
        "terminal_source_action": "retained_without_supervision",
        "source_arrays": "real_episode_30hz.npz", "video": "real_full_episode.gif",
        "act_training_projection": "real_episode_act_windows.jsonl",
        "first_observable_frame": visible, "source_fps": RATE, "image_camera": "cam_high",
        "initial_observation": None if visible is None else {
            "frame": visible, "timestamp_s": float(times[visible]), "rgb": images[visible], "state": state[visible],
        },
        "action_protocol": identity, "wmllm_revision": subprocess.check_output(
            ["git", "-C", str(args.wmllm_root), "rev-parse", "HEAD"], text=True).strip(),
        "geometry_lock_sha256": digest(lock), "codec_limits": REVIEW_LIMITS, "max_control_steps_per_window": MAX_STEPS,
        "action_label_status": "recorded_fact_kinematic_codec_checked_physical_execution_unverified",
        "segments": segments, "control_windows": windows,
    })
    (out / "real_episode_act_windows.jsonl").write_text("".join(json.dumps(s, ensure_ascii=False) + "\n" for s in samples))
    print(f"Recorded {len(q)} frames and {len(segments)} intervals, exported {len(samples)} action windows", flush=True)


if __name__ == "__main__":
    main()
