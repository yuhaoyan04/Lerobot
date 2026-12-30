# 分层复现与核验范围

2026-12-30 · 对应 yuhaoyan04/Lerobot 基线 7001900。所有命令在仓库根目录执行。使用独立虚拟环境，保留样本相对路径，无需准备真机或执行训练。

## 设计记录

`proposed` 增加只读的四分支重放检查。使用已发布的积分态、14 维关节目标与锁定的 MuJoCo 模型，对每个周期核对 qpos、qvel 和末态，并独立检查末三周期双侧接触、抬升 30 mm。两个布局内的候选共享完整起点，跨布局只改变目标 Y。验收范围仅覆盖冻结布局和这四条控制序列，不能推出真实接触、整项任务成功或任意规划器鲁棒性。复核工具不写入标签，也不触发批量运行。

## A　只读完整性核验

`validated` Python 3.10.12。以下检查只用标准库。校验器不加载原始 FineART、不连接外部服务、不执行数据中的工具或命令。

```bash
python tools/verify_handoff.py
python tools/show_sample.py 437 --inputs-only
python tools/show_sample.py 440
```

预期依次报告 47 个来源根、112 个格式检查点，统一批次 790 个清单文件与 147 条记录，v1 的 124 行和 24 个分叉，以及新版 303 窗与 440 行。它复核已记录的 token 上限。复算需要 D。旧批次可单独运行 `python production_batch_20261222/verify.py`。

## B　重建所有对话和样例

`validated` 无需 Qwen、GPU、MuJoCo。已有依赖可跳过环境创建。只将新结果写到 runs 下的新目录。

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements/review.txt
python validate.py
python -m pytest -q tests
mkdir -p runs
out=$(mktemp -d runs/check-XXXXXX)
d=data/derived/FineART/slow-sft-v0.6
python tools/data/review_slow_sft.py "$d/review" --html "$out/review.html"
python tools/show_sample.py --markdown > "$out/SAMPLES.md"
cmp docs/SAMPLES.md "$out/SAMPLES.md"
```

旧版检查预期合计 60 阶段、120 个反事实、180 个预测、120 个恢复。9 项测试检查文档链接、目录、读取、样例同步、时间边界、图像可见性、超限整组拒绝、布局翻转和异常输入。审核脚本从保存的窗口重新计算每个模型视图，逐行对照 SFT、索引和图像摘要。可离线打开新 HTML 或[现成页面](../data/derived/FineART/slow-sft-v0.6/review.html)。

## C　独立重放两布局四条控制

`validated` Linux x86_64，Python 3.10、MuJoCo 3.3.7。只需附带的编译场景与 4 条轨迹。关闭图形上下文，不需要显示器、显卡或模型。

```bash
python -m pip install -r requirements/replay.txt
MUJOCO_GL=disable python tools/simulation/replay_layout_pair.py
```

预期顺序为 A 成功、B 失败、A 失败、B 成功。成功高度变化为 +125.58、+125.51 mm。该工具检查全部 504 个控制周期的关节位置与速度，核对积分末态摘要并重算双侧接触和高度。使用严格相等；其他平台若数值漂移，应记录工具指出的首个不同周期，不能直接放宽阈值。此路径重演已保存的控制，未从原始视频重新拟合场景。

## D　重新编译对话、图片与 token 统计

`validated` Linux x86_64、Python 3.11，transformers 5.12.1、tokenizers 0.22.2、PyTorch 2.8.0、torchvision 0.23.0、NumPy 1.26.4、Pillow 13.0.0。建议独立使用 Python 3.11 环境。设置 MODEL_DIR 为已有的 Qwen3.5-9B 本地目录，需含 tokenizer、处理器配置、模型配置和 chat_template.jinja。无需加载模型权重。程序不会在线补文件。

```bash
python3.11 -m venv .venv-export
. .venv-export/bin/activate
python -m pip install -r requirements/export.txt
mkdir -p runs
out=$(mktemp -d runs/export-XXXXXX)
d=data/derived/FineART/slow-sft-v0.6
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python tools/data/export_slow_sft.py \
  --source review_batch_v1/36743_integrated/sample.json \
  --model "${MODEL_DIR:?set MODEL_DIR to the local Qwen3.5-9B directory}" \
  --probe "$d/probe40" --budget 3072 --out "$out/review"
for f in sft.jsonl lineage.jsonl trajectory.jsonl rejects.jsonl; do
  cmp "$d/review/$f" "$out/review/$f" || exit 1
done
python tools/data/review_slow_sft.py "$out/review" --html "$out/review.html"
```

同版本输入预计得到 440 行、P95 1449、最大 1573、零拒绝。省略 --probe 只导出旧分叉与真机共 434 行。manifest 的生成时间不参与逐字节比较。改小预算后出现拒绝记录时不要对不完整数据调用完整图文页校验。旧档案变更会触发输入锁错误，需另建版本并保留旧基线。

## E　可选的 wmLLM 接口检查

`validated` 指定的上游窗口接口。将 WMLLM_ROOT 设为本地 wmLLM 工作树。检查开启后会导入该工作树中的 Python 模块。

```bash
git -C "$WMLLM_ROOT" rev-parse HEAD
mkdir -p runs
out=$(mktemp -d runs/interface-XXXXXX)
PYTHONPATH="$WMLLM_ROOT" python tools/data/review_slow_sft.py \
  data/derived/FineART/slow-sft-v0.6/review --upstream --html "$out/check.html"
```

核验版本为 a30cf5122fd3d74c3a0aaab2bbed903caee740bc。预期 Verified 303 windows, 440 samples。此检查不验证训练器或执行任意机器人命令。

## 外部依赖边界

原始数据集、已有生产作业的完整环境与本地代码快照、早期参数搜索中间态及几何资产不在本仓库。相应入口见 [工具说明](../tools/README.md)。本包可离线复核样本并重放新增四分支，不能仅凭本包从原视频完整再生产所有历史批次。原生产环境报告的 198 个测试为历史记录，见 [测试证据](../production_batch_20261222/evidence/test_result.txt)。

## 审核记录

本次交接在 7001900 的独立工作树中复核原数据，使用相同处理器重新导出。与工作区的 440 行对话、303 个窗口、逐行索引、拒绝表及所有审核图片逐字节比较通过。manifest 的唯一差异为构建时间和来源索引路径。只读脚本通过 47 个来源与 112 个检查点、147 条统一记录、124 条四视角记录、440 条短窗的检查。原 3 条 episode 检查通过。新增重演实测四条控制的 504 个周期一致。该记录没有将历史的 198 个生产回归测试计入本次运行。
