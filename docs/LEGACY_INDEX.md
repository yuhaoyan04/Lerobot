> 此页保留 7001900 版导航和原有图文入口。最新短窗实验见 [项目首页](../README.md)。

# FineART 分叉空间推理数据集

## 全部本地格式样本检查

[查看全部来源与格式的 Markdown 目录](../all_formats_samples_20261222/README.md)：已覆盖原盘点的 **47 个来源根目录**，连同本地派生与格式变体共 **112 个检查点**，其中 107 个原始样本读取成功、1 个质量阻断、3 个空目录、1 个仅有分组元数据。包含 LeRobot v2/v3、Lance、HDF5、Parquet 内嵌图像、JSON/JSONL、TAR 图像包、SPAR BIN/DATA/NPY、Arrow、NPZ、CSV，以及工具调用、过程评分、VQA、数学/编程等语义。

| Hy 的 Lance 实际图像 | HDF5 cube 实际图像 | SPAR 二进制帧实际图像 |
| --- | --- | --- |
| ![Hy Lance](../all_formats_samples_20261222/assets/ba5ece486136d227747d16af5f7a7577981e84357dc1a758407b031606a1ea40.jpg) | ![HDF5 cube](../all_formats_samples_20261222/assets/38c952b38c8e52eaddd4781e0f165a8d71a771d1257804cf34572b653173c42b.png) | ![SPAR BIN](../all_formats_samples_20261222/assets/9af947e7d9277016731a47b6245d9384aa39b74374ce5e9395144b6cecc919d3.jpg) |

