"""Render actual non-sealed records and candidate messages as plain Markdown."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def table(frames, prefix):
    return "\n".join([
        "| " + " | ".join(f["view_id"] for f in frames) + " |",
        "| " + " | ".join("---" for _ in frames) + " |",
        "| " + " | ".join(f'![{f["view_id"]}]({prefix}{f["asset_ref"]})' for f in frames) + " |",
    ])


def fenced(value, language="json"):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
    return f"```{language}\n{text}\n```"


def main():
    records = [r for r in rows(BASE / "release/records.jsonl") if r["split"]["name"] != "sealed"]
    candidates = {}
    for prefix in ("sft", "evaluation", "review_only"):
        candidates.update({r["record_id"]: r for r in rows(BASE / f"release/{prefix}_candidates.jsonl")})
    real = max((r for r in records if r["source"]["dataset_id"] == "lerobot/FineART"),
               key=lambda r: len(r["action"]["payload"]["steps"]))
    nominal = next(r for r in records if r["sample_type"] == "counterfactual_predict" and r["extensions"].get("branch_type") == "nominal")
    counterfactual = next(r for r in records if r["sample_type"] == "counterfactual_predict"
                          and r["fork"]["comparison_id"] == nominal["fork"]["comparison_id"]
                          and r["extensions"].get("branch_type") != "nominal" and not r["extensions"]["task_success"])
    assert nominal["observations"]["before"] == counterfactual["observations"]["before"]
    free = next(r for r in records if r["sample_type"] == "slow_start_plan" and r["cot_style"] == "free")
    sim = next(r for r in records if r["record_id"] == free["record_id"].rsplit(":", 1)[0] + ":sim")
    assert free["action"] == sim["action"] and free["observations"] == sim["observations"]
    recovery = next(r for r in records if r["sample_type"] == "slow_perturbation_replan")
    droid = next(r for r in records if r["source"]["dataset_id"].startswith("nvidia/Cosmos3-DROID"))
    selected = [
        ("real_fast", "FineART 真机 FAST", real),
        ("predict_nominal", "仿真正常候选预测", nominal),
        ("predict_counterfactual", "同一起点的反事实预测", counterfactual),
        ("slow_free", "SLOW Free 起始计划", free),
        ("slow_sim", "同一动作的 SLOW Sim 计划", sim),
        ("recovery", "从失败状态执行恢复", recovery),
        ("droid_compare", "DROID 真机前后比较", droid),
    ]
    folder = BASE / "examples"
    folder.mkdir(exist_ok=True)
    index = ["# 实际样本：Markdown 图文示例",
             "以下七条均来自已上传的实际记录，直接在 GitHub 的 Markdown 页面查看图片和对话。仅选非封存记录；全批待独立语义审核。仿真属于 `sim_internal`，不声明与 FineART 真机场景等价。",
             "每个详情页包含前后多视角图像、原始 system/user 输入、完整 assistant 监督输出，以及覆盖门控和分支证据。前向任务的 AFTER 只供审核；DROID 比较任务明确以 BEFORE 和 AFTER 两组为输入。",
             "| 示例 | 来源域 | 分区 | 详情 |\n| --- | --- | --- | --- |\n" + "\n".join(
                 f'| {title} | {row["observations"]["domain"]} | {row["split"]["name"]} | [完整图文与对话](examples/{name}.md) |'
                 for name, title, row in selected)]
    for name, title, row in selected:
        candidate = candidates[row["record_id"]]
        assert row["review"]["status"] == "pending"
        messages = candidate["messages"]
        parts = [f"# {title}", "[返回样例目录](../SAMPLES.md) · [批次说明](../README.md)",
                 f'记录 ID：`{row["record_id"]}`',
                 f'任务：{row["task"]["episode_goal"]}',
                 f'来源域：`{row["observations"]["domain"]}`；分区：`{row["split"]["name"]}`；类型：`{row["sample_type"]}`；CoT：`{row["cot_style"]}`；审核：`pending`。',
                 "## 当前图像 BEFORE", table(row["observations"]["before"], "../release/"),
                 "## 执行后图像 AFTER", table(row["observations"]["after"], "../release/"),
                 "比较任务使用前后两组图像；其他任务的 AFTER 仅供核验，不进入该条前向训练输入。",
                 "## 实际模型输入", "### System", fenced(messages[0]["content"], "text"),
                 "### User", fenced(messages[1]["content"], "text"),
                 "### 输入图像顺序", fenced(candidate["images"]),
                 "路径相对于本批 `release/`；与上方按视角排列的图片对应。",
                 "## 实际监督输出 Assistant"]
        answer = messages[-1]["content"]
        if answer.lstrip().startswith("{"):
            parts.append(fenced(json.loads(answer)))
        else:
            parts.append(fenced(answer, "text"))
        if row["cot_style"] != "none":
            parts.append("SLOW 计划是规则生成的公开命令摘要，不是记录到的操作者或模型思考。")
        if name == "recovery":
            parts.append("`measured_after_state` 是恢复段 R 的即时末态；`task_success` 来自恢复后续跑 C。不能将恢复末帧解释为整个任务已完成。")
        if name == "real_fast":
            parts.append("动作位置单位为 cm、旋转为度、grip 为单滑块 mm 增量；源 `action[t]` 在本来源中是下一状态目标。编码误差不代表真机控制精度。物体和接触重建未验收，真机反事实被阻断。")
        if name == "droid_compare":
            parts.append("此条仅比较记录到的状态和画面，不猜测未核验的动作或抓取成功。")
        parts += ["## 覆盖门控、动作及证据", fenced({
            "source": row["source"], "action": row["action"], "coverage": row["coverage"],
            "eligibility": row["eligibility"], "fork": row["fork"], "labels": row["labels"],
            "review": row["review"], "extensions": row["extensions"],
        }), "证据路径相对于本批 `release/`；完整记录见 [records.jsonl](../release/records.jsonl)。"]
        (folder / f"{name}.md").write_text("\n\n".join(parts) + "\n")
        summary = {"record_id": row["record_id"], "sample_type": row["sample_type"],
                   "cot_style": row["cot_style"], "counterfactual": row["eligibility"]["counterfactual"],
                   "task_success": row["extensions"].get("task_success")}
        index += [f"## {title}", f'[完整输入、输出与证据](examples/{name}.md) · `{row["record_id"]}`',
                  "当前图像：", table(row["observations"]["before"], "release/"),
                  "执行后图像：", table(row["observations"]["after"], "release/"), fenced(summary)]
    index += ["## 同一起点与两种 SLOW 格式", "正常预测与反事实预测使用相同四视角起点和同一分支比较组，动作候选不同。SLOW Free 与 SLOW Sim 使用同一图像、状态和动作；Sim 版额外包含实际执行末态的监督探针。上述条件由生成脚本直接校验。",
              "[统一记录](release/records.jsonl) · [训练候选](release/sft_candidates.jsonl) · [验收报告](REPORT.md)"]
    (BASE / "SAMPLES.md").write_text("\n\n".join(index) + "\n")
    print(f"Rendered {len(selected)} actual examples as Markdown")


if __name__ == "__main__":
    main()
