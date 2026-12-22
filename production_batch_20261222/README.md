# 2026-12-22 统一 Schema 实际生产批次

全部数据来源和格式的样本检查请看 [全格式 Markdown 目录](../all_formats_samples_20261222/README.md)。本页仅为首批生产数据。

本批为真实读取和实际仿真执行产生的 **147 条待审记录**，不是合成占位数据。37/37 个生产作业成功，断点恢复未重算已完成作业。新增目录独立于历史 `review_batch_v1`，两套格式不可直接混合训练。

[直接看图文样例](SAMPLES.md) · [验收报告](REPORT.md) · [统一记录](release/records.jsonl) · [Schema](schema/wm_sample_v1.schema.json) · [审计统计](evidence/audit_result.json) · [来源版本](provenance.json)

| 维度 | 数量 |
| --- | ---: |
| FineART 真机动作窗口 / DROID 真机比较窗口 | 24 / 1 |
| 新执行仿真记录 | 122 |
| FAST / SLOW 起始计划 / SLOW 恢复 | 62 / 24 / 6 |
| 反事实预测 / 事后比较 | 48 / 7 |
| 训练候选 / 验证候选 / 封存候选 | 88 / 44 / 15 |
| 审核批准训练导出 | 0 |

## 使用边界

**25 条真机记录全部阻断反事实。** 当前无法独立验证真实物体清单、场景位姿、接触重建及原动作回放，不能将独立仿真视为对应 FineART 真机任务。仿真明确标记 `sim_internal`，采用辅助物理机制，不声明真机等价。五个真实物体仅建模三个等情况不得绕过覆盖门控。

全部记录的 `review.status` 为 `pending`。`sft_candidates.jsonl` 是待审训练分区，`sft_train.jsonl` 为空；验证与封存记录不能混入训练。SLOW 的公开计划由规则生成，并非记录到的操作者或模型思考。仿真标签来自实际 EE 控制执行末态。恢复记录的 `task_success` 是恢复后续跑 C 的结果，`measured_after_state` 是恢复段 R 的即时末态。

本轮完成小批运行和可靠性验证，尚未验证百万级吞吐、多模态 tokenizer 预算或所有本地格式的语义适配；尚未进行 SFT/RL 训练。

## 文件与读取

- `release/`：原生产发布包逐字节复制，包括图像、标签证据、fork sidecar、全部分区及完整性清单。
- `release/records.jsonl`：每行一条 `wm_sample_v1`，含来源、分组、实体覆盖、观测、动作、分支、标签、审核和导出资格。
- `release/{sft,evaluation,sealed,review_only}_candidates.jsonl`：模型对话候选；训练候选的实际文件名是 `sft_candidates.jsonl`。
- `release/sft_train.jsonl`：本批为空，不将待审候选自动视为可训练数据。
- `release/assets/`：相对路径媒体和直接证据引用；记录和候选中的这些路径均相对于 `release/`。
- `SAMPLES.md`、`examples/*.md`：可直接在 GitHub 浏览的多视角图像、实际模型输入、监督输出和分支证据，涵盖 FAST、正常/反事实预测、SLOW Free/Sim、恢复和 DROID 比较。
- `evidence/`、`schema/`、`provenance.json`：验收统计、测试命令、统一 Schema 和生产版本；原始绝对路径保留作来源追踪，不是可移植媒体地址。

```bash
git clone https://github.com/yuhaoyan04/Lerobot.git
cd Lerobot
python3 production_batch_20261222/verify.py
python3 production_batch_20261222/render_samples_md.py
# 直接在 GitHub 或 Markdown 阅读器中打开 SAMPLES.md
```

`verify.py` 仅用 Python 标准库，核对发布文件摘要、147 条记录、直接媒体/标签/fork 引用、候选分区及前向图像隔离。完整 schema/物理语义和生产回归在原生产环境中验收，198 项测试通过；这不替代逐条独立语义复核。

## 来源与归属

FineART 来源为 Scale AI 与 Hugging Face LeRobot，原数据卡声明 `cc-by-4.0`。本批截取关键帧、生成动作窗口和统一元数据，原始数据归属不变：[FineART 数据卡](https://huggingface.co/datasets/lerobot/FineART) · [本地来源卡快照](upstream_data_cards/FineART.md)。

DROID 窗口取自 NVIDIA 转换的 `nvidia/Cosmos3-DROID/success`，原数据来自 DROID；本地来源卡声明 `openmdw-1.1`，应分别遵循上游条款，不能将本批混合来源一概标为 FineART 的许可：[Cosmos3-DROID 数据卡](https://huggingface.co/datasets/nvidia/Cosmos3-DROID) · [来源卡快照](upstream_data_cards/Cosmos3-DROID.md)。

仿真由本地 wmLLM 生产快照新执行，具体版本见 `provenance.json`。此次同步包含样本、媒体、Schema 与验收证据；不包含完整原始数据集、模型权重或生产器实现。
