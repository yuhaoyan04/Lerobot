"""Display an actual v0.6 example without importing the simulator or a model."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "data/derived/FineART/slow-sft-v0.6/review"
EXAMPLES = {
    6: "真机 ACT · 只看上一窗和当前观测",
    7: "真机 ROLLOUT2 · 从第 159 帧推演两个动作窗",
    402: "仿真 PREDICT · 骰子仍在框的水平范围内，却已离开框底",
    404: "仿真 RECOVER · 从上一次失败的末态重新放下",
    437: "布局一 COMPARE · 根据当前四图选择 A 或 B",
    440: "布局二 COMPARE · 同一问题，更换画面",
}


def read_rows(filename: str) -> list[dict]:
    with (PACKAGE / filename).open(encoding="utf8") as stream:
        return [json.loads(line) for line in stream]


def example(line: int, inputs_only: bool = False) -> dict:
    rows = read_rows("sft.jsonl")
    if not 1 <= line <= len(rows):
        raise ValueError(f"Expected line 1 to {len(rows)}")
    row = rows[line - 1]
    if inputs_only:
        return {"messages": row["messages"][:2], "images": row["images"]}
    index = read_rows("lineage.jsonl")[line - 1]
    windows = {w["window_id"]: w for w in read_rows("trajectory.jsonl")}
    return {"sft": row, "lineage": index, "audit": [windows[k] for k in index["evidence"]]}


def markdown() -> str:
    """Generate exact, non-truncated examples for GitHub from the frozen JSONL."""
    lines = ["# 六条完整对话", "", "以下直接取自 [sft.jsonl](../data/derived/FineART/slow-sft-v0.6/review/sft.jsonl)。"
             "行号从 1 开始。图片按占位顺序排列，点击可放大。展开后保留 JSON 字符串原样。"
             "来源索引只用于审核，不交给模型。", ""]
    for line, title in EXAMPLES.items():
        item = example(line)
        row = item["sft"]
        cameras = row["messages"][1]["content"].splitlines()[:-1]
        lines.extend([f"## 第 {line} 行　{title}", "", f"全长 {item['lineage']['tokens']['total']} token", ""])
        for name, ref in zip(cameras, row["images"], strict=True):
            img = (PACKAGE / ref).relative_to(ROOT)
            lines.append(f'![{name.split()[0]}](../{img})')
        for key, label in (("sft", "完整 messages 和 images"), ("lineage", "审核索引")):
            lines.extend(["", f"<details><summary>{label}</summary>", "", "```json",
                          json.dumps(item[key], ensure_ascii=False, indent=2), "```", "", "</details>", ""])
    return "\n".join(lines).rstrip()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("line", type=int, nargs="?", default=437)
    parser.add_argument("--inputs-only", action="store_true")
    parser.add_argument("--markdown", action="store_true", help="Print the six-example Markdown document")
    args = parser.parse_args()
    if args.markdown:
        print(markdown())
    else:
        print(json.dumps(example(args.line, args.inputs_only), ensure_ascii=False, indent=2))
