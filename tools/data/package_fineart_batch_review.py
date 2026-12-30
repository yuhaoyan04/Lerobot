#!/usr/bin/env python3
"""Package verified FineART conversations and an image-first review."""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from tokenizers import Tokenizer

from export_fineart_guide_pilot import CAMERAS, chat, compact, jsonl, read_json, sha256, validate_rows
from export_fineart_mentor_review import CONTROL_PROMPT, GUIDE_REVISION, PREDICT_PROMPT, read_jsonl, split_user
from fineart_action_protocol import parse_response, validate_context

# Reviewed against simulation renders. The original real labels remain in the FAST rows.
SIM_DICE = {
    36743: ("large violet die on the right", "other large violet die", "large orange die", "large red die"),
    36746: ("large red die", "large green die nearer the center", "large cyan die", "large green die nearer the left edge"),
    36747: ("large red die", "lower large violet die", "other large violet die", "large orange die"),
}
# The review frame uses one camera for all four local outcomes in a fork.
REVIEW_VIEWS = {
    36743: {"grasp": ("cam_low", "cam_left_wrist", "cam_low", "cam_low"),
            "release": ("cam_left_wrist", "cam_left_wrist", "cam_left_wrist", "cam_right_wrist")},
    36746: {"grasp": ("cam_low", "cam_low", "cam_left_wrist", "cam_left_wrist"),
            "release": ("cam_left_wrist", "cam_low", "cam_low", "cam_left_wrist")},
    36747: {"grasp": ("cam_left_wrist", "cam_low", "cam_left_wrist", "cam_left_wrist"),
            "release": ("cam_left_wrist", "cam_left_wrist", "cam_right_wrist", "cam_right_wrist")},
}
VIEW_NAMES = dict(zip(CAMERAS, ("高位", "低位", "左腕", "右腕"), strict=True))
STAGE_NAMES = {"grasp": "抓取", "release": "释放"}
ROLE_NAMES = {"start": "共同初态", "nominal_end": "正常末态", "negative_end": "反事实末态",
              "recovery_end": "恢复末态", "nominal_placed": "正常续跑后", "recovery_placed": "恢复续跑后"}
INTERVENTIONS = {"wrong_lateral_offset": "错误横向位移后闭爪", "lift_with_open_jaws": "张爪直接抬升",
                 "tighten_then_withdraw": "闭爪后撤，再次提起骰子"}


def source_wording(goal):
    match = re.fullmatch(r"Put (.+) into (.+)", goal)
    if match:
        obj, bin_name = match.groups()
        return [f"Place {obj} inside {bin_name}.", f"Move {obj} into {bin_name}."]
    return [f"Current goal: {goal}", f"For this step, follow this instruction: {goal}"]


def simulation_wording(arm, name, stage):
    if stage == "grasp":
        return (f"Grasp and lift the {name} with the {arm} arm.", [
            f"Use the {arm} gripper to pick up and raise the {name}.",
            f"Pick up the {name} and lift it using the {arm} arm.",
        ])
    return (f"Release the {name} onto the bin floor, then raise the {arm} gripper clear.", [
        f"Let go of the {name} at the bottom of the bin before lifting the {arm} gripper away.",
        f"Set the {name} down in the bin with the {arm} gripper, open the jaws, and lift clear.",
    ])


def measured_result(group, point, name, role):
    measure = point["measurement"]
    failed = role == "negative"
    grasp = group["stage"] == "grasp"
    category, code = ("missed_grasp", "MISSED_GRASP") if grasp else ("stalled_or_noop", "RETAINED_GRASP")
    return {
        "outcome_category": category if failed else "progressed",
        "failure_code": code if failed else None,
        "stage_goal_met": not failed,
        "after_state": {"object_frame": group["command_frame"], "objects": [{
            "name": name, "pos_cm": [round(value, 1) for value in point["pos_cm"]],
            "held_by": group["arm"] if measure["bilateral_contact"] else "none",
            "inside_bin_xy_extent": measure["inside_bin"],
            "supported_by_bin_floor": measure["floor_contact"],
        }]},
    }


