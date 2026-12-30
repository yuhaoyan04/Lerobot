#!/usr/bin/env python3
"""Replay one FineART joint trajectory in the Trossen MuJoCo model.

This creates source/simulator video comparisons, event-cut pilot segments, and
one executed simulator branch. Scene object poses are reconstructed from
operator-specified cam_high pixels and a table-plane assumption; they are not
claimed to be measured FineART object states.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

import av
import mujoco
import numpy as np
import pyarrow.parquet as pq
from PIL import Image


WORLD_SHIFT_MJCF_TO_FINEART = np.array([0.019982, 0.4575, -0.039086])
FPS = 30.0
STEPS_PER_FRAME = 20
TABLE_TOP_MJCF_Z = 0.020
SEGMENT_RULES = {
    "minimum_run_frames": 3,
    "ee_speed_threshold_mm_s": 15.0,
    "gripper_speed_threshold_mm_s": 2.0,
    "max_active_segment_seconds": 0.4,
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def json_dump(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def find_episode(root: Path, episode_index: int) -> dict:
    for path in sorted((root / "meta/episodes").glob("*/*.parquet")):
        table = pq.read_table(path, filters=[("episode_index", "=", episode_index)])
        if table.num_rows:
            return table.slice(0, 1).to_pylist()[0]
    raise ValueError(f"episode_index {episode_index} not found in {root}/meta/episodes")


def find_revision(root: Path) -> str | None:
    path = root / ".cache/huggingface/download/meta/info.json.metadata"
    if not path.exists():
        return None
    rows = path.read_text().splitlines()
    return rows[0] if rows else None


def load_episode(root: Path, info: dict, episode: dict, start: int, frame_count: int):
    data_path = root / info["data_path"].format(
        chunk_index=episode["data/chunk_index"],
        file_index=episode["data/file_index"],
    )
    table = pq.read_table(
        data_path,
        filters=[("episode_index", "=", episode["episode_index"])],
        columns=[
            "frame_index", "timestamp", "observation.state", "action",
            "language_persistent", "language_events", "task_index",
        ],
    )
    if table.num_rows != episode["length"]:
        raise ValueError("Parquet episode length disagrees with episode metadata")
    indices = np.asarray(table["frame_index"].to_pylist(), dtype=np.int64)
    if not np.array_equal(indices, np.arange(len(indices))):
        raise ValueError("frame_index must be consecutive and start at zero")
    states = np.asarray(table["observation.state"].to_pylist(), dtype=np.float64)
    actions = np.asarray(table["action"].to_pylist(), dtype=np.float64)
    times = np.asarray(table["timestamp"].to_pylist(), dtype=np.float64)
    if states.shape != (len(indices), 14) or actions.shape != states.shape:
        raise ValueError("Expected 14-dimensional FineART states and actions")
    if not np.isfinite(states).all() or not np.isfinite(actions).all():
        raise ValueError("Non-finite state or action value")
    if np.any(np.diff(times) <= 0):
        raise ValueError("Timestamps must be strictly increasing")
    if start < 0 or frame_count < 1 or start + frame_count >= len(indices):
        raise ValueError("Requested action interval must have a following state frame")
    sl = slice(start, start + frame_count + 1)
    return {
        "data_path": data_path,
        "table": table,
        "states": states[sl],
        "actions": actions[start:start + frame_count],
        "times": times[sl],
        "rows": table.slice(start, frame_count + 1).to_pylist(),
    }


def urdf_fk_frames(urdf_path: Path, joint_values: dict[str, float]) -> dict[str, np.ndarray]:
    """Small deterministic URDF FK used for the nominal static camera ray."""

    def rotation(axis: np.ndarray, angle: float) -> np.ndarray:
        axis = np.asarray(axis, dtype=np.float64)
        axis /= np.linalg.norm(axis)
        x, y, z = axis
        skew = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]], dtype=np.float64)
        return np.eye(3) + math.sin(angle) * skew + (1 - math.cos(angle)) * (skew @ skew)

    root = ET.parse(urdf_path).getroot()
    poses = {"world": np.eye(4)}
    pending = list(root.findall("joint"))
    while pending:
        progressed = False
        for joint in pending[:]:
            parent = joint.find("parent").get("link")
            child = joint.find("child").get("link")
            if parent not in poses:
                continue
            origin = joint.find("origin")
            xyz = np.fromstring(origin.get("xyz", "0 0 0"), sep=" ") if origin is not None else np.zeros(3)
            rpy = np.fromstring(origin.get("rpy", "0 0 0"), sep=" ") if origin is not None else np.zeros(3)
            transform = np.eye(4)
            transform[:3, 3] = xyz
            transform[:3, :3] = rotation([0, 0, 1], rpy[2]) @ rotation([0, 1, 0], rpy[1]) @ rotation([1, 0, 0], rpy[0])
            motion = np.eye(4)
            if joint.get("type") != "fixed":
                axis_node = joint.find("axis")
                axis = np.fromstring(axis_node.get("xyz", "1 0 0"), sep=" ") if axis_node is not None else np.array([1., 0., 0.])
                value = joint_values[joint.get("name")]
                if joint.get("type") in ("revolute", "continuous"):
                    motion[:3, :3] = rotation(axis, value)
                elif joint.get("type") == "prismatic":
                    motion[:3, 3] = axis * value
                else:
                    raise ValueError(f"Unsupported URDF joint type {joint.get('type')}")
            poses[child] = poses[parent] @ transform @ motion
            pending.remove(joint)
            progressed = True
        if not progressed:
            raise ValueError("URDF joint tree has unresolved parents")
    return poses


def state_to_urdf_values(state: np.ndarray, mapping: dict) -> dict[str, float]:
    values = {
        mapping["mapping"][name]: float(state[index])
        for index, name in enumerate(mapping["order"])
    }
    for mirror, source in mapping["mirror_joints"].items():
        values[mirror] = values[source]
    return values


def pixel_on_plane_mjcf(pixel: tuple[int, int], state: np.ndarray, geometry_root: Path,
                        mapping: dict, plane_z_fineart: float) -> np.ndarray:
    camera = json.loads((geometry_root / "cameras/intrinsics.json").read_text())["cameras"]["cam_high"]
    frames = urdf_fk_frames(geometry_root / "trossen_dual_arm_SA.urdf", state_to_urdf_values(state, mapping))
    transform = frames[camera["urdf_frame"]]
    ray_camera = np.array([
        (pixel[0] - camera["cx"]) / camera["fx"],
        (pixel[1] - camera["cy"]) / camera["fy"],
        1.0,
    ])
    ray_world = transform[:3, :3] @ ray_camera
    distance = (plane_z_fineart - transform[2, 3]) / ray_world[2]
    if distance <= 0:
        raise ValueError("Pixel ray does not intersect the table in front of the camera")
    point_fineart = transform[:3, 3] + distance * ray_world
    return point_fineart - WORLD_SHIFT_MJCF_TO_FINEART


def build_model(scene_source: Path, assets_root: Path, geometry_root: Path, out_model: Path,
                object_pixel: tuple[int, int], bin_pixel: tuple[int, int], state: np.ndarray,
                object_half_size: float, bin_half_size: float, mapping: dict):
    model_source = scene_source.parent / "stationary_ai.xml"
    model_root = ET.parse(model_source).getroot()
    compiler = model_root.find("compiler")
    compiler.set("meshdir", str((assets_root / "meshes").resolve()))
    compiler.set("texturedir", str(assets_root.resolve()))
    intrinsics = json.loads((geometry_root / "cameras/intrinsics.json").read_text())["cameras"]
    image_height = json.loads((geometry_root / "cameras/intrinsics.json").read_text())["image_height"]
    for camera_name, camera_row in intrinsics.items():
        camera_node = next(c for c in model_root.iter("camera") if c.get("name") == camera_name)
        fovy = math.degrees(2 * math.atan(image_height / (2 * camera_row["fy"])))
        camera_node.set("fovy", f"{fovy:.6f}")
    out_model.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(model_root).write(out_model, encoding="utf-8", xml_declaration=True)

    scene_root = ET.parse(scene_source).getroot()
    include = scene_root.find("include")
    include.set("file", str(out_model.resolve()))
    cube = next(node for node in scene_root.iter("body") if node.get("name") == "cube")
    object_center_z = TABLE_TOP_MJCF_Z + object_half_size
    cube_xy = pixel_on_plane_mjcf(object_pixel, state, geometry_root, mapping,
                                  object_center_z + WORLD_SHIFT_MJCF_TO_FINEART[2])
    if not np.isclose(cube_xy[2], object_center_z, atol=1e-9, rtol=0):
        raise ValueError("Object ray intersection mixes FineART and MJCF height frames")
    cube.set("pos", f"{cube_xy[0]:.7f} {cube_xy[1]:.7f} {object_center_z:.7f}")
    cube_geom = next(node for node in cube.iter("geom") if node.get("name") == "cube_geom")
    cube_geom.set("size", f"{object_half_size} {object_half_size} {object_half_size}")
    cube_geom.set("rgba", "0.55 0.25 0.75 1")
    cube_geom.set("mass", "0.05")

    wall_h = 0.035
    bin_xy = pixel_on_plane_mjcf(bin_pixel, state, geometry_root, mapping,
                                 TABLE_TOP_MJCF_Z + wall_h + WORLD_SHIFT_MJCF_TO_FINEART[2])
    if not np.isclose(bin_xy[2], TABLE_TOP_MJCF_Z + wall_h, atol=1e-9, rtol=0):
        raise ValueError("Bin ray intersection mixes FineART and MJCF height frames")
    bin_body = ET.SubElement(scene_root.find("worldbody"), "body", {
        "name": "green_bin_reconstructed",
        "pos": f"{bin_xy[0]:.7f} {bin_xy[1]:.7f} {TABLE_TOP_MJCF_Z:.7f}",
    })
    wall = 0.005
    common = {"type": "box", "rgba": "0.05 0.70 0.35 1", "mass": "0"}
    ET.SubElement(bin_body, "geom", {**common, "name": "bin_floor", "size": f"{bin_half_size} {bin_half_size} 0.004", "pos": "0 0 0.004"})
    ET.SubElement(bin_body, "geom", {**common, "name": "bin_wall_xp", "size": f"{wall} {bin_half_size} {wall_h}", "pos": f"{bin_half_size} 0 {wall_h + 0.008}"})
    ET.SubElement(bin_body, "geom", {**common, "name": "bin_wall_xn", "size": f"{wall} {bin_half_size} {wall_h}", "pos": f"{-bin_half_size} 0 {wall_h + 0.008}"})
    ET.SubElement(bin_body, "geom", {**common, "name": "bin_wall_yp", "size": f"{bin_half_size} {wall} {wall_h}", "pos": f"0 {bin_half_size} {wall_h + 0.008}"})
    ET.SubElement(bin_body, "geom", {**common, "name": "bin_wall_yn", "size": f"{bin_half_size} {wall} {wall_h}", "pos": f"0 {-bin_half_size} {wall_h + 0.008}"})
    out_scene = out_model.parent / "fineart_pick_place_scene.xml"
    ET.ElementTree(scene_root).write(out_scene, encoding="utf-8", xml_declaration=True)
    return out_scene, {"object_pixel_cam_high": list(object_pixel), "object_center_m_mjcf": [float(cube_xy[0]), float(cube_xy[1]), object_center_z], "object_half_size_m": object_half_size,
                        "bin_pixel_cam_high": list(bin_pixel), "bin_center_m_mjcf": [float(bin_xy[0]), float(bin_xy[1]), TABLE_TOP_MJCF_Z], "bin_half_size_m": bin_half_size,
                        "state_type": "operator_pixel_ray_intersection_with_nominal_table_plane", "epistemic_status": "inferred",
                        "scene_alignment_version": "v2_correct_fineart_plane_height_sign",
                        "coordinate_rule": "point_fineart = point_mjcf + world_shift; plane_fineart_z = plane_mjcf_z + shift_z"}


def joint_id(model, name: str) -> int:
    result = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, name)
    if result < 0:
        raise ValueError(f"joint not found in MJCF: {name}")
    return result


def install_robot_state(model, data, state: np.ndarray) -> None:
    for arm, offset in (("left", 0), ("right", 7)):
        for j in range(6):
            jid = joint_id(model, f"follower_{arm}_joint_{j}")
            data.qpos[model.jnt_qposadr[jid]] = state[offset + j]
        for side in ("left", "right"):
            jid = joint_id(model, f"follower_{arm}_{side}_carriage_joint")
            data.qpos[model.jnt_qposadr[jid]] = state[offset + 6]


def read_robot_state(model, data) -> np.ndarray:
    state = np.zeros(14, dtype=np.float64)
    for arm, offset in (("left", 0), ("right", 7)):
        for j in range(6):
            jid = joint_id(model, f"follower_{arm}_joint_{j}")
            state[offset + j] = data.qpos[model.jnt_qposadr[jid]]
        jid = joint_id(model, f"follower_{arm}_right_carriage_joint")
        state[offset + 6] = data.qpos[model.jnt_qposadr[jid]]
    return state


def set_targets(model, data, target: np.ndarray, perturb: tuple[int, float] | None = None) -> None:
    for arm, offset in (("left", 0), ("right", 7)):
        for j in range(6):
            name = f"follower_{arm}_joint_{j}"
            aid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, name)
            value = float(target[offset + j])
            if perturb is not None and perturb[0] == offset + j:
                value += perturb[1]
            data.ctrl[aid] = np.clip(value, *model.actuator_ctrlrange[aid])
        aid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, f"follower_{arm}_gripper")
        data.ctrl[aid] = np.clip(float(target[offset + 6]), *model.actuator_ctrlrange[aid])


def qpos_range_check(model, state: np.ndarray) -> None:
    for arm, offset in (("left", 0), ("right", 7)):
        for j in range(6):
            jid = joint_id(model, f"follower_{arm}_joint_{j}")
            lo, hi = model.jnt_range[jid]
            if not lo - 1e-5 <= state[offset + j] <= hi + 1e-5:
                raise ValueError(f"source state outside MJCF range: {arm} joint {j}: {state[offset + j]}")
        jid = joint_id(model, f"follower_{arm}_right_carriage_joint")
        lo, hi = model.jnt_range[jid]
        if not lo - 1e-5 <= state[offset + 6] <= hi + 1e-5:
            raise ValueError(f"source gripper outside MJCF range: {arm}: {state[offset + 6]}")


def render_high(renderer, model, data) -> np.ndarray:
    renderer.update_scene(data, camera="cam_high")
    return renderer.render().copy()


def encode_video(path: Path, frames, width: int, height: int, fps: int = 30) -> None:
    output = av.open(str(path), mode="w")
    stream = output.add_stream("mpeg4", rate=fps)
    stream.width = width
    stream.height = height
    stream.pix_fmt = "yuv420p"
    stream.options = {"qscale": "3"}
    try:
        for image in frames:
            frame = av.VideoFrame.from_ndarray(np.ascontiguousarray(image), format="rgb24")
            for packet in stream.encode(frame):
                output.mux(packet)
        for packet in stream.encode(None):
            output.mux(packet)
    finally:
        output.close()


def decode_frames(path: Path, targets: np.ndarray, origin: float, fps: float):
    with av.open(str(path)) as container:
        stream = container.streams.video[0]
        stream.codec_context.thread_count = 1
        first_target = float(origin + targets[0])
        container.seek(max(0, int(first_target / float(stream.time_base))), stream=stream, backward=True)
        decoded = iter(container.decode(stream))
        previous = None
        following = next(decoded, None)
        for timestamp in targets:
            target = float(origin + timestamp)
            while following is not None and following.time is not None and following.time < target:
                previous, following = following, next(decoded, None)
            candidates = [frame for frame in (previous, following) if frame is not None and frame.time is not None]
            if not candidates:
                raise ValueError(f"No video frame available near PTS {target}")
            frame = min(candidates, key=lambda item: abs(item.time - target))
            error = abs(frame.time - target)
            if error > 0.51 / fps:
                raise ValueError(f"Video/state timestamp mismatch: {error:.6f}s at target {target:.6f}")
            yield frame.to_ndarray(format="rgb24"), float(frame.time), float(error)


def segment_candidates(times: np.ndarray, poses: dict[str, np.ndarray], states: np.ndarray,
                       subtask_times: list[float]) -> list[tuple[int, dict]]:
    # Reuse the event cutter already used by FineART's event-sampled pipeline.
    import sys
    repo_root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(repo_root / "tools/data"))
    from build_fineart_event_manifest import decision_windows
    carriages = {arm: states[:, index] * 1000.0 for arm, index in (("left", 6), ("right", 13))}
    return list(decision_windows(times, poses, carriages, subtask_times, FPS))


def partition_slow_segments(times: np.ndarray, states: np.ndarray, decisions: list[tuple[int, dict]],
                            subtask_times: list[float], object_distances: np.ndarray,
                            gripper_event_mm: float = 2.0, minimum_gap_frames: int = 20,
                            maximum_segment_frames: int = 90) -> list[dict]:
    """Turn overlapping FAST-style proposals into a sparse SLOW review partition."""
    action_count = len(states) - 1
    candidates: dict[int, set[str]] = {0: {"episode_start"}, action_count: {"episode_end"}}

    def add(frame: int, reason: str) -> None:
        frame = int(np.clip(frame, 0, action_count))
        candidates.setdefault(frame, set()).add(reason)

    for timestamp in subtask_times:
        add(int(np.searchsorted(times, timestamp)), "subtask_boundary")

    # Preserve only semantic or phase-level events from the dense action cutter.
    strong_tokens = ("grip_open", "grip_close", "subtask_boundary", "move_start", "pause")
    for start, decision in decisions:
        for reason in decision["start_reasons"]:
            if any(token in reason for token in strong_tokens):
                add(start, reason)
        for knot, reasons in zip(decision["knots"], decision["end_reasons"], strict=True):
            for reason in reasons:
                if any(token in reason for token in strong_tokens):
                    add(start + int(knot), reason)

    # The object pose is inferred from one calibrated camera pixel and a table-plane assumption.
    near = np.flatnonzero(object_distances <= 0.15)
    if len(near):
        add(int(near[0]), "object_approach_candidate")
        closest = int(np.argmin(object_distances))
        add(closest, "closest_object_approach_candidate")
        retreat = next((int(k) for k in range(closest + 1, len(object_distances))
                        if object_distances[k] >= object_distances[closest] + 0.05), None)
        if retreat is not None:
            add(retreat, "object_retreat_candidate")

    # A recorded gripper transition is a stronger cut than small wrist/position changes.
    for channel, arm in ((6, "left"), (13, "right")):
        delta_mm = np.diff(states[:, channel]) * 1000.0
        direction = np.where(np.abs(delta_mm) >= gripper_event_mm, np.sign(delta_mm), 0)
        if len(direction):
            edges = np.r_[0, np.flatnonzero(direction[1:] != direction[:-1]) + 1, len(direction)]
            for start, end in zip(edges[:-1], edges[1:], strict=True):
                value = direction[start]
                if value and end - start >= 3:
                    add(int(start), f"{arm}_grip_{'open' if value > 0 else 'close'}")

    critical = {frame for frame, reasons in candidates.items()
                if any(token in reason for reason in reasons
                       for token in ("episode_", "subtask_", "grip_", "object_", "closest_object"))}
    selected = sorted(critical | {0, action_count})
    soft = sorted(frame for frame, reasons in candidates.items()
                  if frame not in critical and any("move_start" in reason or "pause" in reason for reason in reasons))
    for frame in soft:
        if min(abs(frame - existing) for existing in selected) >= minimum_gap_frames:
            selected.append(frame)
    selected = sorted(set(selected))
    # Bound long holds without converting every short velocity fluctuation into a decision point.
    expanded = [selected[0]]
    for end in selected[1:]:
        while end - expanded[-1] > maximum_segment_frames:
            expanded.append(expanded[-1] + maximum_segment_frames)
        expanded.append(end)
    result = []
    for start, end in zip(expanded[:-1], expanded[1:], strict=True):
        start_reasons = sorted(candidates.get(start, {"maximum_duration_boundary"}))
        end_reasons = sorted(candidates.get(end, {"maximum_duration_boundary"}))
        result.append({"start": start, "end": end,
                       "start_reasons": start_reasons, "end_reasons": end_reasons})
    return result


def summarize(values: np.ndarray) -> dict:
    absolute = np.abs(values)
    return {
        "mae": float(absolute.mean()),
        "rmse": float(np.sqrt(np.mean(values ** 2))),
        "p95_abs": float(np.quantile(absolute, 0.95)),
        "max_abs": float(absolute.max()),
    }


def apply_contact_profile(model, profile: dict) -> None:
    """Apply explicitly inferred contact parameters; never alter action targets."""
    mass = float(profile['object_mass_kg'])
    table_friction = float(profile['object_table_sliding_friction'])
    finger_friction = float(profile['finger_sliding_friction'])
    condim = int(profile['finger_contact_dimension'])
    if not all(np.isfinite(v) and v > 0 for v in (mass, table_friction, finger_friction)):
        raise ValueError('Contact parameters must be finite and positive')
    if condim not in (1, 3, 4, 6):
        raise ValueError('Unsupported contact dimension')
    cube = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, 'cube')
    model.body_inertia[cube] *= mass / model.body_mass[cube]
    model.body_mass[cube] = mass
    for index in range(model.ngeom):
        name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, index) or ''
        if name in ('cube_geom', 'tabletop'):
            model.geom_friction[index, 0] = table_friction
        elif 'gripper_' in name:
            model.geom_friction[index, 0] = finger_friction
            model.geom_condim[index] = condim
    mujoco.mj_setConst(model, mujoco.MjData(model))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-root", type=Path, required=True)
    parser.add_argument("--episode", type=int, required=True)
    parser.add_argument("--start-frame", type=int, required=True)
    parser.add_argument("--frames", type=int, required=True, help="Number of actions; includes one extra terminal observation frame")
    parser.add_argument("--assets-root", type=Path, required=True, help="Trossen Stationary AI asset directory")
    parser.add_argument("--geometry-root", type=Path, required=True, help="FineART URDF, mapping, and camera calibration directory")
    parser.add_argument("--out", type=Path, required=True, help="New/empty derived output directory")
    parser.add_argument("--object-pixel", nargs=2, type=int, default=(345, 269), metavar=("U", "V"))
    parser.add_argument("--bin-pixel", nargs=2, type=int, default=(330, 153), metavar=("U", "V"))
    parser.add_argument("--object-half-size-m", type=float, default=0.04)
    parser.add_argument("--bin-half-size-m", type=float, default=0.09)
    parser.add_argument("--scene-physics-config", type=Path, help="Explicitly inferred contact profile; original recorded actions stay unchanged")
    parser.add_argument("--branch-joint-index", type=int, default=None, help="FineART joint index; default is the closest-to-object arm shoulder pan")
    parser.add_argument("--branch-delta-rad", type=float, default=0.20)
    parser.add_argument("--branch-horizon-frames", type=int, default=30)
    args = parser.parse_args()

    root = args.dataset_root.resolve()
    assets_root = args.assets_root.resolve()
    geometry_root = args.geometry_root.resolve()
    out = args.out.resolve()
    if out.exists() and any(out.iterdir()):
        raise ValueError(f"Output directory must be new or empty: {out}")
    out.mkdir(parents=True, exist_ok=True)
    episode = find_episode(root, args.episode)
    info = json.loads((root / "meta/info.json").read_text())
    loaded = load_episode(root, info, episode, args.start_frame, args.frames)
    states, actions, times, rows = loaded["states"], loaded["actions"], loaded["times"], loaded["rows"]
    if abs(float(np.median(np.diff(times))) - 1 / FPS) > 0.002:
        raise ValueError("Pilot clip is not close to the expected 30 Hz cadence")
    if not np.allclose(actions, states[1:], atol=1e-6, rtol=0):
        raise ValueError("Selected FineART action rows do not equal the next state rows")
    mapping = json.loads((geometry_root / "joint_mapping.json").read_text())
    source_scene = assets_root / "stationary_ai/scene_stationary_ai_pick_place.xml"
    model_dir = out / "model"
    scene_path, scene_estimate = build_model(
        source_scene, assets_root, geometry_root,
        model_dir / "stationary_ai_fineart.xml", tuple(args.object_pixel), tuple(args.bin_pixel), states[0],
        args.object_half_size_m, args.bin_half_size_m, mapping,
    )
    model = mujoco.MjModel.from_xml_path(str(scene_path))
    model.opt.timestep = 1.0 / (FPS * STEPS_PER_FRAME)
    if args.scene_physics_config is not None:
        contact_profile = json.loads(args.scene_physics_config.read_text())
        apply_contact_profile(model, contact_profile)
        # Persist the actual masses, inertias and contact settings used at runtime.
        mujoco.mj_saveLastXML(str(scene_path), model)
        scene_estimate['contact_profile'] = contact_profile
        scene_estimate['contact_profile_sha256'] = sha256(args.scene_physics_config)
    # XML export rounds floats; retain an exact compiled model for contact replay.
    mujoco.mj_saveModel(model, str(model_dir / 'fineart_pick_place_scene.mjb'), None)
    data = mujoco.MjData(model)
    install_robot_state(model, data, states[0])
    for state in states:
        qpos_range_check(model, state)

    # Position the source scene's free body using the image-derived estimate.
    cube_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")
    cube_joint_id = int(model.body_jntadr[cube_id])
    cube_qpos = int(model.jnt_qposadr[cube_joint_id])
    object_xy = np.asarray(scene_estimate["object_center_m_mjcf"][:2])
    data.qpos[cube_qpos:cube_qpos + 7] = [object_xy[0], object_xy[1], scene_estimate["object_center_m_mjcf"][2], 1, 0, 0, 0]
    data.qvel[:] = 0
    set_targets(model, data, states[0])
    mujoco.mj_forward(model, data)
    initial_qpos = data.qpos.copy()
    renderer = mujoco.Renderer(model, height=360, width=640)

    # FK pose stream for deterministic candidate cuts.
    poses = {"left": [], "right": []}
    pose_data = mujoco.MjData(model)
    for state in states:
        pose_data.qpos[:] = data.qpos
        install_robot_state(model, pose_data, state)
        mujoco.mj_forward(model, pose_data)
        for arm in poses:
            sid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_SITE, f"follower_{arm}_ee_site")
            transform = np.eye(4)
            transform[:3, :3] = pose_data.site_xmat[sid].reshape(3, 3)
            transform[:3, 3] = pose_data.site_xpos[sid]
            poses[arm].append(transform)
    poses = {arm: np.asarray(value) for arm, value in poses.items()}
    object_xyz = np.asarray(scene_estimate["object_center_m_mjcf"], dtype=np.float64)
    approach_distances = {
        arm: np.linalg.norm(poses[arm][:, :3, 3] - object_xyz[None, :], axis=1)
        for arm in poses
    }
    branch_arm = min(approach_distances, key=lambda arm: float(approach_distances[arm].min()))
    closest_object_rel = int(np.argmin(approach_distances[branch_arm]))
    fork_rel = max(1, min(args.frames - 1, closest_object_rel - 5))
    perturb_index = args.branch_joint_index
    if perturb_index is None:
        perturb_index = 0 if branch_arm == "left" else 7
    timeline = rows[0]["language_persistent"] or []
    subtask_times = [float(item["timestamp"]) for item in timeline
                     if item.get("style") == "subtask" and item.get("content")
                     and times[0] <= float(item["timestamp"]) <= times[-1]]
    decisions = segment_candidates(times, poses, states, subtask_times)
    slow_segments = partition_slow_segments(
        times, states, decisions, subtask_times, approach_distances[branch_arm]
    )
    boundary_offsets = sorted({0, len(actions), *(segment["start"] for segment in slow_segments),
                               *(segment["end"] for segment in slow_segments)})

    video_key = "observation.images.cam_high"
    video_path = root / info["video_path"].format(
        video_key=video_key,
        chunk_index=episode[f"videos/{video_key}/chunk_index"],
        file_index=episode[f"videos/{video_key}/file_index"],
    )
    video_origin = float(episode[f"videos/{video_key}/from_timestamp"])
    source_frames = list(decode_frames(video_path, times, video_origin, FPS))
    if len(source_frames) != len(states):
        raise ValueError("Decoded video frame count differs from selected state frames")
    source_rgb = [x[0] for x in source_frames]

    key_dir = out / "keyframes"
    key_dir.mkdir(parents=True, exist_ok=True)
    sim_rgb: list[np.ndarray] = []
    rows_metrics = []
    fork_state_spec = mujoco.mjtState.mjSTATE_INTEGRATION
    fork_state = np.empty(mujoco.mj_stateSize(model, fork_state_spec), dtype=np.float64)
    fork_state_saved = False
    for first in boundary_offsets:
        Image.fromarray(source_rgb[first]).save(key_dir / f"source_f{args.start_frame + first:06d}_cam_high.jpg", quality=92)

    renderer.update_scene(data, camera="cam_high")
    sim_image = renderer.render().copy()
    sim_rgb.append(sim_image)
    if 0 in boundary_offsets:
        Image.fromarray(sim_image).save(key_dir / f"sim_f{args.start_frame:06d}_cam_high.jpg", quality=92)
    for rel, target in enumerate(actions):
        set_targets(model, data, target)
        for _ in range(STEPS_PER_FRAME):
            mujoco.mj_step(model, data)
        actual = read_robot_state(model, data)
        error = actual - states[rel + 1]
        rows_metrics.append({"frame_index": args.start_frame + rel + 1,
                             "timestamp": float(times[rel + 1]),
                             "target_state": states[rel + 1].tolist(),
                             "simulated_state": actual.tolist(),
                             "error": error.tolist(),
                             "simulated_object_position_m_mjcf": data.qpos[cube_qpos:cube_qpos + 3].tolist(),
                             "contact_count": int(data.ncon)})
        sim_image = render_high(renderer, model, data)
        sim_rgb.append(sim_image)
        if rel + 1 in boundary_offsets:
            Image.fromarray(source_rgb[rel + 1]).save(key_dir / f"source_f{args.start_frame + rel + 1:06d}_cam_high.jpg", quality=92)
            Image.fromarray(sim_image).save(key_dir / f"sim_f{args.start_frame + rel + 1:06d}_cam_high.jpg", quality=92)
        if rel + 1 == fork_rel:
            mujoco.mj_getState(model, data, fork_state, fork_state_spec)
            fork_state_saved = True

    renderer.close()
    generated_video_dir = out / "videos"
    generated_video_dir.mkdir(parents=True, exist_ok=True)
    encode_video(generated_video_dir / "source_cam_high.mp4", source_rgb, 640, 360)
    encode_video(generated_video_dir / "replay_cam_high.mp4", sim_rgb, 640, 360)
    def compare_frames():
        for real, sim in zip(source_rgb, sim_rgb, strict=True):
            # Label-free paired views: left is real camera, right is the simulator render.
            yield np.concatenate([real, sim], axis=1)
    encode_video(generated_video_dir / "real_vs_replay_cam_high.mp4", compare_frames(), 1280, 360)

    # Kinematic rendering isolates camera/scene appearance from servo tracking.
    kinematic_data = mujoco.MjData(model)
    kinematic_renderer = mujoco.Renderer(model, height=360, width=640)
    kinematic_frames = []
    for state in states:
        kinematic_data.qpos[:] = initial_qpos
        kinematic_data.qvel[:] = 0
        install_robot_state(model, kinematic_data, state)
        mujoco.mj_forward(model, kinematic_data)
        kinematic_frames.append(render_high(kinematic_renderer, model, kinematic_data))
    kinematic_renderer.close()
    encode_video(generated_video_dir / "kinematic_replay_cam_high.mp4", kinematic_frames, 640, 360)
    def compare_kinematic_frames():
        for real, sim in zip(source_rgb, kinematic_frames, strict=True):
            yield np.concatenate([real, sim], axis=1)
    encode_video(generated_video_dir / "real_vs_kinematic_cam_high.mp4", compare_kinematic_frames(), 1280, 360)

    errors = np.asarray([row["error"] for row in rows_metrics], dtype=np.float64)
    metric_rows = []
    for real, sim in zip(source_rgb, sim_rgb, strict=True):
        delta = real.astype(np.float32) - sim.astype(np.float32)
        mae = float(np.abs(delta).mean())
        mse = float(np.mean(delta ** 2))
        metric_rows.append({"mae_rgb_0_255": mae,
                            "psnr_db": float("inf") if mse == 0 else float(10 * np.log10((255 ** 2) / mse))})
    kinematic_metrics = []
    for real, sim in zip(source_rgb, kinematic_frames, strict=True):
        delta = real.astype(np.float32) - sim.astype(np.float32)
        mse = float(np.mean(delta ** 2))
        kinematic_metrics.append({"mae_rgb_0_255": float(np.abs(delta).mean()),
                                  "psnr_db": float("inf") if mse == 0 else float(10 * np.log10((255 ** 2) / mse))})

    # The branch copies the complete physics state at a shared-prefix checkpoint.
    if not fork_state_saved:
        raise RuntimeError("The selected branch fork frame was not reached")
    branch_data = mujoco.MjData(model)
    mujoco.mj_setState(model, branch_data, fork_state, fork_state_spec)
    mujoco.mj_forward(model, branch_data)
    branch_frames = [render_high(renderer := mujoco.Renderer(model, height=360, width=640), model, branch_data)]
    baseline_terminal = read_robot_state(model, data)
    baseline_object_terminal = data.qpos[cube_qpos:cube_qpos + 3].copy()
    branch_records = []
    if not 0 <= perturb_index < 14:
        raise ValueError("branch-joint-index must be in [0, 13]")
    for rel in range(fork_rel, len(actions)):
        perturb = (perturb_index, args.branch_delta_rad) if rel < fork_rel + args.branch_horizon_frames else None
        set_targets(model, branch_data, actions[rel], perturb)
        for _ in range(STEPS_PER_FRAME):
            mujoco.mj_step(model, branch_data)
        branch_state = read_robot_state(model, branch_data)
        branch_records.append({"frame_index": args.start_frame + rel + 1,
                               "timestamp": float(times[rel + 1]),
                               "simulated_state": branch_state.tolist(),
                               "baseline_target": states[rel + 1].tolist(),
                               "delta_from_baseline_target": (branch_state - states[rel + 1]).tolist(),
                               "simulated_object_position_m_mjcf": branch_data.qpos[cube_qpos:cube_qpos + 3].tolist(),
                               "contact_count": int(branch_data.ncon)})
        branch_frames.append(render_high(renderer, model, branch_data))
    renderer.close()
    encode_video(generated_video_dir / "sim_counterfactual_branch.mp4", branch_frames, 640, 360)

    segments_path = out / "slow_segments.jsonl"
    with segments_path.open("w") as sink:
        for decision in slow_segments:
            start_offset = int(decision["start"])
            final_end = int(decision["end"])
            segment_start_time = float(times[start_offset])
            segment_end_time = float(times[final_end])
            subtask_events = [item for item in timeline
                              if item.get("style") == "subtask" and item.get("content")
                              and float(item["timestamp"]) <= segment_end_time]
            active_subtask = next((item for item in reversed(subtask_events)
                                   if float(item["timestamp"]) <= segment_start_time), None)
            segment_timeline = []
            if active_subtask is not None:
                segment_timeline.append({**active_subtask, "temporal_role": "active_at_segment_start"})
            segment_timeline.extend(
                {**item, "temporal_role": "event_within_segment"}
                for item in subtask_events
                if segment_start_time < float(item["timestamp"]) < segment_end_time
            )
            segment = {
                "schema_version": "fineart_slow_segment_pilot_v0.1",
                "segment_id": f"ep{args.episode:05d}_f{args.start_frame + start_offset:06d}",
                "source_dataset": "lerobot/FineART",
                "source_episode": args.episode,
                "task": episode["tasks"][0],
                "subtask_timeline": segment_timeline,
                "subtask_timeline_scope": "active_at_start_plus_events_within_segment_future_events_excluded",
                "source_frame_start": args.start_frame + start_offset,
                "source_frame_end_exclusive": args.start_frame + final_end,
                "timestamp_start_s": segment_start_time,
                "timestamp_end_s": segment_end_time,
                "candidate_start_reasons": decision["start_reasons"],
                "candidate_end_reasons": decision["end_reasons"],
                "cut_source": {"type": "derived_from_joint_fk_and_event_timeline", "rules": SEGMENT_RULES},
                "before": {
                    "image_path": f"keyframes/source_f{args.start_frame + start_offset:06d}_cam_high.jpg",
                    "state": states[start_offset].tolist(),
                    "epistemic_status": "observed_source",
                },
                "action": {
                    "frame_start": args.start_frame + start_offset,
                    "frame_end_exclusive": args.start_frame + final_end,
                    "values": actions[start_offset:final_end].tolist(),
                    "semantics": "FineART joint-position target sequence; action[t] equals next observation.state in this episode",
                    "epistemic_status": "recorded_source_action",
                },
                "after": {
                    "image_path": f"keyframes/source_f{args.start_frame + final_end:06d}_cam_high.jpg",
                    "state": states[final_end].tolist(),
                    "epistemic_status": "observed_source",
                },
                "simulator_replay": {
                    "image_path": f"keyframes/sim_f{args.start_frame + final_end:06d}_cam_high.jpg",
                    "state": rows_metrics[final_end - 1]["simulated_state"] if final_end > 0 else states[0].tolist(),
                    "epistemic_status": "simulator_observed",
                    "scene_initialization": "object/bin estimated by cam_high pixel ray on nominal table plane",
                },
                "slow_annotation": None,
                "annotation_status": "candidate_cut_no_expert_label",
            }
            sink.write(json.dumps(segment, ensure_ascii=False, allow_nan=False) + "\n")

    (out / "action_window_proposals.jsonl").write_text("".join(
        json.dumps({"start_offset": start, **decision}, allow_nan=False) + "\n"
        for start, decision in decisions
    ))

    (out / "replay_states.jsonl").write_text("".join(json.dumps(row, allow_nan=False) + "\n" for row in rows_metrics))
    (out / "branch_states.jsonl").write_text("".join(json.dumps(row, allow_nan=False) + "\n" for row in branch_records))
    source_hashes = {"parquet_sha256": sha256(loaded["data_path"]), "cam_high_video_sha256": sha256(video_path)}
    action_error = errors
    episode_metadata = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "schema_version": "fineart_simulator_replay_pilot_v0.1",
        "source_dataset_revision": find_revision(root),
        "source_dataset_root": str(root),
        "source_episode": args.episode,
        "source_task": episode["tasks"][0],
        "source_frame_range_inclusive": [args.start_frame, args.start_frame + args.frames],
        "source_timestamp_range_s": [float(times[0]), float(times[-1])],
        "source_files": {"parquet": str(loaded["data_path"]), "video": str(video_path), **source_hashes},
        "mujoco_version": mujoco.__version__,
        "trossen_model_commit": "77aba5d32654f17945f139e63310e7a3ac2cd4ab",
        "trossen_model_source": "https://github.com/TrossenRobotics/trossen_arm_mujoco",
        "geometry_lock": str(Path(__file__).resolve().parents[2] / "configs/nanoastra_baseline/fineart_geometry.lock.json"),
        "world_shift_mjcf_to_fineart_m": WORLD_SHIFT_MJCF_TO_FINEART.tolist(),
        "camera_fovy_calibrated_from_nominal_intrinsics": True,
        "scene_initialization": scene_estimate,
        "action_playback": {"fps": FPS, "physics_steps_per_frame": STEPS_PER_FRAME,
                             "controller": "upstream Trossen position actuators; gains are not calibrated to recorded hardware"},
        "state_tracking_error": {
            "all_joints_rad_or_m": summarize(action_error),
            "arm_joint_angles_rad": summarize(errors[:, [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12]]),
            "gripper_carriage_m": summarize(errors[:, [6, 13]]),
            "per_frame": "replay_states.jsonl",
        },
        "image_comparison": {
            "cam_high_frames": len(metric_rows),
            "mean_rgb_mae_0_255": float(np.mean([item["mae_rgb_0_255"] for item in metric_rows])),
            "mean_psnr_db": float(np.mean([item["psnr_db"] for item in metric_rows if math.isfinite(item["psnr_db"])])),
            "kinematic_mean_rgb_mae_0_255": float(np.mean([item["mae_rgb_0_255"] for item in kinematic_metrics])),
            "kinematic_mean_psnr_db": float(np.mean([item["psnr_db"] for item in kinematic_metrics if math.isfinite(item["psnr_db"])])),
            "warning": "pixel metrics are diagnostic only: lighting, background, object geometry, and scene reconstruction differ; inspect the paired video",
            "paired_video": "videos/real_vs_replay_cam_high.mp4",
            "kinematic_paired_video": "videos/real_vs_kinematic_cam_high.mp4",
        },
        "segmentation": {"non_overlapping_slow_segment_count": len(slow_segments),
                         "overlapping_action_window_proposal_count": len(decisions),
                         "keyframe_count": len(boundary_offsets), "output": "slow_segments.jsonl",
                         "proposal_windows_output": "action_window_proposals.jsonl",
                         "rules": SEGMENT_RULES},
        "counterfactual_branch": {
            "status": "executed_in_simulator_from_shared_prefix",
            "fork_frame_after_prefix": args.start_frame + fork_rel,
            "fork_rule": "five frames before nearest recorded end-effector approach to the pixel-reconstructed object",
            "closest_arm": branch_arm,
            "closest_approach_frame": args.start_frame + closest_object_rel,
            "changed_joint_fineart_index": perturb_index,
            "delta_rad": args.branch_delta_rad,
            "horizon_frames": args.branch_horizon_frames,
            "max_joint_divergence_rad_or_m": float(max(np.abs(row["delta_from_baseline_target"]).max() for row in branch_records)),
            "final_joint_difference_from_baseline": (read_robot_state(model, branch_data) - baseline_terminal).tolist(),
            "baseline_object_initial_m_mjcf": initial_qpos[cube_qpos:cube_qpos + 3].tolist(),
            "baseline_object_terminal_m_mjcf": baseline_object_terminal.tolist(),
            "branch_object_terminal_m_mjcf": branch_data.qpos[cube_qpos:cube_qpos + 3].tolist(),
            "baseline_object_displacement_m": float(np.linalg.norm(baseline_object_terminal - initial_qpos[cube_qpos:cube_qpos + 3])),
            "branch_object_displacement_m": float(np.linalg.norm(branch_data.qpos[cube_qpos:cube_qpos + 3] - initial_qpos[cube_qpos:cube_qpos + 3])),
            "baseline_max_contact_count": int(max(row["contact_count"] for row in rows_metrics)),
            "branch_max_contact_count": int(max(row["contact_count"] for row in branch_records)),
            "video": "videos/sim_counterfactual_branch.mp4",
            "ground_truth_scope": "simulator_observed under an image-reconstructed approximate scene, not a real FineART counterfactual",
        },
        "generated_artifacts": ["videos/source_cam_high.mp4", "videos/replay_cam_high.mp4",
                                "videos/kinematic_replay_cam_high.mp4", "videos/real_vs_replay_cam_high.mp4",
                                "videos/real_vs_kinematic_cam_high.mp4", "videos/sim_counterfactual_branch.mp4",
                                "replay_states.jsonl", "branch_states.jsonl", "slow_segments.jsonl",
                                "action_window_proposals.jsonl", "keyframes/"],
    }
    json_dump(out / "metrics.json", episode_metadata)
    print(json.dumps({"output": str(out), "frames": args.frames, "segments": len(slow_segments),
                      "action_window_proposals": len(decisions),
                      "keyframes": len(boundary_offsets), "tracking": episode_metadata["state_tracking_error"],
                      "mean_image_mae": episode_metadata["image_comparison"]["mean_rgb_mae_0_255"]}, indent=2))


if __name__ == "__main__":
    main()
