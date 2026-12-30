# 工具索引

优先运行 [复现指南](../docs/REPRODUCE.md) 的小样本命令。这里按数据流列出职责。交接检查和 v0.6 审核离线可用，旧阶段工具保留研究过程及其原有接口。

| 工作 | 入口 | 依赖边界 |
|---|---|---|
| 盘点、查看原文 | [verify_handoff.py](verify_handoff.py)、[show_sample.py](show_sample.py) | 标准库 |
| 窗口归一、来源校验 | [fineart_sft_source.py](data/fineart_sft_source.py)、[fineart_action_protocol.py](data/fineart_action_protocol.py)、[robot_profile.py](data/robot_profile.py) | 读取已发布档案与机器人版本 |
| 训练视图、计量、重建审核页 | [slow_sft.py](data/slow_sft.py)、[export_slow_sft.py](data/export_slow_sft.py)、[review_slow_sft.py](data/review_slow_sft.py) | 只有重新计量需要本地 Qwen 处理器 |
| 四分支物理重放 | [replay_layout_pair.py](simulation/replay_layout_pair.py) | 随库模型和轨迹，MuJoCo 3.3.7，无渲染 |
| 原始双布局生成 | [probe_slow_layout_pair.py](simulation/probe_slow_layout_pair.py)、[run_fineart_batch_forks.py](simulation/run_fineart_batch_forks.py) | 需原研究目录的适配运行、初始姿态、策略档案、IK 和渲染环境 |
| 原始示教到动作 | [audit_fineart_inventory.py](data/audit_fineart_inventory.py)、[read_fineart_segment.py](data/read_fineart_segment.py)、[convert_fineart_actions.py](data/convert_fineart_actions.py)、[export_fineart_full_episode.py](data/export_fineart_full_episode.py) | 源 Parquet、视频、官方机器人几何、Pinocchio 及当期 wmLLM |
| 切段、原子动作和阶段 | [segment_fineart_full_episode.py](data/segment_fineart_full_episode.py)、[fineart_semantic_phases.py](data/fineart_semantic_phases.py)、[fineart_atomic_recipe.py](data/fineart_atomic_recipe.py) | 原始帧、信号、接触及阶段配方 |
| 原动作诊断与任务适配 | [check_fineart_source_action_replay.py](simulation/check_fineart_source_action_replay.py)、[retarget_fineart_complete_tasks.py](simulation/retarget_fineart_complete_tasks.py)、[verify_fineart_complete_replay.py](simulation/verify_fineart_complete_replay.py) | 需源场景、轨迹和原实验目录 |
| 旧版合同、归档和审核包 | [slow_contract.py](data/slow_contract.py)、[slow_linked_contract.py](data/slow_linked_contract.py)、[compile_fineart_slow_fork_views.py](data/compile_fineart_slow_fork_views.py)、[package_fineart_batch_review.py](data/package_fineart_batch_review.py)、[export_fineart_integrated_review.py](data/export_fineart_integrated_review.py) | 按各脚本 --help 准备输入，旧版不作为新版默认生成器 |

上游 FAST 的构建脚本依赖既有运行环境，训练接口和生产系统分别留在上游。对冻结数据重做实验时选择独立输出目录。需要改标签语义时先记录方案、冻结比较组并保留失败记录。