def audit_group(group, archive):
    points = group["viewpoints"]
    branches = group["branches"]
    prefix = group["fork_group_id"]
    shared = archive[prefix + "_shared_start"]
    if hashlib.sha256(shared.tobytes()).hexdigest() != points["start"]["sha256"]:
        raise ValueError("Mismatched initial integration snapshot")
    for role in ("nominal", "negative", "recovery"):
        branch = branches[role]
        start = points["negative_end" if role == "recovery" else "start"]
        end = points[role + "_end"]
        if branch["start_sha256"] != start["sha256"] or branch["end_sha256"] != end["sha256"]:
            raise ValueError("Recovery or rollout has inconsistent checkpoints")
        if branch["context"]["state"] != start["state"]:
            raise ValueError("Action and input refer to different checkpoints")
        control_ticks = branch["context"]["control"]["step_ticks"]
        if (not branch["valid"] or branch["goal"]["passed"] != (role != "negative")
                or len(archive[branch["controls_key"]]) != sum(control_ticks)):
            raise ValueError("Physical replay and action record disagree")
        terminal = archive[branch["end_state_key"]]
        if hashlib.sha256(terminal.tobytes()).hexdigest() != branch["end_sha256"]:
            raise ValueError("Mismatched terminal integration snapshot")
        if role != "negative":
            cursor = branch["end_sha256"]
            for stage, clip in group["follow_on"][role].items():
                if cursor != clip["start_sha256"] or not clip["goal"]["passed"]:
                    raise ValueError(f"Follow-on {stage} is disconnected")
                cursor = clip["end_sha256"]
            placed = points[role + "_placed"]
            after = placed["measurement"]
            if (cursor != placed["sha256"] or not after["inside_bin"] or not after["floor_contact"]
                    or after["robot_object_contact"]):
                raise ValueError("Accepted branch did not leave an unheld die supported in the bin")
    if branches["nominal"]["context"]["control"] != branches["negative"]["context"]["control"]:
        raise ValueError("Unequal schedules for normal and erroneous candidates")


