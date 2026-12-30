# SLOW SFT v0.6 · 短窗口与成组反事实

`proposed` 通用接口，`validated` 范围限 [36743 的格式回归与抓取试验](../../../reports/slow_sft_v06.md)。[查看本地审核包](../../../data/derived/FineART/slow-sft-v0.6/review/manifest.json)。

## 文件与关联键

| 文件 | 每一行的含义 |
|---|---|
| `trajectory.jsonl` | 一个实际记录或模拟的动作窗口，含 before、action、after，供审计及上游轨迹读取。含答案和特权信息，禁止直接拼进提示 |
| `sft.jsonl` | 一道题。只有 messages 与 images。第一轮 system 描述协议，user 为相机占位行加一行 JSON，assistant 为单个 JSON 字符串。只监督 assistant。images 按占位出现顺序相对 JSONL 所在目录解析 |
| `lineage.jsonl` | 按 1 起始行号 line 对应 SFT，含 sample_id、kind、evidence、有序来源 window_id 列表、分组键、行摘要及 token 数。行摘要不含换行。ACT 历史在前，ROLLOUT2 按时间排序，COMPARE 按 A、B，RECOVER 按失败、恢复 |
| `rejects.jsonl` | 超限组的 ID 与各自长度。结构或物理证据校验失败时，整次导出中止，FAILED.txt 保留异常。只有成功输出 manifest.json 的包可审核 |
| `manifest.json` | 版本、UTC 编译时间、来源索引和摘要、字段来源、处理器、转换代码摘要、基线差异和拒绝统计。source 内的旧路径相对于 source_index 所在目录加 asset_root。layout_probe 指向本次另存的实验目录 |

## 统一窗口

- `schema_version=slow_sft_v0.6`。source_dataset、source_episode、source_interval 保留真实来源。真机区间是动作帧 [a,b)，仿真区间只标记关联的真机交互。episode_id 是轨迹标识，仿真负分支与恢复共用。window_id 在包内唯一。split_group 同时绑定真机、仿真、重编码和措辞变体。采集会话未知，整包 split 为 review_only。
- `environment=real|sim`。before/after 的 step 是源帧或组内 30 Hz 周期，time 为秒。真机检查 1 ms 的视频对齐容差。仿真 20 个积分子步为 1 周期，局部起点为 0，恢复从失败末态累计。images 为相机名到原编码图像的映射。真机高位单图，仿真高位、低位、左腕、右腕。短窗状态 state 是左右臂各自的 position_mm、quaternion_xyzw、carriage_mm。四元数模长误差小于 1e-5。末帧未提供 FK 时为 null，禁止补零。
- 坐标系 fineart_trossen_world，右基座原点，左基座在 Y=915 mm，Z 向上。动作协议 [fineart_trossen_v1](../../../configs/robots/fineart_trossen_v1.json) 的 ee_delta_mm_deg_v3。每窗 1–4 个同步步，首步相对观测，后续相对上一目标。左右臂顺序执行 rotate roll/pitch/yaw（0.1° 网格）、move x/y/z（0.1 mm）、grip（0.01 mm，单侧滑块 0–44 mm，正为张开），零项省略，整臂不变用 wait。step_ticks 正整数逐步配对，和等于 after.step 减 before.step。progress 固定 null，原标注放在 subtask，无标注为 null。
- initial_state_id 在真机是帧引用，仿真是积分态 SHA-256。仿真额外记录 fork_group_id、shared_start_sha256、parent_control_interval、干预 intervention、模型摘要、MuJoCo 版本、seed。无外生随机采样时 seed=null。intervention.tick 从 0 开始，旧组存名义与变更命令，恢复行继承组干预。新组 layout_pair 绑定两个布局，layout_dy_mm 记录相对父快照的目标位移，option 对应候选。两组共享前缀仅到父快照，组内两候选共享到动作开始。
- 仿真快照 pos_cm 是物体中心在命令坐标系下的厘米坐标。measurement 原始几何使用 MuJoCo 世界坐标，距离 m、速度 m/s 与 rad/s。goal_met 是指定连续末段的阶段判定；bilateral_contact 只描述末刻双侧接触。仿真未提供的真机物体结果保持 unknown。原始轨迹及未监督动作通过 source.real_trajectory 找回，仿真通过 run_json、fork_group_id、branch 或 probe.json 的 clip 和 trace.npz 找回。

## 训练投影

所有输入只读 mode、task、subtask、当前 state、action_profile、source_fps、command_frame、当前图和下表允许的补充字段。禁止分支角色、文件名、裁判、事后解释进入消息。动作包是 `{step_ticks,action:{progress,steps}}`。

| mode | 补充输入 | assistant 目标 |
|---|---|---|
| ACT | 可选 previous，限同段上一窗起点本体和动作包 | 下一窗动作包 |
| ROLLOUT2 | 无 | rollout 含两个动作包，每包加 predicted_change_mm，分左右臂，依次是该窗末减初的 XYZ 和滑块变化 |
| PREDICT | 一个 candidate 动作包 | stage_goal_met、failure_code、object_delta_mm、bilateral_contact、inside_bin_xy、floor_contact |
| COMPARE | candidates.A 和 B 两个动作包 | predictions.A 和 B 各同 PREDICT，choice 选局部目标达成者 |
| RECOVER | previous 含上次尝试前的本体和已执行动作包，当前图来自失败末态 | diagnosis、动作包字段和 check_next 验收条件 |

位移以 mm 表示，保留两位小数。failure_code 只接受 null（达成）、MISSED_GRASP（未抬升且无双侧接触）、RETAINED_GRASP（释放后仍双侧接触且无框底接触）。check_next 为 bilateral_contact_and_lift 或 stable_in_bin_without_robot_contact，表示待查条件。预测字段属于 predicted，监督值从独立执行证据 derived。所有状态出处与审核范围见 manifest.field_sources、trajectory 的时间和 lineage 的引用。

例如新布局第一题的 A 候选目标如下，位移只描述本次模拟。

```json
{"stage_goal_met":true,"failure_code":null,"object_delta_mm":[0.91,-0.25,125.58],"bilateral_contact":true,"inside_bin_xy":false,"floor_contact":false}
```

[可直接读的完整模型样本](../../../data/derived/FineART/slow-sft-v0.6/review/sft.jsonl) · [复现命令](../../../reports/slow_sft_v06.md#复现)
