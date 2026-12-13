# FineART 人工审核批次 v1

包含 **124 条规范样本**。其中 28 条是真机示教的 FAST 动作窗，96 条来自 24 组适配仿真分叉。正例、反事实和恢复均实际执行。每个分叉配一个负例。

[一条完整样本与字段说明](36743_integrated/README.md)将 36743 的真机时间线、训练输入输出及四视角审核证据合并在一页。

| 审核页 | 源轨迹帧数 | 真机动作窗 | 其中仅事实回退 | 仿真分叉 |
| --- | ---: | ---: | ---: | ---: |
| [36743](36743/README.md) | 4091 | 9 | 5 | 8 |
| [36746](36746/README.md) | 5530 | 11 | 7 | 8 |
| [36747](36747/README.md) | 5814 | 8 | 4 | 8 |

## 数据与审核证据

- [真机 FAST](sft_chat_real.jsonl) · [仿真 ACT、PREDICT、RECOVER](sft_chat_sim_preview.jsonl)
- [阶段分叉索引](fork_groups.jsonl) · [图像、阶段状态与动作轨迹引用](world_state_records.jsonl)
- [同义措辞预览](sft_chat_wording_preview.jsonl) · [每条的两个候选措辞](language_variants.jsonl) · [验收统计](validation.json)
- [完整任务轨迹与五阶段证据](../episodes/36743/full_episode/README.md) · [样本规范](https://github.com/Anguo-star/wmLLM/blob/c24f404c2c07d26c2b5adeec07068d177e28106d/reports/counterfactual_sim_data_guide.md)

仿真分叉覆盖每条示教四个已建模物体的抓取与释放。各组从原适配轨迹对应的阶段断点起步。正常和恢复均实际续跑到稳定入框，后续路径用于审核。真机原动作与适配仿真的跨域重放仍未通过。仿真物体名称依据渲染画面，真机侧使用原始标注。例如 36746 的首枚真机橙色骰子在当前仿真资产里显示为红色。语言改写沿用同一物理样本 ID，按版本择一使用。最长回答为 424 token，图像输入开销另计。

释放失败使用 stalled_or_noop 和 RETAINED_GRASP 表达。结果码按指南生成，正式入库需统一与上游状态配置的映射。