def compile_group(group, trace_path):
    arm, stage = group["arm"], group["stage"]
    fork = group["fork_group_id"]
    name = SIM_DICE[group["episode"]][group["operation"] - 1]
    canonical, alternatives = simulation_wording(arm, name, stage)
    if stage == "grasp":
        act = f"The {arm} jaws are positioned at the die. Close before lifting and check that the die follows."
        diagnosis = f"The {arm} gripper rose without the die. Return to the grasp point, close, and lift again."
        if group["intervention"] == "wrong_lateral_offset":
            diagnosis = f"The {arm} gripper is offset and the die remains on the table. Open, realign, descend, close, and lift."
    else:
        act = f"The {arm} jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear."
        diagnosis = f"The die rose with the {arm} jaws. Lower it back inside the bin, open, and check that it stays before lifting clear."
    recipes = (
        ("act", "slow_start_plan", "nominal", "start", act),
        ("predict_a", "counterfactual_predict", "nominal", "start", None),
        ("predict_b", "counterfactual_predict", "negative", "start", None),
        ("recover", "slow_perturbation_replan", "recovery", "negative_end", diagnosis),
    )
    rows, records = [], []
    for suffix, sample_type, role, beginning, thought in recipes:
        branch = group["branches"][role]
        start, end = (group["viewpoints"][k] for k in (beginning, role + "_end"))
        context = {"task": "Put the dice into the bin.", "subtask": canonical, "position_unit": "mm", **branch["context"]}
        action = parse_response(branch["action"])
        validate_context(action, context)
        result = measured_result(group, end, name, role)
        if thought is None:
            system = PREDICT_PROMPT + " Mark whether the local stage goal was met with stage_goal_met."
            context.update(candidate=action, object_frame=group["command_frame"])
            answer = compact(result)
        else:
            system, answer = CONTROL_PROMPT, f"<think>{thought}</think>\n{branch['action']}"
        row_id = f"{fork}_{suffix}"
        row = chat(row_id, sample_type, "sim", group["split_group"], start["images"], system, context, answer)
        row.update(scene_id=f"ep{group['episode']}_obj{group['operation']}", fork_group_id=fork)
        if thought is not None:
            row["cot_style"] = "free"
        else:
            row["branch_type"] = "nominal" if role == "nominal" else "counterfactual"
        rows.append(row)
        records.append({
            "sample_id": row_id, "visual_domain": "sim", "source_dataset": group["source_dataset"],
            "source_episode": group["episode"], "split_group": group["split_group"], "scope": group["scope"],
            "fork_group_id": fork, "stage": stage, "branch_role": role,
            "source_interaction_interval": group["source_interaction_interval"],
            "parent_control_interval": group["parent_control_interval"],
            "initial_sha256": start["sha256"], "terminal_sha256": end["sha256"],
            "images_before": start["images"], "images_after_audit": end["images"],
            "label_origin": "executed_mujoco_outcome", "observed_outcome": result,
            "outcome_vocabulary": "wmllm_guide_c24f404c", "physical_measurement": end["measurement"],
            "robot_state_transition": {"before": start["state"], "after": end["state"]},
            "trace_file": trace_path, "controls_key": branch["controls_key"], "qpos_key": branch["qpos_key"],
        })
    index = {
        "fork_group_id": fork, "split_group": group["split_group"], "object": name, "object_number": group["operation"],
        "source_episode": group["episode"], "stage": stage, "negative_count": 1,
        "act_sample": rows[0]["sample_id"], "nominal_sample": rows[1]["sample_id"],
        "negative_sample": rows[2]["sample_id"], "recovery_sample": rows[3]["sample_id"],
        "intervention": group["intervention"], "start_sha256": group["viewpoints"]["start"]["sha256"],
        "failure_sha256": group["viewpoints"]["negative_end"]["sha256"],
    }
    return rows, records, index, alternatives


def user_payload(row):
    return json.loads(split_user(row)[1])


def check_pair(positive, negative):
    pos, neg = user_payload(positive), user_payload(negative)
    candidate_a, candidate_b = pos.pop("candidate"), neg.pop("candidate")
    if (pos != neg or candidate_a == candidate_b or positive["images"] != negative["images"]
            or positive["messages"][0] != negative["messages"][0]):
        raise ValueError("Only candidate should differ across a PREDICT pair")


def wording_preview(base, options):
    prefix, raw = split_user(base)
    context = json.loads(raw)
    key = base.get("fork_group_id", base["sample_id"])
    seed = hashlib.sha256(f"fineart_review_v1/{key}".encode()).digest()
    selected = int.from_bytes(seed[:4], "big") % len(options)
    alternate = options[selected]
    if context["subtask"] == alternate:
        raise ValueError("Wording variant should differ")
    row = deepcopy(base)
    context["subtask"] = alternate
    row["messages"][1]["content"] = prefix + "\n" + compact(context)
    row.update(base_sample_id=base["sample_id"], template_id=f"paraphrase_v1_{selected + 1}")
    reread = user_payload(row)
    if (json.loads(raw) != dict(reread, subtask=json.loads(raw)["subtask"])
            or row["images"] != base["images"] or row["messages"][2] != base["messages"][2]):
        raise ValueError("Variant changed structured fields or supervision")
    return row


