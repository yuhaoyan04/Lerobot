#!/usr/bin/env python3
"""Join one audited FineART episode, its exact training rows, and four-view evidence."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

from export_fineart_guide_pilot import CAMERAS, extract_views, read_json, sha256

SCHEMA = "fineart_integrated_review_v1"
OUT_DIR = "36743_integrated"
CAMERA_LABELS = ("高位", "低位", "左腕", "右腕")
STAGE_NAMES = {"grasp": "抓取", "release": "释放"}
SNAPSHOTS = {
    "start": "共同起点",
    "nominal_end": "正常末态",
    "negative_end": "反事实末态，也是恢复输入",
    "recovery_end": "恢复末态",
    "nominal_placed": "正常续跑并回位",
    "recovery_placed": "恢复续跑并回位",
}
TURN_ROLES = ("ACT", "PREDICT 正常候选", "PREDICT 反事实候选", "RECOVER")


def read_lines(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()]


def user_state(row: dict) -> dict:
    return json.loads(row["messages"][1]["content"].rsplit("\n", 1)[1])


def real_views(batch, out, source, frames, times, by_frame):
    refs = source["source_camera_refs"]
    captures = {cam: cv2.VideoCapture(refs[cam]["path"]) for cam in CAMERAS}
    paths = {}
    try:
        for frame in sorted(frames):
            if frame in by_frame:
                paths[frame] = by_frame[frame]["images"]
            else:
                saved = extract_views(captures, refs, float(times[frame]), 30, frame, out)
                paths[frame] = [f"{out.name}/{saved[cam]}" for cam in CAMERAS]
            for file in paths[frame]:
                img = cv2.imread(str(batch / file))
                if img is None or img.shape != (360, 640, 3) or float(img.mean()) < 3.0:
                    raise ValueError(f"Unavailable, mis-sized or black observation {file}")
    finally:
        for cap in captures.values():
            cap.release()
    return paths


def pack_stage(group, index, turns, alternatives):
    points = {}
    for key, point in group["viewpoints"].items():
        measure = point["measurement"]
        points[key] = {
            "checkpoint_sha256": point["sha256"], "images": [point["images"][cam] for cam in CAMERAS],
            "robot_state": point["state"], "object_pos_cm": [round(x, 3) for x in point["pos_cm"]],
            "held_by": group["arm"] if measure["bilateral_contact"] else "none",
            "inside_bin_xy_extent": measure["inside_bin"], "supported_by_bin_floor": measure["floor_contact"],
        }
    training = [turns[index[name]] for name in ("act_sample", "nominal_sample", "negative_sample", "recovery_sample")]
    for row, snapshot in zip(training, ("start", "start", "start", "negative_end"), strict=True):
        if row["images"] != points[snapshot]["images"] or user_state(row)["state"] != points[snapshot]["robot_state"]:
            raise ValueError(f"Training row mismatches observed input at {snapshot}")
    branches = {}
    for name, branch in group["branches"].items():
        before = "negative_end" if name == "recovery" else "start"
        after = f"{name}_end"
        if branch["start_sha256"] != points[before]["checkpoint_sha256"] or branch["end_sha256"] != points[after]["checkpoint_sha256"]:
            raise ValueError(f"Invalid integration-state lineage at {name}")
        branches[name] = {
            "from": before, "to": after, "executed_ticks": branch["steps"], "stage_goal_met": branch["goal"]["passed"],
            "trace_keys": {key: branch[key] for key in ("controls_key", "qpos_key", "qvel_key", "end_state_key")},
        }
    continuation = {}
    for name, stages in group["follow_on"].items():
        final = f"{name}_placed"
        last = next(reversed(stages.values()))
        end = points[final]
        if (last["end_sha256"] != end["checkpoint_sha256"]
                or not all(clip["goal"]["passed"] for clip in stages.values())
                or not end["inside_bin_xy_extent"] or not end["supported_by_bin_floor"] or end["held_by"] != "none"):
            raise ValueError(f"Invalid return-to-home evidence for {name}")
        continuation[name] = {"stages": list(stages), "end_snapshot": final, "passed": True}
    wordings = alternatives[training[0]["sample_id"]]
    if any(alternatives[row["sample_id"]] != wordings for row in training):
        raise ValueError("Different paraphrases for the same fork")
    return {
        "stage": group["stage"], "fork_group_id": group["fork_group_id"], "object_name": index["object"],
        "active_arm": group["arm"], "parent_control_interval": group["parent_control_interval"],
        "intervention": group["intervention"], "goal_predicate": group["goal_predicate"],
        "goal_consecutive_ticks": group["goal_consecutive"],
        "snapshots": points, "branches": branches, "continuation": continuation,
        "training_turns": training, "wording_alternatives": wordings,
    }


def build_sample(batch, out, manifest_path):
    full_dir = batch.parent / "episodes/36743/full_episode"
    full_file = full_dir / "full_episode_sample.json"
    full = read_json(full_file)
    manifest = read_json(manifest_path)
    if full["source"]["source_manifest_sha256"] != sha256(manifest_path):
        raise ValueError("Source manifest differs from the complete trajectory")
    run = read_json(batch / "36743/sim_run.json")
    if full["episode"] != 36743 or run["episode"] != 36743 or manifest["source_episode"] != 36743:
        raise ValueError("Integrated review is defined for episode 36743")
    raw_path = full_dir / full["source_arrays"]
    trace_path = batch / "36743/sim_trace.npz"
    if run["trace_sha256"] != sha256(trace_path):
        raise ValueError("Simulation archive digest mismatch")
    group = full["split_group"]
    real_rows = [row for row in read_lines(batch / "sft_chat_real.jsonl") if row["split_group"] == group]
    sim_rows = {row["sample_id"]: row for row in read_lines(batch / "sft_chat_sim_preview.jsonl") if row["split_group"] == group}
    real_evidence = {tuple(record["source_interaction_interval"]): record for record in read_lines(batch / "world_state_records.jsonl")
                     if record["split_group"] == group and record["visual_domain"] == "real"}
    fast_by_id = {row["sample_id"]: row for row in real_rows}
    variants = {r["base_sample_id"]: r["variants"] for r in read_lines(batch / "language_variants.jsonl") if r["split_group"] == group}
    forks = {r["fork_group_id"]: r for r in read_lines(batch / "fork_groups.jsonl") if r["split_group"] == group}
    training_frames = {record["source_action_window"][0]: fast_by_id[record["sample_id"]] for record in real_evidence.values()}
    groups_by_span = {}
    for g in run["groups"]:
        stages = groups_by_span.setdefault(tuple(g["source_interaction_interval"]), [])
        stages.append(pack_stage(g, forks[g["fork_group_id"]], sim_rows, variants))

    indexed = []
    for segment in full["segments"]:
        start, end = segment["source_action_interval"]
        frame_choices = {"entry": max(start, full["first_observable_frame"]), "midpoint": (start + end) // 2, "exit": end}
        indexed.append((segment, frame_choices))
    frame_ids = {frame for _, choices in indexed for frame in choices.values()}
    (out / "images").mkdir(parents=True, exist_ok=True)
    with np.load(raw_path) as archive:
        times = archive["timestamps_s"]
        if len(times) != full["source_state_count"] or len(archive["actions_with_next_observation"]) != full["source_action_count_with_next_observation"]:
            raise ValueError("Complete true trajectory shape mismatch")
        frames = real_views(batch, out, manifest, frame_ids, times, training_frames)
    timeline = []
    for segment, frame_choices in indexed:
        span = tuple(segment["source_action_interval"])
        fast = None
        if record := real_evidence.get(span):
            row = fast_by_id[record["sample_id"]]
            if row["images"] != frames[frame_choices["entry"]]:
                raise ValueError("Real supervision and observation frame differ")
            fast = {"source_action_window": record["source_action_window"], "turn": row,
                    "wording_alternatives": variants[row["sample_id"]]}
        stages = groups_by_span.get(span, [])
        timeline.append({
            "segment_id": segment["id"], "role": segment["role"], "source_action_interval": list(span),
            "source_state_interval": segment["fact"]["state_rows"], "source_annotation": segment["source_annotation"],
            "real_observations": [
                {"role": role, "frame": i, "timestamp_s": float(times[i]), "images": frames[i]}
                for role, i in frame_choices.items()
            ],
            "legacy_window_count": len(segment["fact"]["act_window_ids"]), "fast": fast,
            "simulation_status": segment["simulation_review"]["status"], "simulation_stages": stages,
        })

    collected = {stage_turn["sample_id"] for segment in timeline for stage in segment["simulation_stages"] for stage_turn in stage["training_turns"]}
    if len(timeline) != 11 or sum(seg["fast"] is not None for seg in timeline) != len(real_rows) or collected != set(sim_rows):
        raise ValueError("Episode view discarded training rows")
    old = "../episodes/36743/full_episode"
    return {
        "schema_version": SCHEMA, "asset_root": "..", "episode": full["episode"], "split_group": group,
        "task": full["task"], "camera_order": list(CAMERAS),
        "source": {
            "dataset": full["source"]["dataset"], "source_manifest_sha256": full["source"]["source_manifest_sha256"],
            "source_fps": full["source_fps"], "source_state_count": full["source_state_count"],
            "source_action_count_with_next_observation": full["source_action_count_with_next_observation"],
            "first_observable_frame": full["first_observable_frame"],
            "real_trajectory": {
                "record_index": f"{old}/{full_file.name}", "trajectory_npz": f"{old}/{raw_path.name}", "trajectory_sha256": sha256(raw_path),
                "video_gif": f"{old}/{full['video']}", "legacy_act_jsonl": f"{old}/{full['act_training_projection']}",
                "legacy_act_count": full["verification"]["serialized_action_roundtrip_windows"],
                "terminal_action_policy": full["terminal_source_action"],
            },
            "adapted_simulation": {
                "scope": run["groups"][0]["scope"], "raw_real_replay_passed": False,
                "run_json": "36743/sim_run.json", "trace_npz": "36743/sim_trace.npz", "trace_sha256": run["trace_sha256"],
                "mujoco_version": run["mujoco_version"], "model_sha256": run["model_sha256"],
                "guide_revision": run["guide"], "physics_substeps_per_control_tick": run["substeps_per_30hz"],
            },
        },
        "timeline": timeline,
    }


def table_header(label):
    return [f"| {label} | " + " | ".join(CAMERA_LABELS) + " |", "| --- | --- | --- | --- | --- |"]


def frame_row(label, images):
    return f"| {label} | " + " | ".join(
        f"![{camera}](../{file})" for camera, file in zip(CAMERA_LABELS, images, strict=True)
    ) + " |"


def code(value, syntax="json"):
    payload = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)
    return ["```" + syntax, payload, "```", ""]


def conversation(row, title):
    context = user_state(row)
    output = row["messages"][2]["content"]
    short = None
    if output.startswith("<think>"):
        short, output = output.split("\n", 1)
        short = short.removeprefix("<think>").removesuffix("</think>")
    lines = [f"**{title}** · `{row['sample_id']}`", "",
             "模型收到四张对应画面与下列 `user.content` JSON。", "", *code(context)]
    if short:
        lines.extend(["原文诊断", "", f"> {short}", ""])
    lines.extend(["模型输出 JSON", "", *code(json.loads(output))])
    return lines


def stage_reading(stage, expanded):
    points = stage["snapshots"]
    lines = [
        f"##### {STAGE_NAMES[stage['stage']]} · {stage['object_name']}", "",
        f"分叉 `{stage['fork_group_id']}`。原适配轨迹控制区间 "
        f"`{stage['parent_control_interval']}`，使用 {stage['active_arm']} 臂。", "",
        *table_header("仿真时刻与用途"),
    ]
    for label, description in SNAPSHOTS.items():
        point = points[label]
        numeric = f"Z {point['object_pos_cm'][2]:.2f} cm，夹持 {point['held_by']}"
        if point["supported_by_bin_floor"]:
            numeric += "，框底支撑"
        lines.append(frame_row(f"{description}<br>{numeric}", point["images"]))
    lines.extend(["", "ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。", ""])
    act, nominal, negative, recover = stage["training_turns"]
    descriptions = {
        "wrong_lateral_offset": "先向错误横向偏移，再执行同样的闭爪和抬升。",
        "lift_with_open_jaws": "夹爪保持张开时直接抬升。",
        "tighten_then_withdraw": "后撤前闭紧夹爪，物体随夹爪一起抬离框底。",
    }
    lines.extend([descriptions[stage["intervention"]], ""])
    if expanded:
        lines.extend(conversation(act, "ACT 正常控制"))
        lines.extend([
            "**两条 PREDICT 的候选与实际监督答案**", "",
            "两条都读取上表共同起点、ACT 的同一本体状态和控制时间表。每条 PREDICT 额外收到一个 `candidate` 和物体坐标系 `object_frame`。"
            "下面展开候选的真实结果，完整聊天行保留在本页末尾。", "",
        ])
        for row, label in ((nominal, "正常候选"), (negative, "反事实候选")):
            lines.extend([label, "", *code({"candidate": user_state(row)["candidate"],
                                            "assistant_target": json.loads(row["messages"][2]["content"])})])
        lines.extend(conversation(recover, "RECOVER 从反事实末态恢复"))
    else:
        for row, title in zip(stage["training_turns"], TURN_ROLES, strict=True):
            lines.extend([f"`{row['sample_id']}` · {title}", "", *code(row["messages"][2]["content"], "text")])
    return lines


def render_doc(sample, schema_text):
    sections = sample["timeline"]
    acts = sum(section["fast"] is not None for section in sections)
    slows = sum(len(stage["training_turns"]) for section in sections for stage in section["simulation_stages"])
    source = sample["source"]
    lines = [
        "# FineART 36743 · 一条完整样本的格式与质量审核", "",
        f"这一条样本从真机开场读到回位与末尾，共 **{source['source_state_count']} 帧、"
        f"{source['source_action_count_with_next_observation']} 条有后继观测的真实动作**。"
        f"样本内嵌本批训练格式的 **{acts} 条 FAST、{slows} 条仿真对话**。"
        "原始连续轨迹、真实各段的四视角首中末帧、仿真正负与恢复的四视角证据共用同一个 episode 记录。", "",
        "沿本页时间轴即可审核。第一枚骰子展开了完整的模型输入和控制输出。其他物体在各自位置展开。"
        "完整的机器可读对象也嵌在本页末尾。", "",
        "**数据读取方式**。一条记录归档整个任务。模型每轮读取该段里的一个 `turn`，用 `images` 和 `messages` 渲染输入，"
        "用该轮 `assistant.content` 做监督。真实图像配真实示教标签，仿真图像配实际仿真执行标签。"
        "结果照片用于审核。失败末帧在 RECOVER 轮作为当前观测进入模型。", "",
        "[单条时间轴](#单条样本的时间轴) · [字段字典](#schema-与字段字典) · [完整单样本 JSON](sample.json)", "",
        f"[原始连续真机预览](../{source['real_trajectory']['video_gif']}) · "
        "[真机原动作重放审计](../../source_action_replay_alignment.json) · [返回批次总览](../README.md)", "",
        "## 从头到尾的 11 个区间", "",
        "| 区间 | 真实帧范围 | 原始任务标注 | 本次四视角监督 |", "| --- | --- | --- | --- |",
    ]
    role_labels = {"unlabeled_context": "开场上下文", "return_and_terminal_context": "回位与末尾",
                   "object_interaction": "物体交互"}
    for segment in sections:
        ann = segment["source_annotation"]
        label = ann["text"] if ann else "开场无人工子任务标注"
        sync = "FAST ＋ 抓取与释放分叉" if segment["simulation_stages"] else "真机 FAST" if segment["fast"] else "真实轨迹归档"
        start, end = segment["source_action_interval"]
        lines.append(f"| {segment['segment_id']} | `[{start}, {end})` | {label} | {sync} |")
    lines.extend(["", "## 单条样本的时间轴", ""])
    for segment in sections:
        start, end = segment["source_action_interval"]
        ann = segment["source_annotation"]
        detailed = segment["segment_id"] == "interval_01"
        role = role_labels[segment["role"]]
        label = ann["text"] if ann else "无子任务标注"
        lines.extend([f"### {segment['segment_id']} · {role}", "", f"{label}。真机动作范围 `[{start}, {end})`。", ""])
        if not detailed:
            lines.extend(["<details>", "<summary>展开本区间的多视角观察和实际输出</summary>", ""])
        lines.extend(["#### 真机观察与 FAST", "", *table_header("源帧与用途")])
        real_names = {"entry": "入口", "midpoint": "中间观察", "exit": "末态"}
        for frame in segment["real_observations"]:
            desc = real_names[frame["role"]] + ("，模型输入" if frame["role"] == "entry" and segment["fast"] else "，审核")
            lines.append(frame_row(f"{desc}<br>f{frame['frame']:05d} · {frame['timestamp_s']:.2f} s", frame["images"]))
        lines.append("")
        if fast := segment["fast"]:
            step_range = fast["source_action_window"]
            lines.extend([f"这条 FAST 监督 `[{step_range[0]}, {step_range[1]})` 的示教动作。"
                          "同一区间内的完整真实动作保存在原始轨迹中。", ""])
            if detailed:
                lines.extend(conversation(fast["turn"], "FAST 真机动作"))
            else:
                lines.extend([f"`{fast['turn']['sample_id']}` 的实际输出", "",
                              *code(json.loads(fast["turn"]["messages"][2]["content"]))])
        else:
            lines.extend(["该区间提供完整真实轨迹归档与多视角审核图。", ""])
        if segment["simulation_stages"]:
            lines.extend(["#### 同一次物体交互的仿真审核", "",
                          "仿真快照按物体交互对应真实源区间。以下两个分叉分别从原适配仿真轨迹对应的阶段断点起步。"
                          "阶段完成后的搬入与回位续跑使用已验收的仿真关节控制。", ""])
            for stage in segment["simulation_stages"]:
                lines.extend(stage_reading(stage, detailed))
        elif segment["role"] == "object_interaction":
            lines.extend(["此物体缺少经验证的仿真对应，保留真机动作和观察。", ""])
        if not detailed:
            lines.extend(["</details>", ""])
    lines.extend([schema_text.rstrip(), "", "## 完整机器可读对象", "",
                  "下面只有一个 episode JSON 对象。它保留原始聊天与图像路径字段，可直接核对模型所见内容。",
                  "", "<details>", "<summary>展开整条 JSON 样本与全部训练行</summary>", "",
                  *code(sample), "</details>", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--schema-doc", type=Path, required=True)
    args = parser.parse_args()
    batch = args.batch.resolve()
    out = batch / OUT_DIR
    sample = build_sample(batch, out, args.manifest)
    text = json.dumps(sample, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    (out / "sample.json").write_text(text)
    (out / "README.md").write_text(render_doc(sample, args.schema_doc.read_text()))
    print(out)


if __name__ == "__main__":
    main()