[按来源检查](../all_formats_samples_20261222/README.md#原有-47-个来源逐项覆盖) · [按格式检查](../all_formats_samples_20261222/README.md#按格式语义找样本) · [覆盖与问题统计](../all_formats_samples_20261222/validation.json)

这些是**从真实文件读取的原生格式检查样本**，不代表所有来源均已转成训练用 FAST/SLOW 或通过反事实物理验证。空目录、失效图片路径和内容混入工作日志的问题均明确标记。

## 2026-12-22 统一 Schema 生产批次

[批次入口与使用说明](../production_batch_20261222/README.md)新增 **147 条实际记录**：24 条 FineART 真机动作窗口、1 条 DROID 比较窗口和 122 条新执行的独立仿真记录。包含 FAST、SLOW、48 条反事实预测及恢复/比较证据，采用 `wm_sample_v1`，附图像、分支证据、校验清单和验收统计。

**全批待语义审核，正式训练导出为 0。真机场景重建尚未通过验收，25 条真机记录全部阻断对应反事实；仿真只声明 `sim_internal`，不声明与 FineART 真机场景等价。** [Markdown 图文样例](../production_batch_20261222/SAMPLES.md) · [统一记录](../production_batch_20261222/release/records.jsonl) · [训练候选](../production_batch_20261222/release/sft_candidates.jsonl) · [验收报告](../production_batch_20261222/REPORT.md)

### 实际样本预览

| 真机 FAST 当前帧 | 仿真正常动作结果 | 同一起点反事实结果 |
| --- | --- | --- |
| ![真机 FAST](../production_batch_20261222/release/assets/66b1c095215725271f1f0ebe41e3d4473214fdfac0a0d0fb4f75e8e8587e1024.jpg) | ![正常结果](../production_batch_20261222/release/assets/b47fc9bf69304be3b703eddf9bbf36f0b7085607eea599e603c1f0c489097ee7.jpg) | ![反事实结果](../production_batch_20261222/release/assets/09e24fe2e4372e30f341b4129205a9a55eb6fe2df27aa6095af685b2192b3ec8.jpg) |

[真机 FAST](../production_batch_20261222/examples/real_fast.md) · [正常预测](../production_batch_20261222/examples/predict_nominal.md) · [反事实预测](../production_batch_20261222/examples/predict_counterfactual.md) · [SLOW Free](../production_batch_20261222/examples/slow_free.md) · [SLOW Sim](../production_batch_20261222/examples/slow_sim.md) · [失败恢复](../production_batch_20261222/examples/recovery.md) · [DROID 比较](../production_batch_20261222/examples/droid_compare.md)

这份 SLOW 数据样例把真实示教与模拟器中的分叉轨迹放在同一条 episode 记录内。每条示教覆盖四枚大骰子。仿真依次完成靠近、抓取、搬入、释放和回位，为同一阶段的初始状态执行正常动作、错误动作，以及从错误结果出发的恢复动作。

共 3 条 episode、12 次物体交互、60 个阶段和 120 条反事实与恢复分支。导出 180 条结果预测样本和 120 条恢复样本。

## 人工审核批次 v1

[审核总览](../review_batch_v1/README.md)收录 **124 条样本**，包括 28 条真机 FAST 动作窗和来自 24 组实跑分叉的 96 条仿真对话。每组有四视角输入、正常与反事实结果、恢复后的回位结果及控制 JSON。每条样本另附两种等义措辞。

[一条完整样本与 Schema](../review_batch_v1/36743_integrated/README.md)可沿真机时间线审核四视角观察、训练对话和仿真恢复证据。

[36743](../review_batch_v1/36743/README.md) · [36746](../review_batch_v1/36746/README.md) · [36747](../review_batch_v1/36747/README.md) · [验收统计](../review_batch_v1/validation.json)

## 看样本

![正常抓取与夹空后恢复](../episodes/36743/grasp_fork.gif)

左列闭合夹爪并抬升，骰子高出起点约 131 mm。右列张着夹爪抬臂，骰子留在桌上。失败画面停留后，右列从同一失败状态下降、重新抓住并抬升。其他干预示例可看[横向偏离](../media/wrong_direction.gif)与[越过抓取点](../media/overshoot.gif)。

| Episode | 真实示教 | 连续正常仿真 | 仿真分叉与恢复 | JSON |
|---|---|---|---|---|
| 36743 | [真实片段](../episodes/36743/real_sequence.gif) | [四枚骰子](../episodes/36743/all_objects_nominal.gif) | [抓取样例](../episodes/36743/grasp_fork.gif) | [完整轨迹](../episodes/36743/episode.json) · [监督样本](../episodes/36743/examples.json) |
| 36746 | [真实片段](../episodes/36746/real_sequence.gif) | [四枚骰子](../episodes/36746/all_objects_nominal.gif) | [抓取样例](../episodes/36746/grasp_fork.gif) | [完整轨迹](../episodes/36746/episode.json) · [监督样本](../episodes/36746/examples.json) |
| 36747 | [真实片段](../episodes/36747/real_sequence.gif) | [四枚骰子](../episodes/36747/all_objects_nominal.gif) | [抓取](../episodes/36747/grasp_fork.gif) · [释放后撤离](../episodes/36747/release_recovery.gif) | [完整轨迹](../episodes/36747/episode.json) · [监督样本](../episodes/36747/examples.json) |

## 完整五阶段与联合监督

[第一枚骰子的五阶段图文样本](../episodes/36743/object_1_sample.md)展示真实画面和各阶段的一对正常、错误动作及恢复。[完整任务 JSON](../episodes/36743/object_1_sample.json)含真实交互和五个仿真阶段。每条联合记录含一条正常动作、一条错误动作和对应恢复。不同错误类型编成独立增广样本，共 120 条阶段记录。[三路完整任务对照 GIF](../episodes/36743/full_object_comparison/full_object_comparison.gif)显示正常、夹空后直接继续、夹空后恢复再继续。[任务与阶段粒度的调研和方案](../docs/hierarchical-slow.md)

## 完整真机 episode

[36743 的完整图文样本](../episodes/36743/full_episode/README.md)包含整段真实示教、全部九条放置指令、回位和开场，以及对应的机器人状态和动作。四个物体附仿真分叉审核；其余五条保留真机事实监督。

## 真机首帧与动作监督

[SLOW ACT 图文样本](../episodes/36743/real_start_slow_act.md)展示真机同帧输入与模型的控制 JSON 监督目标。第一枚骰子的 462 个真机原始动作被编码为 35 个控制窗口。[五阶段仿真推演审核](../episodes/36743/real_start_slow.md)保留相同仿真场景里的正误与恢复。跨域标签及物理执行仍待验证。

## 四视角反事实监督试点

[36743 四视角图文样例](../episodes/36743/guide_pilot/README.md)展示同一抓取初态的正常、偏移空抓及恢复。恢复后继续完成入框、释放和回位。样例包含可解码的双臂控制 JSON、独立的预测与恢复对话，以及五个无仿真对象片段的真机动作窗。

## 样本表达

- **真实示教**提供按物体交互切分的源视频、FineART 人工任务说明、定时关键帧和记录的本体轨迹。
- **PREDICT** 给定当前图像、本体状态与候选动作，预测物体和夹爪的位移、接触与容器关系，以及局部目标能否实现。
- **RECOVER** 给定实际失败末帧与本体状态，输出失败所触发的判据、专家纠正动作及经执行验证的结果。

[完整字段和带图片的抓取样例](../docs/slow-format.md)说明如何把 JSON 中的相对路径和动作键解析为训练输入。三个 episode 均为同一抓放任务族的试制样本。仿真使用适配后的控制与场景，真机和仿真按物体交互关联，各自保留原有时间轴。

## 来源

真机视频、状态和任务标注来自 Scale AI 与 Hugging Face LeRobot 共同发布的 FineART，许可为 CC BY 4.0。此处对公开数据做了片段截取、缩放、关键帧采样和重新编排，并新增模拟器轨迹与推理监督。原始数据卡记录了采集和标注来源。[FineART 数据卡](https://huggingface.co/datasets/lerobot/FineART) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
