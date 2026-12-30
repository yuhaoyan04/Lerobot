#!/usr/bin/env python3
"""Export and validate the review projections of one FineART source episode."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import cv2

from fineart_action_protocol import parse_arm, parse_response, validate_context

CAMERAS = ("cam_high", "cam_low", "cam_left_wrist", "cam_right_wrist")
IMAGE_PROMPT = "\n".join(f"{camera} <image>" for camera in CAMERAS)
GUIDE_COMMIT = "5f3aacf6f3eec4936da8a2f301b006f4d72ca235"
UPSTREAM = f"https://github.com/Anguo-star/wmLLM/blob/{GUIDE_COMMIT}"
TASK = "Pick & Place Dice"
SUBTASK = "Grasp and lift the right big violet die with the right arm."
TARGET = "right big violet die"
STAGES = ("insert", "release", "return")


def read_json(path):
    return json.loads(path.read_text())


def compact(row):
    return json.dumps(row, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def sha256(path):
    with path.open("rb") as data:
        return hashlib.file_digest(data, "sha256").hexdigest()


def jsonl(path, rows):
    path.write_text("".join(compact(row) + "\n" for row in rows))


def chat(sample_id, sample_type, domain, group, camera_paths, system, context, answer):
    return {
        "sample_id": sample_id,
        "sample_type": sample_type,
        "visual_domain": domain,
        "split_group": group,
        "images": [camera_paths[camera] for camera in CAMERAS],
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": IMAGE_PROMPT + "\n" + compact(context)},
                     {"role": "assistant", "content": answer}],
    }


def extract_views(captures, refs, relative_pts, fps, frame, out):
    paths = {}
    for camera, capture in captures.items():
        pts = relative_pts + refs[camera]["episode_pts_origin_s"]
        video_frame = round(pts * fps)
        if not capture.set(cv2.CAP_PROP_POS_FRAMES, video_frame):
            raise ValueError(f"Could not seek source camera {camera} to {video_frame}")
        ok, image = capture.read()
        actual = capture.get(cv2.CAP_PROP_POS_MSEC) / 1000
        if not ok or image.shape != (360, 640, 3) or abs(actual - pts) >= .001:
            raise ValueError(f"Source view or PTS mismatch: {camera}, expected {pts}, got {actual}")
        path = Path("images") / f"real_f{frame:05d}_{camera}.jpg"
        if not cv2.imwrite(str(out / path), image, [cv2.IMWRITE_JPEG_QUALITY, 92]):
            raise OSError(f"Failed writing {path}")
        paths[camera] = path.as_posix()
    return paths


def real_rows(full_dir, manifest, out):
    source_file = full_dir / "full_episode_sample.json"
    episode = read_json(source_file)
    windows = {window["id"]: window for window in episode["control_windows"]}
    old_chat = {row["sample_id"]: row for line in (full_dir / episode["act_training_projection"]).read_text().splitlines()
                if (row := json.loads(line))}
    refs = manifest["source_camera_refs"]
    captures = {camera: cv2.VideoCapture(refs[camera]["path"]) for camera in CAMERAS}
    rows, records = [], []
    fps = episode["source_fps"]
    try:
        if not all(cap.isOpened() and abs(cap.get(cv2.CAP_PROP_FPS) - fps) < 1e-6 for cap in captures.values()):
            raise ValueError("Source camera unavailable or frame rate differs")
        for segment in episode["segments"]:
            if segment["role"] != "object_interaction" or segment["simulation_review"].get("reason") != "missing_verified_scene_object":
                continue
            window = windows[segment["fact"]["act_window_ids"][0]]
            old = old_chat[window["id"]]
            start, end = window["source_action_interval"]
            if not segment["source_action_interval"][0] <= start < end <= segment["source_action_interval"][1]:
                raise ValueError("Window falls outside source object interaction")
            current = json.loads(old["messages"][1]["content"].split("\n", 1)[1])
            if current["state"] != window["state"]:
                raise ValueError("ACT pose and archived pose differ")
            current.update(subtask=segment["source_annotation"]["text"], control={
                "source_fps": fps, "step_ticks": window["source_step_ticks"],
            }, command_frame="fineart_trossen_world", position_unit="mm")
            answer = old["messages"][2]["content"]
            parsed = parse_response(answer)
            validate_context(parsed, current)
            if parsed["steps"] != window["control_steps"] or sum(window["source_step_ticks"]) != end - start:
                raise ValueError("ACT response or fixed clock differs from archived controls")
            paths = extract_views(captures, refs, window["video_pts_s"], fps, start, out)
            rows.append(chat(window["id"], "fast_real_fallback", "real", episode["split_group"],
                             paths, old["messages"][0]["content"], current, answer))
            records.append({
                "schema": "fineart_guide_world_record_v1", "sample_id": window["id"], "visual_domain": "real",
                "label_origin": "recorded_demonstration_targets", "source_dataset": "FineART",
                "source_episode": episode["episode"], "split_group": episode["split_group"],
                "segment_id": segment["id"], "source_interval": [start, end], "current_frame": start,
                "episode_video_pts_s": window["video_pts_s"], "camera_order": CAMERAS, "images_before": paths,
                "source_videos": {camera: "/".join(Path(refs[camera]["path"]).parts[-4:]) for camera in CAMERAS},
                "synchronization": "checked_source_video_pts_and_archived_act_frame",
                "source_action_record_sha256": sha256(source_file), "real_action_codec_revision": episode["wmllm_revision"],
                "world_state": None, "counterfactual_status": "missing_verified_scene_object",
                "episode_review_disposition": "observed_action_only",
            })
    finally:
        for cap in captures.values():
            cap.release()
    if len(rows) != sum(s["simulation_review"].get("reason") == "missing_verified_scene_object" for s in episode["segments"]):
        raise ValueError("A fact-only object interval was omitted")
    return episode, rows, records


def outcome(view, passed, frame):
    measure = view["measurement"]
    return {
        "outcome_category": "progressed" if passed else "missed_grasp",
        "after_state": {"object_frame": frame, "objects": [{
            "name": TARGET, "zone": None, "pos_cm": [round(value, 1) for value in view["object_position_trossen_cm"]],
            "major_axis": None, "held_by": "right" if measure["bilateral_contact"] else "none",
            "grasp_part": None, "stabilized_by": "none",
        }]},
    }


def sim_rows(sim, episode):
    group = episode["split_group"]
    fork = sim["fork_group_id"]
    branches = sim["branches"]
    points = sim["viewpoints"]
    if not (branches["nominal"]["start_sha256"] == branches["negative"]["start_sha256"] ==
            points["start"]["checkpoint_sha256"] and branches["recovery"]["start_sha256"] ==
            branches["negative"]["end_sha256"] == points["negative_end"]["checkpoint_sha256"]):
        raise ValueError("Physical fork or recovery discontinuity")
    for name, should_pass in (("nominal", True), ("negative", False), ("recovery", True)):
        branch = branches[name]
        if branch["end_sha256"] != points[f"{name}_end"]["checkpoint_sha256"]:
            raise ValueError("Rendered endpoint does not match execution")
        if not branch["valid"] or branch["goal"]["passed"] != should_pass:
            raise ValueError(f"Unexpected local grasp outcome: {name}")
    for name in ("nominal", "recovery"):
        previous = branches[name]["end_sha256"]
        for stage in STAGES:
            result = sim["follow_on"][name][stage]
            if previous != result["start_sha256"] or not result["valid"] or not result["goal"]["passed"]:
                raise ValueError(f"Follow-on phase failed from {name}: {stage}")
            previous = result["end_sha256"]
        final = points[f"{name}_placed"]
        if previous != final["checkpoint_sha256"] or not final["measurement"]["inside_bin"] or not final["measurement"]["floor_contact"]:
            raise ValueError(f"Object did not finish in bin from {name}")

    act_system = (
        "Control the bimanual robot with ee_delta_mm_deg_v3 in the stated adapted simulator frame. "
        "Use the fixed control schedule and the current four views. Give a brief grasp or recovery diagnosis "
        "in <think>, then JSON with progress and synchronized left/right command steps in mm and degrees."
    )
    predict_system = (
        "Predict the local physical outcome of the single candidate from the current four views and robot state. "
        "Return JSON with outcome_category and after_state. Give the target object position in cm "
        "in the stated object frame, and use null for unavailable semantic fields."
    )
    rows, records = [], []
    exports = [
        ("act", "slow_start_plan", "nominal", "start",
         "Close the aligned right jaws on the die and lift it vertically. Check that the die rises with the jaws."),
        ("predict_a", "predict", "nominal", "start", None),
        ("predict_b", "predict", "negative", "start", None),
        ("recover", "slow_perturbation_replan", "recovery", "negative_end",
         "The right jaw is closed above empty space while the die remains on the table. "
         "Reopen and align over the die, descend, close, and lift. Check that the die rises with the jaws."),
    ]
    for suffix, sample_type, branch_name, point_name, reasoning in exports:
        branch = branches[branch_name]
        sampled = points[point_name]
        achieved = points[branch_name + "_end"]
        context = {"task": TASK, "subtask": SUBTASK, "position_unit": "mm", **branch["context"]}
        if context["state"] != sampled["state"]:
            raise ValueError("Sim current state and observed checkpoint differ")
        parsed = parse_response(branch["action"])
        validate_context(parsed, context)
        result = outcome(achieved, branch["goal"]["passed"], sim["command_frame"])
        if sample_type == "predict":
            context["candidate"] = parsed
            context["object_frame"] = sim["command_frame"]
            system, answer = predict_system, compact(result)
        else:
            system, answer = act_system, f"<think>{reasoning}</think>\n{branch['action']}"
        sample_id = f"{fork}_{suffix}"
        rows.append(chat(sample_id, sample_type, "sim", group, sampled["images"], system, context, answer))
        records.append({
            "schema": "fineart_guide_world_record_v1", "sample_id": sample_id, "visual_domain": "sim",
            "source_dataset": "FineART", "source_episode": episode["episode"], "split_group": group,
            "source_interaction_interval": sim["source_task_control_interval"],
            "episode_review_disposition": "adapted_simulation_only", "fork_group_id": fork,
            "stage": "grasp", "branch_role": branch_name, "initial_sha256": sampled["checkpoint_sha256"],
            "terminal_sha256": achieved["checkpoint_sha256"], "images_before": sampled["images"],
            "images_after_audit": achieved["images"], "semantic_vocabulary": "world_state_v1@1.1.0",
            "object_label_origin": "executed_mujoco_outcome", "world_state": result,
            "robot_state_transition": {"before": sampled["state"], "after": achieved["state"]},
            "signed_object_rise_mm": round(achieved["measurement"]["rise_m"] * 1000, 2),
            "trace": {"file": "sim_grasp_trace.npz", "qpos_key": branch["qpos_key"],
                      "qvel_key": branch["qvel_key"], "controls_key": branch["controls_key"],
                      "end_state_key": branch["end_state_key"]},
        })
    positives = [i for i, row in enumerate(rows) if row["sample_type"] == "predict"]
    a, b = (rows[i] for i in positives)
    context_a, context_b = (json.loads(row["messages"][1]["content"].split("\n")[-1]) for row in (a, b))
    candidate_a, candidate_b = context_a.pop("candidate"), context_b.pop("candidate")
    if context_a != context_b or a["images"] != b["images"] or candidate_a == candidate_b:
        raise ValueError("Paired predictor examples do not isolate the intervention")
    actions_a, actions_b = (candidate["steps"] for candidate in (candidate_a, candidate_b))
    signature = lambda step: [(kind, axis) for kind, axis, _ in parse_arm(step)]
    if (actions_a[1:] != actions_b[1:] or actions_a[0]["left"] != actions_b[0]["left"]
            or signature(actions_a[0]["right"]) != signature(actions_b[0]["right"])):
        raise ValueError("Selected hard negative should change only the initial offset value")
    return rows, records, {"fork_group_id": fork, "split_group": group, "visual_domain": "sim",
                           "task": TASK, "subtask": SUBTASK, "stage": "grasp",
                           "source_interaction_interval": sim["source_task_control_interval"],
                           "candidate_count": 2, "negative_count": 1, "act_sample": rows[0]["sample_id"],
                           "nominal_sample": a["sample_id"], "negative_sample": b["sample_id"],
                           "recovery_sample": rows[-1]["sample_id"], "start_sha256": points["start"]["checkpoint_sha256"],
                           "failure_sha256": points["negative_end"]["checkpoint_sha256"],
                           "counterfactual_type": sim["selected_intervention"],
                           "command_frame": sim["command_frame"],
                           "real_object_alignment_validated": False}


def validate_rows(rows, records, tokenizer, out, split_group):
    by_id = {rec["sample_id"]: rec for rec in records}
    if len(rows) != len(by_id) or set(by_id) != {row["sample_id"] for row in rows}:
        raise ValueError("Data and world evidence indices differ")
    counts = {}
    for row in rows:
        record = by_id[row["sample_id"]]
        user = row["messages"][1]["content"]
        if row["split_group"] != split_group or record["split_group"] != split_group:
            raise ValueError("A derived example escaped its source episode group")
        if row["images"] != [record["images_before"][camera] for camera in CAMERAS] or user.count("<image>") != 4:
            raise ValueError("Chat input images differ from the current observation")
        if ".npz" in compact(row) or "images_after" in user or "sha256" in user:
            raise ValueError("Audit-only trajectory or endpoint leaked into model input")
        audit_views = record.get("images_after_audit", {})
        if set(row["images"]) & set(audit_views.values()):
            raise ValueError("Future image appears as model input")
        for path in [*row["images"], *audit_views.values()]:
            image = cv2.imread(str(out / path))
            if not Path(path).name.startswith(row["visual_domain"] + "_") or image is None or image.shape != (360, 640, 3):
                raise ValueError(f"Invalid observation image domain or shape: {path}")
        count = len(tokenizer.encode(row["messages"][2]["content"], add_special_tokens=False).ids)
        if not 0 < count < 2048:
            raise ValueError("Assistant completion exceeds its token budget")
        counts[row["sample_id"]] = count
    return counts


def write_review(out, real, sim, rows, counts):
    lines = [
        "# FineART 36743 四视角反事实试点", "",
        "36743 的完整任务仍有九次真机物体交互。本试点验证第一枚大骰子的抓取分叉和恢复，"
        "并为后五次缺少已验证仿真对象的真机交互各导出一个当前动作窗。", "",
        "## 真机回退", "",
        "每排为源视频同一时刻的四路画面。输出是来自原示教的双臂控制 JSON。", "",
        "| 源帧与子任务 | 高位 | 低位 | 左腕 | 右腕 |", "| --- | --- | --- | --- | --- |",
    ]
    for row in real:
        c = json.loads(row["messages"][1]["content"].split("\n")[-1])
        cells = [f"`{row['sample_id']}`<br>{c['subtask']}"] + [f"![{camera}]({p})" for camera, p in zip(CAMERAS, row["images"], strict=True)]
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend(["", "## 仿真抓取分叉及恢复", "",
                  "正例和负例共用同一个完整积分初态。两条候选的格式和时长相同。"
                  "右爪先走错方向 65 mm 后仍然照常闭合与抬升。"
                  "恢复输入取负例执行后的实际状态。", "",
                  "| 实际回放的状态 | 高位 | 低位 | 左腕 | 右腕 |",
                  "| --- | --- | --- | --- | --- |"])
    labels = {"start": "共同起点", "nominal_end": "事实末态，抓住并抬起",
              "negative_end": "反事实末态，空抓。也是恢复起点", "recovery_end": "恢复末态，重新抓起",
              "nominal_placed": "事实继续到放下并回位", "recovery_placed": "恢复继续到放下并回位"}
    for key, point in sim["viewpoints"].items():
        measurement = point["measurement"]
        rise_mm = round(measurement["rise_m"] * 1000, 1) or 0.
        cells = [f"{labels[key]}<br>物体高度变化 {rise_mm:.1f} mm"] + [
            f"![{camera}]({point['images'][camera]})" for camera in CAMERAS]
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend(["", "### 模型监督的实际输出", "",
                  "两条 PREDICT 行各只看到一条内联候选。下表后续阶段由原有仿真关节指令执行，"
                  "用于核验恢复可接回整次交互。该续跑不充当本次的语言动作训练标签。", ""])
    for row in rows:
        kind = row["sample_type"]
        answer = row["messages"][2]["content"]
        if kind == "predict":
            candidate = json.loads(row["messages"][1]["content"].split("\n")[-1])["candidate"]
            lines.extend([f"**{row['sample_id']}**", "", f"候选动作 `{compact(candidate)}`", ""])
        else:
            lines.extend([f"**{row['sample_id']}**", ""])
        lines.extend(["```text", answer, "```", ""])
    lines.extend([
        "## 文件与审核边界", "",
        "- [真机 FAST 四视角 JSONL](sft_chat_real.jsonl)保留五个原始动作标签。"
        " [仿真四视角对话预览](sft_chat_sim_preview.jsonl)有 ACT、两条 PREDICT 和 RECOVER。",
        "- [分叉索引](fork_groups.jsonl)关联一个正例、一个负例和一个恢复。"
        " [物理证据](world_state_records.jsonl)另外保存终点图及状态转移。",
        "- [执行报告](sim_grasp_run.json)和[轨迹](sim_grasp_trace.npz)记录完整检查点指纹、"
        " 30 Hz 控制与本体状态、抓取判据及恢复后的后续重放。原始示教与仿真时钟分别保留。",
        f"- {len(counts)} 条输出全部通过四视角、同源分组和长度检查。"
        f" Qwen3.5 分词后的最长回答为 {max(counts.values())} token。视觉和其他输入开销另计。",
        "- 真机与仿真配备相同的 FineART Trossen 机器人坐标约定。动作位置用 mm，物体锚点用 cm。"
        " 机器人 FK 对齐仅验证运动学坐标转换，真机物体位姿和动力学迁移仍待验证。",
        "- 当前只有一个 episode 的一个新格式分叉。模型看图与盲猜对照、不同场景的恢复稳健性及真实执行仍待验证。",
        f"- [上游数据指南]({UPSTREAM}/reports/counterfactual_sim_data_guide.md)"
        f" · [上游语义枚举]({UPSTREAM}/configs/protocols/state/world_state_v1/schema.json)", "",
    ])
    (out / "README.md").write_text("\n".join(lines))


def main():
    from tokenizers import Tokenizer

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-episode", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--tokenizer", type=Path, required=True)
    args = parser.parse_args()
    out = args.out
    sim = read_json(out / "sim_grasp_run.json")
    if sha256(out / "sim_grasp_trace.npz") != sim["trace_sha256"]:
        raise ValueError("Physical trace changed after simulation")
    episode, real, real_records = real_rows(args.full_episode, read_json(args.manifest), out)
    if episode["episode"] != sim["source_episode"] or episode["split_group"] != sim["split_group"]:
        raise ValueError("Real windows and sim audit are from different episode groups")
    simulated, sim_records, fork = sim_rows(sim, episode)
    counts = validate_rows(real + simulated, real_records + sim_records, Tokenizer.from_file(str(args.tokenizer)),
                           out, episode["split_group"])
    jsonl(out / "sft_chat_real.jsonl", real)
    jsonl(out / "sft_chat_sim_preview.jsonl", simulated)
    jsonl(out / "world_state_records.jsonl", real_records + sim_records)
    jsonl(out / "fork_groups.jsonl", [fork])
    (out / "validation.json").write_text(json.dumps({
        "source_episode": episode["episode"], "split_group": episode["split_group"], "upstream_guide_commit": GUIDE_COMMIT,
        "real_sample_count": len(real), "sim_preview_sample_count": len(simulated),
        "fork_count": 1, "real_conditioned_sim_rows": 0, "recovery_follow_on_pass": True,
        "max_completion_tokens": max(counts.values()), "completion_tokens": counts,
        "image_size_px": [640, 360], "tokenizer_sha256": sha256(args.tokenizer),
        "exporter_sha256": sha256(Path(__file__)), "fixed_window_split_assigned": False,
    }, indent=2, ensure_ascii=False) + "\n")
    write_review(out, real, sim, simulated, counts)
    print(f"{len(real)} real, {len(simulated)} simulated, longest completion {max(counts.values())} tokens")


if __name__ == "__main__":
    main()
