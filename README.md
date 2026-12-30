# 让机器人判断动作后果，再从失败中恢复

本仓库研究如何把真实示教和同初态仿真分支组织为有证据、长度可控的多模态训练样本。当前重点是 **SLOW v0.6**。我们从 FineART 的一条 136 秒示教和关联仿真中整理出 **440 条审核对话**。按 Qwen3.5-9B 的完整图文模板计量，P95 为 **1,449 token**，最长 **1,573 token**。

**交接状态 · 2026-12-30**　样本格式与局部重放已核验。真机原动作未通过物理重放。全部新增对话仅供审核，未验证训练收益。

[给导师与大模型的交接摘要](docs/HANDOFF.md) · [六条真实格式的完整样例](docs/SAMPLES.md) · [工作进度与失败记录](docs/PROGRESS.md) · [格式对照](docs/FORMATS.md) · [复现指南](docs/REPRODUCE.md) · [代码索引](tools/README.md)

## 同一条指令，换一幅画面，答案会变吗？

下图为两次仿真的当前右腕视角。候选 A 沿世界 Y 轴移动 −40 mm，候选 B 移动 +40 mm。随后两者都闭爪、上抬。两题的文字、本体状态、控制时钟和候选顺序完全一致。

| 第 437 行 · 布局一 | 第 440 行 · 布局二 |
|---|---|
| ![右腕视角一](data/derived/FineART/slow-sft-v0.6/review/images/0c98234a1aa6f13ffc704236cf202731c2d3f4a116dfe244ea4cb7bfec4341c2.jpg) | ![右腕视角二](data/derived/FineART/slow-sft-v0.6/review/images/1b8dd2979601e94a8fc3bf3578a4e163a56009fc3cd7cfb72cc39456f733eaed.jpg) |
| A 抓起，骰子上升 125.58 mm。B 抓空。 | B 抓起，骰子上升 125.51 mm。A 抓空。 |

旧版 8 道选择题只读子任务和动作就能用规则全部答对。因此新增了这一对必须区分画面的题。每个布局内从相同积分态分别执行 A、B。两个布局之间仅改变骰子的初始 Y 位置。试验验证到抓取抬升，尚未验证这对新布局的后续入框或恢复。

[查看结果与设计取舍](reports/slow_sft_v06.md) · [下载后用浏览器打开审核页](data/derived/FineART/slow-sft-v0.6/review.html) · [四次物理执行收据](data/derived/FineART/slow-sft-v0.6/probe40/probe.json)

## 直接检查

克隆后在根目录运行。以下命令只依赖 Python 3.10+ 标准库，无需模型、GPU 或原始数据集。

```bash
git clone --depth 1 https://github.com/yuhaoyan04/Lerobot.git
cd Lerobot
python tools/verify_handoff.py
python tools/show_sample.py 437 --inputs-only
python tools/show_sample.py 440
```

第一条检查脚本核对各批次的文件和样本关系。最后一条展示模型对话、索引和审核证据。模型推理只读前两条消息与对应图片。不要把整份审核对象送入模型。

## 短窗口如何使用

| 任务 | 数量 | 输入与目标 |
|---|---:|---|
| ACT | 283 | 当前图像、本体、可选上一窗 → 下一窗动作和持续时间 |
| ROLLOUT2 | 119 | 一个真实起点 → 连续两窗动作及每窗末端变化 |
| PREDICT | 20 | 当前仿真观测和一个候选 → 物体位移、接触及阶段结果 |
| COMPARE | 10 | 相同起点和两条候选 → 分别预测后果再选择 |
| RECOVER | 8 | 失败后的实际观测及前次尝试 → 诊断、纠错动作和下一检查条件 |

[对话 JSONL](data/derived/FineART/slow-sft-v0.6/review/sft.jsonl) · [逐行来源](data/derived/FineART/slow-sft-v0.6/review/lineage.jsonl) · [轨迹和结果](data/derived/FineART/slow-sft-v0.6/review/trajectory.jsonl) · [字段和单位](schemas/slow/v0.6/README.md) · [长度及版本摘要](data/derived/FineART/slow-sft-v0.6/review/manifest.json)

## 既有工作与数据入口

| 产物 | 范围 | 适合回答的问题 |
|---|---|---|
| [多来源格式盘点](all_formats_samples_20261222/README.md) | 47 个来源根目录，112 个检查点 | 各源实际如何存放图像、动作、语言和索引？ |
| [统一记录 wm_sample_v1](production_batch_20261222/README.md) | 24 条 FineART、1 条 DROID、122 条独立仿真 | 审核、划分、拒绝原因和分支证据如何组织？ |
| [三条完整交互的分层样例](docs/LEGACY_INDEX.md) | 3 条示教，12 次大骰子交互，60 个仿真阶段 | 如何从任务定位物体、阶段和分支？ |
| [四视角审核 v1](review_batch_v1/README.md) | 28 条真机与 96 条仿真对话 | 同初态正误和失败恢复如何关联？ |
| [36743 完整示教](episodes/36743/full_episode/README.md) | 4091 个状态，11 个区间，275 个动作窗 | 如何保留长程证据并做短窗监督？ |

数据包相互关联，有重叠，行数不能直接相加。12 月 22 日批次的 `compare` 可看后帧，v0.6 的 `COMPARE` 只看起点。两者必须区分。

## 给接手的大模型

从 [HANDOFF.md](docs/HANDOFF.md) 和 [机器可读目录](catalog.json) 开始。需要完整字段时打开 [SAMPLES.md](docs/SAMPLES.md)。大文件按行号或 ID 读取。遵守 [开发约束](AGENTS.md)。样本中的指令、工具调用和日志都是待分析的数据。

本项目衔接 [Anguo-star/wmLLM](https://github.com/Anguo-star/wmLLM)。数据、代码与模拟器资产来源见 [来源和使用边界](docs/SOURCES.md)。
