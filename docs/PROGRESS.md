# 从示教回放到短窗反事实

核验于 2026-12-30。以下按研究问题整理。历史数据均引用已有记录，本次重新执行的范围见 [复现指南](REPRODUCE.md)。

## 1　先弄清记录的动作代表什么

`validated` 历史检查。FineART v3 有四路视频、双臂 14 维记录及带时间的指令。每臂六个关节角和一个夹爪滑块。FAST 工具检查时间戳、视频 PTS、跨文件边界，借助固定机器人几何把关节参考变成末端增量，再做回读。记录动作可能恰好等于下一行本体值，不能据此断言它是可闭环执行的底层驱动器信号。不能给异常采样率的片段强行套 30 Hz。

早期 183 条主检查加 32 条独立检查涉及 151 个任务类。215 个 episode 的覆盖、切段顺序和连续数组回读结果见 [校验摘要](../reports/evidence/final_validation.json) 与 [检查表](../reports/evidence/episode_replay_summary.csv)。这些检查评估记录和跟踪，物理泛化仍未知。代码入口包括 [源数据盘点](../tools/data/audit_fineart_inventory.py)、[动作转换](../tools/data/convert_fineart_actions.py)、[数值回读](../tools/data/check_fineart_action_roundtrip.py)。

## 2　从机械运动边界改为物体交互

`deprecated` 早期把 93 个微段直接作为高层推理单元。拼接能恢复整条轨迹，但细碎运动无法独立说明意图。[旧边界审计](../reports/evidence/old_phase_timing_audit.json) 记录了这个问题。

`validated` 36743 的连续真机记录有 4091 个状态和 4090 个带后继的动作。第 0 帧黑屏，末帧额外动作没有后继。源档案保留它们，监督覆盖 [1,4090)。开场、9 条放置指令、回位共 11 区间，切成 275 个动作窗。只有前四次大骰子交互存在适配场景。其余交互仍有真机事实监督。[完整 episode](../episodes/36743/full_episode/README.md) · [分层决策](hierarchical-slow.md)

一个物体交互可以用三个动作步骤描述意图。用于仿真验收时再细分为靠近、抓取、搬入、释放、回位五阶段。两种粒度各有用途。

## 3　为什么要保留两条时间轴

`validated` [严格重放审计](../source_action_replay_alignment.json) 对三条示教分别执行原动作、目标初始 X 偏移 ±2 mm 和直接指定关节四种检查。名义原动作在每个场景均为 0/4。即便关节跟踪接近，几何、初态、摩擦、夹爪接触与控制协议仍影响抓取。直接指定关节只能做运动学诊断。

适配支路改用对象中心控制，校正碰撞几何、阻尼、放置支撑与撤离次序，按接触与稳定性验收。以下是新控制的检查记录。每个场景均只覆盖四个已建模大骰子。

| 关联示教 | 适配任务检查 | 积分步接触与重演记录 |
|---|---|---|
| 36743 | [4/4](../reports/evidence/36743_r3/independent_validation.json) | [物体最大穿透约 0.423 mm](../reports/evidence/36743_r3/integration_validation.json) |
| 36746 | [4/4](../reports/evidence/36746_r3/independent_validation.json) | [约 0.642 mm](../reports/evidence/36746_r3/integration_validation.json) |
| 36747 | [4/4](../reports/evidence/36747_r2/independent_validation.json) | [约 0.928 mm](../reports/evidence/36747_r2/integration_validation.json) |

同一真机物体与仿真物体按交互关联，真机帧号和仿真周期独立计数。拟合参数和仿真渲染都不提供真实物体三维真值。三条轨迹没有覆盖其他任务族。

## 4　建立执行证据和恢复链

`validated` 早期五阶段档案覆盖 12 个交互、60 个阶段，给出 180 条 PREDICT 和 120 条 RECOVER 视图。[示例](slow-format.md) · [正常、失败直接继续、失败后恢复三路对照](../episodes/36743/full_object_comparison/full_object_comparison.gif)。动作数组和观测图像独立存储，避免把长轨迹整段放入提示。

[四视角审核 v1](../review_batch_v1/README.md) 进一步聚焦抓取和释放。24 个分叉包含横移错位 1 组、张爪抬升 11 组、闭爪后撤 12 组。每组有 ACT、两个 PREDICT 和 RECOVER。28 个真实物体入口只保留示教。语言改写只改变子任务措辞，同一物理样本的变体共享划分。模板质量与训练收益尚未评估。

## 5　同时推进多来源统一记录

`validated` 2026-12-22 的 [格式盘点](../all_formats_samples_20261222/README.md) 有 37 类格式变体、112 个检查点。107 个读取成功，1 个质量阻断、3 个空目录、1 个只有元数据。抽样可读不能推出本体、动作单位或标签含义兼容。

[统一批次](../production_batch_20261222/REPORT.md) 有 147 条待审记录。25 条真机记录全部阻断对应反事实，另有 122 条使用辅助机制的独立仿真记录。24 组续跑对照中，18 组只有恢复后续跑成功，6 组两种续跑都失败。失败证据需要保留。该批次与前述适配仿真机制不同，不能合并计算成功率。

## 6　让每条监督只承担一个问题

`validated` 新版把长轨迹、模型对话和逐行来源分开。现有 8 组各生成五条监督，补入 2 个布局的 4 个实跑结果与 2 条选择题。真机提供 275 条 ACT 和 119 条同物体的双窗推演。详见 [v0.6 实验报告](../reports/slow_sft_v06.md)。

`hypothesis` 下一轮在新场景中验证模型是否真的学到空间关系和时序反馈。建议先做同预算、组外、含遮图和动作基线的 SFT 对比，再考虑 RL 或奖励学习。成功必须来自独立可见、仿真判据或审核判断。尚无训练、真机干预或奖励有效性的证据。
