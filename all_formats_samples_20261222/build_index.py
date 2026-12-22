"""Build Markdown navigation and coverage checks from completed source inspections."""
import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent


def main():
    samples = json.loads((BASE / "coverage.json").read_text())["samples"]
    roots = json.loads((BASE / "original_source_roots.json").read_text())
    status = Counter(s["status"] for s in samples)
    media_missing = [s for s in samples if any("unresolved_source_image_refs" in n for n in s["notes"])]
    root_rows = []
    for root in roots:
        matches = [s for s in samples if s["source"] == root or s["source"].startswith(root + "/")]
        root_rows.append({"source_root": root, "sample_ids": [s["id"] for s in matches], "statuses": dict(Counter(s["status"] for s in matches))})
    formats = {}
    for sample in samples:
        formats.setdefault(sample["format"], []).append(sample)
    result = {"source_roots_checked": len(roots), "uncovered_roots": [r["source_root"] for r in root_rows if not r["sample_ids"]],
              "inspection_points": len(samples), "status_counts": dict(status), "format_variants": len(formats),
              "samples_with_images": sum(bool(s["images"]) for s in samples),
              "samples_with_unresolved_source_media": len(media_missing), "roots": root_rows,
              "not_a_full_row_audit": True, "training_released": 0}
    (BASE / "validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    parts = ["# 所有本地格式：真实样本检查目录",
             "本目录补齐此前只展示 FineART/DROID 的覆盖缺口：按已盘点的 **47 个来源根目录**逐一列出，并对机器人、世界模型、工具对话、视觉问答、数学/编程及本地派生格式扩展抽样。",
             f'当前有 **{len(samples)} 个检查点、{len(formats)} 个格式/语义变体、{sum(bool(s["images"]) for s in samples)} 个带真实图片的检查点**。状态：' + "；".join(f'`{k}` {v}' for k,v in sorted(status.items())) + "。",
             "这里展示的是**从真实文件读取的原生样本/时间步**，不是将所有来源宣称为已转换、已审核的统一训练数据。全部 `training_export_allowed=false`；长字段明确截断，纯文本不配假图，缺失图片不拿别条替代。已有 147 条生产数据另见 [生产批次](../production_batch_20261222/README.md)。",
             "来源根目录覆盖是对 sources.json 明确列出的抽样点检查，不代表扫描每个文件或审核每条记录；同一数据的发布镜像/派生版本不视为独立训练样本。图像编辑按已下载的 Arrow 和 JSON 多参考图两种实际格式抽样，不逐个重复实验目录。",
             "[全部结构化抽样清单](sources.json) · [逐项读取状态](coverage.json) · [覆盖统计](validation.json)",
             "## 原有 47 个来源逐项覆盖", "| 本地来源根目录 | 实际抽样点 | 状态 |\n| --- | --- | --- |"]
    for row in root_rows:
        matches = [s for s in samples if s["id"] in row["sample_ids"]]
        links = " · ".join(f'[{s["id"]}]({s["page"]})' for s in matches)
        parts[-1] += "\n| " + row["source_root"] + " | " + (links or "尚未覆盖") + " | " + ", ".join(f"{k}: {v}" for k,v in row["statuses"].items()) + " |"
    parts += ["## 按格式/语义找样本", "| 格式与语义 | 实际样本 |\n| --- | --- |"]
    for fmt, matches in formats.items():
        parts[-1] += "\n| " + fmt + " | " + " · ".join(f'[{s["id"]}]({s["page"]})' for s in matches) + " |"
    parts += ["## 所有检查点（包括本地派生数据）", "| 来源/变体 | 状态 | 图像数 | 原始样本及字段 |\n| --- | --- | ---: | --- |"]
    for s in samples:
        parts[-1] += f'\n| {s["source"]} | {s["status"]} | {s["images"]} | [查看 Markdown]({s["page"]}) |'
    parts += ["## 必须关注的质量边界",
              "- `Robot-Use-Agent-SFTData` 的 robot_controller 标签记录混入项目讨论/协作日志，标为 `quality_blocked`；未重新公开无关工作对话。\n- `empty_directory` 是实际存在但未发现 payload 的占位目录，不能假称抽到了样本。\n- 图像路径失效、文件缺失或读取失败在各页和 coverage.json 明确记录；`sampled` 仅表示记录读取成功，不等于图片、动作语义或物理质量已验收。\n- tool_calls、tool 返回、loss/supervised 字段、过程 rating、ground_truth 和隐藏物理参数各有不同语义，不能统一拼成可见模型输入；原始源码/工具内容仅展示，不执行。\n- 原始测试/benchmark 分区及隐藏状态只作此次格式检查，不据此导出训练。机器人来源仍须核对对象、坐标、时钟、动作语义和可恢复共同起点，才可设计对应反事实。",
              f'当前有 {len(media_missing)} 个检查点存在原样本图片引用未解析，见以下入口。',
              " · ".join(f'[{s["id"]}]({s["page"]})' for s in media_missing) or "无。",
              "## 典型格式的实际图像"]
    wanted = ["fineart","hy_lance","spar_cpt","spar_sft","fast_rua","cosft_calvin","metaworld","lewm_lance_cube","hdf5_pusht","context_action-strength-8k-v1","honey","image_edit_arrow"]
    for key in wanted:
        s = next((s for s in samples if s["id"] == key), None)
        if s:
            record = json.loads((BASE / "records" / (key + ".json")).read_text())
            if record["media"]:
                parts += ["### " + s["source"], f'[原始字段、时间定位和适配检查]({s["page"]})', "![该条真实样本](" + record["media"][0]["asset_ref"] + ")"]
    parts += ["## 再生成与核对", "```bash\n# 依赖见 requirements.txt，数据根目录可通过 WM_DATA_DIR 设置\npython extract.py --resume\npython build_index.py\npython verify.py\n```",
              "媒体保留上游来源归属，不为不同数据源新增统一许可。二进制图片保持原字节；视频抽帧和 HDF5 RGB 数组编码为 PNG 并记录来源。没有下载整套数据或执行样本内命令。"]
    (BASE / "README.md").write_text("\n\n".join(parts) + "\n")
    print(json.dumps({k:v for k,v in result.items() if k != "roots"}, ensure_ascii=False))


if __name__ == "__main__": main()