def montage(directory, group, font_path):
    points = group["viewpoints"]
    board = Image.new("RGB", (1008, 480), "#F1F4F8")
    draw = ImageDraw.Draw(board)
    title = ImageFont.truetype(str(font_path), 19)
    smaller = ImageFont.truetype(str(font_path), 14)
    start_z = points["start"]["pos_cm"][2]
    reviewed_view = REVIEW_VIEWS[group["episode"]][group["stage"]][group["operation"] - 1]
    for index, (role, label) in enumerate(ROLE_NAMES.items()):
        camera = "cam_high" if role.endswith("placed") else reviewed_view
        point = points[role]
        x, y = 10 + (index % 3) * 333, 10 + (index // 3) * 237
        tone = "#A14625" if role == "negative_end" else "#125962" if role.startswith("recovery") else "#243652"
        draw.rounded_rectangle((x, y, x + 321, y + 223), 9, fill="white")
        draw.text((x + 8, y + 5), label, fill=tone, font=title)
        draw.text((x + 280, y + 8), VIEW_NAMES[camera], fill="#42556E", font=smaller)
        with Image.open(directory / point["images"][camera]) as image:
            board.paste(image.resize((305, 172), Image.Resampling.LANCZOS), (x + 8, y + 32))
        change = round((point["pos_cm"][2] - start_z) * 10, 1) or 0.
        flags = point["measurement"]
        condition = "夹持" if flags["bilateral_contact"] else "未夹持"
        if flags["floor_contact"]:
            condition += "，框底支撑"
        caption = f"高度 {change:+.1f} mm  ·  {condition}"
        draw.text((x + 8, y + 204), caption, fill="#42556E", font=smaller)
    image_out = Path(str(group["episode"])) / f"{group['fork_group_id']}.jpg"
    board.save(directory / image_out, quality=88)
    return image_out.name


def present_episode(directory, real_index, real, sim, variants, groups, audited, font_path):
    episode = real_index["episode"]
    report_dir = directory / str(episode)
    by_id = {row["sample_id"]: row for row in sim}
    alternatives = {row["sample_id"]: user_payload(row)["subtask"] for row in variants}
    lines = [
        f"# FineART {episode} 人工审核", "",
        f"完整真机源任务有 {real_index['source_state_count']} 帧本体记录。此页展示每次物体交互的一个真机动作窗，"
        "以及已建模大骰子的抓取与释放仿真分叉。真机视频与仿真画面各自保留时间轴。", "",
        f"[原有真机片段](../../episodes/{episode}/real_sequence.gif) · "
        f"[四个物体连续仿真](../../episodes/{episode}/all_objects_nominal.gif) · [返回总览](../README.md)", "",
        "## 真机事实动作", "",
        "| 源帧 | 当前任务 | 高位实拍 | 其余视角 |", "| --- | --- | --- | --- |",
    ]
    for row in real:
        user = user_payload(row)
        frame = row["sample_id"].split("_")[1]
        images = [p.split("/", 1)[1] for p in row["images"]]
        rest = " · ".join(f"[{cam}]({path})" for cam, path in zip(("低位", "左腕", "右腕"), images[1:], strict=True))
        lines.append(f"| {frame} | {user['subtask']} | ![高位]({images[0]}) | {rest} |")
    lines += [
        "", "## 仿真阶段分叉", "",
        "正负起点相同，恢复从负例的实际末态开始。上排比较直接结果，下排展示恢复和回位。"
        "每组的 JSON 包含完整模型输入、动作和四视角末帧路径。", "",
    ]
    for group, index in zip(groups, audited, strict=True):
        stage = STAGE_NAMES[group["stage"]]
        fork = group["fork_group_id"]
        lines.extend([f"### 物体 {group['operation']} · {stage}", "",
                      f"{index['object']}，使用{'左' if group['arm'] == 'left' else '右'}臂。错误动作是{INTERVENTIONS[group['intervention']]}。", "",
                      f"![共同起点及实际结果]({montage(directory, group, font_path)})", ""])
        selected = [by_id[index[k]] for k in ("act_sample", "nominal_sample", "negative_sample", "recovery_sample")]
        detail_path = report_dir / f"{fork}.json"
        detail_path.write_text(json.dumps({
            "fork": index, "messages_with_current_four_views": selected,
            "alternate_subtask_wording": alternatives[selected[0]["sample_id"]],
            "images_after_audit": {name: data["images"] for name, data in group["viewpoints"].items() if name != "start"},
        }, ensure_ascii=False, indent=2) + "\n")
        wrong = user_payload(selected[2])["candidate"]
        right, recover = (
            parse_response(selected[i]["messages"][2]["content"].split("\n", 1)[1]) for i in (0, 3)
        )
        commands = [" → ".join(", ".join(step[group["arm"]]) for step in branch["steps"])
                    for branch in (right, wrong, recover)]
        lines.extend([f"正常 `{commands[0]}`  ·  错误 `{commands[1]}`  ·  恢复 `{commands[2]}`", "",
                      f"[本组四条完整样本与末帧路径]({detail_path.name})", ""])
    (report_dir / "README.md").write_text("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--tokenizer", type=Path, required=True)
    parser.add_argument("--font", type=Path, required=True)
    args = parser.parse_args()
    directory = args.out
    tokenizer = Tokenizer.from_file(str(args.tokenizer))
    guide_url = f"https://github.com/Anguo-star/wmLLM/blob/{GUIDE_REVISION}/reports/counterfactual_sim_data_guide.md"
    rows, simulations, evidence, indices, previews, paraphrases = [], [], [], [], [], []
    summaries, counts, interventions = [], {}, Counter()
    for sim_path in sorted(directory.glob("*/sim_run.json")):
        episode_dir = sim_path.parent
        source = read_json(sim_path)
        real_index = read_json(episode_dir / "real_index.json")
        real = read_jsonl(episode_dir / "real_chat.jsonl")
        real_records = read_jsonl(episode_dir / "real_records.jsonl")
        trace = episode_dir / "sim_trace.npz"
        if sha256(trace) != source["trace_sha256"]:
            raise ValueError("Invalid trace digest")
        sim, sim_records, groups = [], [], []
        options = {row["sample_id"]: source_wording(user_payload(row)["subtask"]) for row in real}
        with np.load(trace) as archive:
            for group in source["groups"]:
                audit_group(group, archive)
                batch, records, index, alternatives = compile_group(group, str(trace.relative_to(directory)))
                check_pair(batch[1], batch[2])
                for row in batch:
                    options[row["sample_id"]] = alternatives
                sim.extend(batch)
                sim_records.extend(records)
                groups.append(index)
                interventions[group["intervention"]] += 1
        episode_rows = real + sim
        episode_records = real_records + sim_records
        variant = [wording_preview(row, options[row["sample_id"]]) for row in episode_rows]
        variant_by_id = {row["sample_id"]: row for row in variant}
        for group in groups:
            check_pair(variant_by_id[group["nominal_sample"]], variant_by_id[group["negative_sample"]])
        base_count = validate_rows(episode_rows, episode_records, tokenizer, directory, source["split_group"])
        if validate_rows(variant, episode_records, tokenizer, directory, source["split_group"]) != base_count:
            raise ValueError("Variant alters assistant token lengths")
        counts.update(base_count)
        rows.extend(real)
        simulations.extend(sim)
        evidence.extend(episode_records)
        previews.extend(variant)
        indices.extend(groups)
        for row in episode_rows:
            paraphrases.append({"base_sample_id": row["sample_id"], "split_group": row["split_group"],
                                "fork_group_id": row.get("fork_group_id"), "field": "user.content.subtask",
                                "variants": options[row["sample_id"]]})
        present_episode(directory, real_index, real, sim, variant, source["groups"], groups, args.font)
        summaries.append({
            "episode": source["episode"], "source_frames": real_index["source_state_count"],
            "real": len(real), "real_fact_fallback": sum(row["sample_type"] == "fast_real_fallback" for row in real),
            "forks": len(groups), "sim": len(sim), "rejected_sim": source["rejected"],
            "rejected_real": real_index["rejected_windows"],
        })
    if len(summaries) != 3 or len(counts) != len(rows) + len(simulations):
        raise ValueError("Incomplete batch or duplicate sample IDs")
    jsonl(directory / "sft_chat_real.jsonl", rows)
    jsonl(directory / "sft_chat_sim_preview.jsonl", simulations)
    jsonl(directory / "sft_chat_wording_preview.jsonl", previews)
    jsonl(directory / "language_variants.jsonl", paraphrases)
    jsonl(directory / "fork_groups.jsonl", indices)
    jsonl(directory / "world_state_records.jsonl", evidence)
    (directory / "validation.json").write_text(json.dumps({
        "episodes": summaries, "canonical_samples": len(rows) + len(simulations), "wording_preview_rows": len(previews),
        "wording_options_per_sample": 2, "negative_interventions": interventions, "assigned_training_split": False,
        "real_conditioned_sim_count": 0, "release_outcome_mapping": "guide_preview_pending_world_state_v1_mapping",
        "max_assistant_tokens": max(counts.values()), "assistant_tokens": counts, "guide": GUIDE_REVISION,
        "packager_sha256": sha256(Path(__file__)), "tokenizer_sha256": sha256(args.tokenizer),
    }, ensure_ascii=False, indent=2) + "\n")
    summary = [
        "# FineART 人工审核批次 v1", "",
        f"包含 **{len(rows) + len(simulations)} 条规范样本**。其中 {len(rows)} 条是真机示教的 FAST 动作窗，"
        f"{len(simulations)} 条来自 {len(indices)} 组适配仿真分叉。"
        "正例、反事实和恢复均实际执行。每个分叉配一个负例。", "",
        "| 审核页 | 源轨迹帧数 | 真机动作窗 | 其中仅事实回退 | 仿真分叉 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for entry in summaries:
        episode = entry["episode"]
        summary.append(f"| [{episode}]({episode}/README.md) | {entry['source_frames']} | {entry['real']} | "
                       f"{entry['real_fact_fallback']} | {entry['forks']} |")
    summary += [
        "", "## 数据与审核证据", "",
        "- [真机 FAST](sft_chat_real.jsonl) · [仿真 ACT、PREDICT、RECOVER](sft_chat_sim_preview.jsonl)",
        "- [阶段分叉索引](fork_groups.jsonl) · [图像、阶段状态与动作轨迹引用](world_state_records.jsonl)",
        "- [同义措辞预览](sft_chat_wording_preview.jsonl) · [每条的两个候选措辞](language_variants.jsonl) · [验收统计](validation.json)",
        f"- [完整任务轨迹与五阶段证据](../episodes/36743/full_episode/README.md) · [样本规范]({guide_url})",
        "", "仿真分叉覆盖每条示教四个已建模物体的抓取与释放。各组从原适配轨迹对应的阶段断点起步。"
        "正常和恢复均实际续跑到稳定入框，后续路径用于审核。"
        "真机原动作与适配仿真的跨域重放仍未通过。仿真物体名称依据渲染画面，真机侧使用原始标注。"
        "例如 36746 的首枚真机橙色骰子在当前仿真资产里显示为红色。"
        "语言改写沿用同一物理样本 ID，按版本择一使用。"
        f"最长回答为 {max(counts.values())} token，图像输入开销另计。", "",
        "释放失败使用 stalled_or_noop 和 RETAINED_GRASP 表达。结果码按指南生成，"
        "正式入库需统一与上游状态配置的映射。", "",
    ]
    (directory / "README.md").write_text("\n".join(summary))
    print(f"Canonical: {len(rows)} real, {len(simulations)} sim across {len(indices)} forks. "
          f"Max output: {max(counts.values())} tokens.", flush=True)


if __name__ == "__main__":
    main()
