#!/usr/bin/env python3
"""Compile one complete FineART demonstration into consecutive action-supervised windows."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
import pinocchio as pin


REVIEW_LIMITS = {"position_mm": 2.0, "rotation_deg": 1.5, "carriage_mm": .55}
MAX_SEGMENT_TICKS = 12
MAX_STEPS = 4
ARMS = ("left", "right")
RATE = 30
THINK = ("Locate the large purple die on the right. Raise and reposition the left wrist as the right arm "
         "starts the approach. Check alignment before closing. Lifting with open fingers could leave the die on the table.")
SYSTEM = (
    "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. "
    "Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments "
    "then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. "
    "Positive grip opens the single mirrored carriage, range 0 to 44 mm. "
    "Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. "
    "In SLOW ACT a brief <think> block may precede the action JSON."
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sft_record(row):
    prompt = {key: value for key, value in row["user"].items() if key != "current_images"}
    content = "cam_high <image>\n" + json.dumps(prompt, ensure_ascii=False, separators=(",", ":"))
    if content.count("<image>") != len(row["images"]):
        raise ValueError("An ACT window requires exactly the current image")
    return {key: row[key] for key in ("sample_id", "task_type", "images")} | {
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": content},
            {"role": "assistant", "content": row["assistant"]},
        ],
    }


def kinematics(states, fk, mapping, profile, quantize):
    poses = {arm: [] for arm in ARMS}
    inputs = []
    for state in states:
        q = fk.q_from_state(state)
        current = {}
        for arm in ARMS:
            matrix = fk.frame_pose(q, mapping["end_effector_links"][arm]).copy()
            poses[arm].append(matrix)
            pos_spec = profile["state_encoding"]["position_mm"]
            quat_spec = profile["state_encoding"]["quaternion_xyzw"]
            jaw_index = mapping["order"].index(f"{arm}_gripper_finger")
            current[arm] = {
                "position_mm": [float(quantize(v, pos_spec)) for v in matrix[:3, 3] * 1000],
                "quaternion_xyzw": [float(quantize(v, quat_spec)) for v in pin.Quaternion(matrix[:3, :3]).coeffs()],
                "carriage_mm": float(quantize(state[jaw_index] * 1000, profile["actions"]["grip"])),
            }
        inputs.append(current)
    return {arm: np.array(values) for arm, values in poses.items()}, inputs


def within_limits(encoded):
    return all(errors[f"max_{key}"] <= cap for errors in encoded["errors_by_arm"].values()
               for key, cap in REVIEW_LIMITS.items())


def action_windows(poses, carriages, initial_states, profile, codec):
    start, end = 0, len(initial_states) - 1
    while start < end:
        knots = []
        chosen = None
        current = start
        for _ in range(MAX_STEPS):
            if current == end:
                break
            for stop in range(min(current + MAX_SEGMENT_TICKS, end), current, -1):
                sliced = {a: poses[a][start:stop + 1] for a in ARMS}
                jaws = {a: carriages[a][start:stop + 1] for a in ARMS}
                attempt = codec(sliced, knots + [stop - start], jaws, profile)
                if within_limits(attempt):
                    knots.append(stop - start)
                    current, chosen = stop, attempt
                    break
            else:
                raise ValueError(f"The control limits fail even at the native source rate for tick {current}")
        yield start, current, np.diff([0, *knots]).tolist(), chosen
        start = current


def source_image(cap, origin, timestamp, folder, local_frame):
    at = (origin + timestamp) * RATE
    index = round(at)
    if abs(at - index) > .01 or not cap.set(cv2.CAP_PROP_POS_FRAMES, index):
        raise ValueError(f"Video is not aligned to a frame at {timestamp}")
    ok, raw = cap.read()
    pts = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
    if not ok or abs(pts - origin - timestamp) > .001:
        raise ValueError(f"Source video PTS mismatch at {timestamp}")
    relative = f"images/real_act_{local_frame:05d}.jpg"
    image = cv2.resize(raw, (384, 216), interpolation=cv2.INTER_AREA)
    if not cv2.imwrite(str(folder / relative), image, [cv2.IMWRITE_JPEG_QUALITY, 86]):
        raise ValueError(f"Unable to write {relative}")
    return relative, pts


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("episode-dir", "source-manifest", "wmllm-root", "geometry-root"):
        p.add_argument("--" + arg, type=Path, required=True)
    args = p.parse_args()
    upstream = args.wmllm_root
    sys.path.insert(0, str(upstream / "tools/data"))
    from convert_fineart_actions import encode_segments, load_fk, validate_fineart_profile
    from fineart_action_protocol import serialize_response, validate_context
    from robot_profile import load_profile, profile_identity, quantize

    config = upstream / "configs/protocols/action/ee_delta_mm_deg_v3/fineart_trossen"
    lock = config / "geometry.lock.json"
    profile = load_profile(config / "action_profile_v1.json")
    fk, mapping = load_fk(args.geometry_root, lock)
    validate_fineart_profile(profile, mapping, fk)
    identity = profile_identity(profile)
    folder = args.episode_dir
    episode = json.loads((folder / "episode.json").read_text())
    manifest = json.loads(args.source_manifest.read_text())
    if (digest(args.source_manifest) != episode["source"]["source_manifest_sha256"]
            or manifest["source_episode"] != episode["episode"]):
        raise ValueError("Reference manifest does not belong to this episode")
    real = episode["real"]["object_interactions"][0]
    task = real["source_subtasks"][0]["text"]
    lo, hi = real["source_action_interval"]
    offset = episode["real"]["npz_offset_source_frame"]
    with np.load(folder / episode["trajectory_arrays"], allow_pickle=False) as archive:
        actions = archive["real_action"][lo - offset:hi - offset]
        times = archive["real_time_s"][lo - offset:hi - offset + 1]
        raw_states = archive["real_state"][lo - offset:hi - offset + 1]
    np.testing.assert_array_equal(actions, raw_states[1:])
    np.testing.assert_array_equal(raw_states[0], real["keyframes"][0]["proprio"])
    if actions.shape != (hi - lo, 14) or not np.allclose(np.diff(times), 1 / RATE, atol=2e-5, rtol=0):
        raise ValueError("Raw source trajectory is incomplete")
    poses, state = kinematics(raw_states, fk, mapping, profile, quantize)
    carriages = {arm: raw_states[:, mapping["order"].index(f"{arm}_gripper_finger")] * 1000 for arm in ARMS}
    video = manifest["source_camera_refs"]["cam_high"]
    cap = cv2.VideoCapture(video["path"])
    if not cap.isOpened():
        raise ValueError("Could not open the paired real video")
    records, audit = [], []
    git_revision = subprocess.check_output(["git", "-C", str(upstream), "rev-parse", "HEAD"], text=True).strip()
    try:
        for first, stop, ticks, encoded in action_windows(poses, carriages, state, profile, encode_segments):
            frame = lo + first
            if first == 0:
                observation = real["keyframes"][0]
                image, pts = observation["rgb"], observation["video_pts_s"]
            else:
                image, pts = source_image(cap, video["episode_pts_origin_s"], float(times[first]), folder, frame)
            user = {
                "task": task, "current_images": {"cam_high": "<image>"}, "state": state[first],
                "action_profile": identity,
            }
            # Only the reviewed start observation carries SLOW text. The remaining windows demonstrate action execution.
            response = {"progress": task, "steps": encoded["steps"]}
            validate_context(response, user, profile)
            if not 1 <= len(response["steps"]) <= MAX_STEPS:
                raise ValueError("Generated action count exceeds the window cap")
            control = serialize_response(response, profile)
            assistant = f"<think>{THINK}</think>\n{control}" if first == 0 else control
            sample_id = f"ep{episode['episode']}_f{frame:05d}_real_act"
            records.append({"sample_id": sample_id, "task_type": "slow_act" if first == 0 else "act",
                            "images": [image], "user": user, "assistant": assistant})
            audit.append({"sample_id": sample_id, "source_actions": [frame, lo + stop],
                          "source_step_ticks": ticks, "video_pts_s": pts,
                          "rgb_action_start_error_s": abs(pts - video["episode_pts_origin_s"] - float(times[first])),
                          "source_joint_state": raw_states[first].tolist(),
                          "errors_by_arm": encoded["errors_by_arm"]})
    finally:
        cap.release()

    if not audit or audit[0]["source_actions"][0] != lo or audit[-1]["source_actions"][1] != hi:
        raise ValueError("Controller windows did not cover the demonstration")
    if any(left["source_actions"][1] != right["source_actions"][0] for left, right in zip(audit, audit[1:])):
        raise ValueError("A source window is missing or duplicated")
    training_rows = [sft_record(row) for row in records]
    (folder / "real_act_windows.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in training_rows))
    (folder / "real_start_slow_act.json").write_text(json.dumps(training_rows[0], ensure_ascii=False, indent=2) + "\n")
    trace = {
        "schema": "fineart_recorded_act_windows_v1", "episode": episode["episode"],
        "source_manifest_sha256": episode["source"]["source_manifest_sha256"],
        "source_actions": [lo, hi], "action_protocol": profile["protocol_id"],
        "upstream_revision": git_revision, "geometry_lock_sha256": digest(lock),
        "profile_sha256": digest(config / "action_profile_v1.json"),
        "limits": REVIEW_LIMITS, "max_steps_per_window": MAX_STEPS,
        "label_origin": "recorded_real_joint_targets_transcoded_by_pinned_FK",
        "verification": {"action_protocol_validated": True, "offline_kinematic_reconstruction_validated": True,
                         "physical_execution_status": "unverified", "alignment_for_sim_labels_status": "unverified"},
        "windows": audit,
    }
    (folder / "real_act_windows_audit.json").write_text(json.dumps(trace, indent=2, allow_nan=False) + "\n")
    print(f"{len(records)} windows covering {hi-lo} recorded source controls", flush=True)


if __name__ == "__main__":
    main()
