"""Check the v0.6 review package and make an offline, image-first comparison sheet."""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
from html import escape
from pathlib import Path

from export_slow_sft import project_windows
from fineart_sft_source import digest, require
from robot_profile import strict_json

STYLE = """
*{box-sizing:border-box}body{margin:0 auto;max-width:1060px;padding:32px 4%;color:#162839;background:#f5f6f3;
font:16px/1.65 system-ui,sans-serif}h1,h2{line-height:1.3}h1{font-size:clamp(26px,4vw,40px);margin:10px 0}
b,summary{color:#006656}section,article{background:white;border:1px solid #dae4df;border-radius:14px;padding:18px;
margin:15px 0}section{border-top:4px solid #097b70}summary{cursor:pointer;font-weight:600}details{padding:8px 0}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
figure{margin:0}figcaption{font-size:14px;color:#506173}img{display:block;width:100%;border-radius:7px}
pre{background:#102737;color:#deeeea;padding:14px;max-height:430px;overflow:auto;white-space:pre-wrap;
overflow-wrap:anywhere;font:14px/1.5 monospace}small{color:#486374}p{margin:8px 0}
@media(max-width:630px){.grid{grid-template-columns:1fr}article,section{padding:12px}}
"""


def review(root: Path, target: Path, upstream: bool) -> None:
    manifest = strict_json((root / "manifest.json").read_text())
    for name, sha in manifest["files"].items():
        require(digest(root / name) == sha, "Changed file " + name)
    source = (root / "trajectory.jsonl").resolve()
    windows = [strict_json(line) for line in source.read_text().splitlines()]
    refs = {w["window_id"]: w for w in windows}
    for w in windows:
        for phase in ("before", "after"):
            for ref in w[phase]["images"].values():
                require(ref == "images/" + digest(root / ref) + ".jpg", "Changed image " + ref)
        if upstream:
            from wmllm.dataset.cot import trajectory
            require("fineart:" + str(w["source_episode"]) in trajectory.aliases(w), "Lost group alias")
            trajectory.window(w, lambda paths: [trajectory.image_path(source, p) for p in paths], {})
    samples = []
    expected = {v.key: v for group in project_windows(windows) for v in group}
    for n, (line, record) in enumerate(zip((root / "sft.jsonl").read_text().splitlines(),
                                          (root / "lineage.jsonl").read_text().splitlines(), strict=True), 1):
        row, info = strict_json(line), strict_json(record)
        view = expected.pop(info["sample_id"])
        require(info["line"] == n and view.row == row and view.evidence == info["evidence"]
                and hashlib.sha256(line.encode()).hexdigest() == info["row_sha256"], "Projection drift")
        samples.append((info, row))
    require(not expected, "This sheet requires the full, unfiltered pilot")
    counts = manifest["comparison"]["accepted"]
    html = [f"""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport"
content="width=device-width,initial-scale=1"><title>FineART · 短窗口审核</title><style>{STYLE}</style>
<body><b>FineART　/　36743　·　SLOW v0.6　·　仅供审核</b>
<h1>画面变了，应该选哪条动作？</h1>
<p>同一台机器人，同一组动作。A 沿世界 Y 轴移动 −40 mm，B 移动 +40 mm。之后都闭爪、抬升。两组仅改变目标骰子的位置。</p>
<small>Qwen3.5-9B 图文全长　·　{counts['n']} 条　·　P50 {counts['p50']}　·　P95 {counts['p95']}　·　最长 {counts['max']} token</small>"""]

    def picture(ref: str, title: str) -> str:
        data = base64.b64encode((root / ref).read_bytes()).decode()
        return f'<figure><img alt="{title}" src="data:image/jpeg;base64,{data}"><figcaption>{title}</figcaption></figure>'

    def show(info: dict, row: dict) -> str:
        system, user, answer = [m["content"] for m in row["messages"]]
        cameras, query = user.rsplit("\n", 1)
        def pretty(raw: str) -> str:
            return escape(json.dumps(strict_json(raw), indent=2, ensure_ascii=False))
        images = "".join(picture(ref, label.split()[0]) for label, ref in
                         zip(cameras.splitlines(), row["images"], strict=True))
        return f"""<details><summary>第 {info['line']} 行 · {info['kind']} · {info['tokens']['total']} token</summary>
<div class="grid">{images}</div><p>模型输入</p><pre>{escape(system)}\n{escape(cameras)}\n{pretty(query)}</pre>
<p>监督目标</p><pre>{pretty(answer)}</pre><small>证据　{escape(' → '.join(info['evidence']))}</small></details>"""

    for info, row in samples:
        if info["layout_pair"] and info["kind"] == "COMPARE":
            a, b = [refs[k] for k in info["evidence"]]
            answer = strict_json(row["messages"][-1]["content"])
            html.append('<section><b>布局 ' + ('一' if a["layout_dy_mm"] < 0 else '二') + ' · 适配仿真</b><div class="grid">')
            for cam, name in (("cam_high", "当前高位"), ("cam_right_wrist", "当前右腕")):
                html.append(picture(a["before"]["images"][cam], name))
            html.append(f'</div><details><summary>展开查看实跑结果　·　末帧仅供审核</summary><div class="grid">')
            for key, w in zip("AB", (a, b), strict=True):
                dz = answer["predictions"][key]["object_delta_mm"][2]
                html.append(picture(w["after"]["images"]["cam_low"], f"{key}　物体高度变化 {dz:.2f} mm"))
            html.append(f'</div><p>目标 Y 偏移 {a["layout_dy_mm"]:+} mm。{answer["choice"]} 达到抓取判据。</p></details>')
            html.append(show(info, row) + "</section>")
    html.append("""<p>两题的 system、user、本体和候选逐字相同。旧题只看子任务和命令就能选对 8/8。这里同一规则两题都打平。
试验只验证了这一对布局的抓取，不代表真机成功或模型能力提升。</p>
<h2>从示教到失败恢复</h2><p>展开原始对话，查看当前可见图像和结构化监督。真机只读示教动作与本体变化。恢复动作来自既有仿真失败末态的实跑。</p>""")
    examples = {"ep36743_f00179_act/ACT": "真机 · 只保留上一个动作窗",
                "ep36743_f00159_act/ROLLOUT2": "真机 · 两窗动作与末端变化",
                "ep36743_t1_release_v1/negative/PREDICT": "仿真 · 投影在框内，物体仍随手抬起",
                "ep36743_t1_release_v1/recovery/RECOVER": "仿真 · 从失败末态再次放下并松爪"}
    for info, row in samples:
        if info["sample_id"] in examples:
            html.append("<article>" + examples[info["sample_id"]] + show(info, row) + "</article>")
    html.append("<small>来源　lerobot/FineART（CC BY 4.0）及本地 MuJoCo 3.3.7 适配场景。真机原动作重放未通过。</small></body></html>")
    with target.open("x", encoding="utf8") as file:
        file.write("\n".join(html))
    print(f"Verified {len(windows)} windows, {len(samples)} samples. Wrote {target}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--html", required=True, type=Path)
    parser.add_argument("--upstream", action="store_true", help="Also use wmLLM from PYTHONPATH")
    args = parser.parse_args()
    review(args.root, args.html, args.upstream)
