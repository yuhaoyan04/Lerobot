## Schema 与字段字典

本页固定 `fineart_integrated_review_v1`。对象里保留模型真正读取的行和供人复核的证据。读取任意照片时，将照片路径拼到 `asset_root`。这个目录是当前审核包的根，路径也适用于下载后的目录结构。

### 整条 episode 与真实时间线

| 字段 | 类型与含义 |
| --- | --- |
| `schema_version` | 字符串。单条合并样本的版本，与动作或世界状态协议独立。 |
| `asset_root` | 字符串。相对于 `sample.json` 所在目录的资产根。样本中出现的所有文件路径都以此为基准。 |
| `episode`、`split_group`、`task` | 真实示教 ID、同源划分组、整条任务名称。来自同一 episode 的真机行、仿真分叉和措辞变体归入同一组。 |
| `camera_order` | 四张图对应的相机顺序。依次为 `cam_high`、`cam_low`、`cam_left_wrist`、`cam_right_wrist`。分辨率 640×360。 |
| `source.dataset`、`source.source_manifest_sha256` | 数据集及固定来源清单摘要。 |
| `source.source_fps`、`source.source_state_count`、`source.source_action_count_with_next_observation`、`source.first_observable_frame` | 真机时钟、记录帧数、能和下一帧配对的动作数、首个可用图像帧。第 0 帧仍保留在完整轨迹中，模型视图从首个可用观测起。 |
| `source.real_trajectory` | `record_index` 是完整的原始区间和动作索引。 `trajectory_npz` 与 `trajectory_sha256` 是原始数组路径和摘要。 `video_gif` 是连续真机预览。 `legacy_act_jsonl` 和 `legacy_act_count` 指既有单视角动作投影及行数。 `terminal_action_policy` 记录无下一帧的末条动作如何归档。 |
| `source.adapted_simulation` | `scope` 记录适配仿真范围，`raw_real_replay_passed` 记录真机原动作重放验收结果。 `run_json` 保存细粒度判据与执行记录，`trace_npz` 和 `trace_sha256` 保存轨迹及摘要。 `mujoco_version`、`model_sha256`、`guide_revision` 固定仿真版本、模型、指南。 `physics_substeps_per_control_tick` 是一个 30 Hz 控制周期的内部积分步数。 |
| `timeline[].segment_id`、`role` | 连续时间线区间 ID 和语义角色。角色包括开场、物体交互、回位及末尾。 |
| `timeline[].source_action_interval`、`source_state_interval` | 均为左闭右开索引。动作范围 `[a,b)` 对应状态范围 `[a,b+1)`，其中帧 `b` 是区间最终观察。真机索引按源 30 Hz 时钟。 |
| `timeline[].source_annotation` | FineART 人工标注。 `text` 是原句，`timestamp_s`、`frame` 是标注起点，`source` 是标注来源。没有标注时为 `null`。 |
| `timeline[].real_observations[]` | `role` 为入口、中点或末态，`frame` 是源帧号，`timestamp_s` 是源时间，`images` 为同一源帧的四视角。中点按区间采样，人工查看时可据此判断画面。 |
| `timeline[].legacy_window_count` | 完整单视角归档在该区间的窗口数。四视角版在每个物体区间选一个动作窗。 |
| `timeline[].fast` | 有四视角动作窗时包含 `source_action_window`、`turn` 与 `wording_alternatives`。前者是真机动作标签覆盖范围，`turn` 是训练样本原行，后者是两种只改子任务措辞的候选。开场和末尾在这一版为 `null`。 |
| `timeline[].simulation_status`、`simulation_stages` | `adapted_simulation_review_only` 表示该物体有适配仿真审核，`fact_only` 表示只保存真机记录。后者的仿真阶段数组为空。 |

真实轨迹 NPZ 包含 `states`（4091×14）、`actions_with_next_observation`（4090×14）、`terminal_action_without_next_observation`（14 维），以及对齐的 `timestamps_s` 和 `frame_indices`。双臂各有六个关节角与一个单侧夹爪滑块读数，源关节和滑块分别用 rad 和 m。控制聊天中的双臂末端状态通过已固定的机器人几何做正运动学转换。

### 仿真分叉、图片与物理证据

| 字段 | 类型与含义 |
| --- | --- |
| `stage`、`fork_group_id`、`object_name`、`active_arm` | 局部阶段、同初态分叉标识、按仿真画面命名的物体和执行臂。当前可执行分叉覆盖抓取与释放。 |
| `parent_control_interval` | 原适配轨迹中该阶段对应的左闭右开控制索引。它只标识断点来源。新分叉时长以自己的动作时间表为准。 |
| `intervention` | 实际执行的单个错误动作类型。包括错误横移、张爪抬升、闭爪后撤。每阶段保留一个负例。 |
| `goal_predicate`、`goal_consecutive_ticks` | 判定条件与需连续满足的控制周期数。抓取检查双侧夹持和至少 0.03 m 抬升；释放检查投影在框内、框底支撑、夹爪与物体脱离及线速度和角速度上限。谓词值使用 `min` 或 `max` 边界，速度字段分别以 m/s、rad/s 计。 |
| `snapshots` | 六个命名状态。共同起点、正常末态、反事实末态、恢复末态、正常续跑后、恢复续跑后。 |
| `snapshots.*.checkpoint_sha256`、`images`、`robot_state` | MuJoCo 完整积分状态摘要、同一模拟时刻的四张图、该时刻实际末端状态。用摘要校验同初态和恢复承接。 |
| `snapshots.*.object_pos_cm`、`held_by` | 目标物体中心 XYZ，单位 cm。某臂两侧夹指同时接触时记为该臂，`none` 代表未观测到双侧夹持。 |
| `snapshots.*.inside_bin_xy_extent`、`supported_by_bin_floor` | 物体水平投影位于框内边界、与框底发生支撑接触。闭爪后撤时可仍满足前者，同时失去后者。 |
| `branches` | `nominal`、`negative`、`recovery` 三段实际执行。 `from` 和 `to` 取自 `snapshots`，`executed_ticks` 是 30 Hz 控制周期数，`stage_goal_met` 为物理判定。 |
| `branches.*.trace_keys` | 四个轨迹数组键。 `controls_key` 是已执行关节目标，`qpos_key` 和 `qvel_key` 是仿真位置与速度轨迹，`end_state_key` 是可恢复的积分末态。数组位于 `source.adapted_simulation.trace_npz`。 |
| `continuation` | 正常及恢复的后续验证。 `stages` 是依次执行的阶段，`end_snapshot` 指回位后的快照，`passed` 表示各后续阶段均通过了物理判据。 |
| `training_turns`、`wording_alternatives` | 四条实际训练格式行，顺序为 ACT、正常 PREDICT、反事实 PREDICT、RECOVER。两种替换句共享对象、执行臂和物理标签，正负侧成对采用同一措辞。 |

### 加载给模型的行

| 字段 | 类型与含义 |
| --- | --- |
| `sample_id`、`sample_type`、`scene_id`、`split_group` | 训练行 ID、训练任务类型、场景 ID、同源划分键。任务类型包括 `fast_real`、`fast_real_fallback`、`slow_start_plan`、`counterfactual_predict`、`slow_perturbation_replan`。 |
| `visual_domain`、`fork_group_id`、`branch_type`、`cot_style` | 真机 `real` 或仿真 `sim`。仿真有分叉 ID，PREDICT 用 `nominal` 或 `counterfactual` 标识候选角色。ACT/RECOVER 的 `cot_style` 是 `free`，FAST 为 `fast`。这些顶层字段用于组织样本。 |
| `images`、`messages[]` | 真实或仿真当前观测的四张图。消息条目含 `role` 和 `content`，依次为 `system` 协议、`user` 输入及 `assistant` 目标。 `user.content` 前四行是相机标签与 `<image>`，最后一行是 JSON。 |
| `user.content.task`、`subtask` | 全局任务与当前局部目标。语言增广只替换 `subtask` 文字。 |
| `user.content.state.left/right` | 同时刻双臂本体。 `position_mm` 是末端 XYZ，`quaternion_xyzw` 是无量纲单位四元数的四项，`carriage_mm` 是单侧滑块位移，0–44 mm，增大为张开。 |
| `action_profile`、`command_frame`、`position_unit` | `action_profile` 含 `protocol_id`、`profile_id`、`encoding_profile_id`，分别标识动作语法、机器人配置和数值编码。位移用 mm，动作世界轴为 `fineart_trossen_world`，右基座为原点，左基座在 Y=915 mm。 |
| `control.source_fps`、`control.step_ticks` | 执行时钟与各动作步持续周期数。逐项对应动作 `steps`，总时长为周期数之和除以频率。 |
| `candidate`、`object_frame` | PREDICT 输入专用字段。传入一个可解码的候选动作和物体预测结果坐标系。 |
| `assistant.progress`、`steps[].left/right` | 控制动作 JSON。 `progress: null` 表示这条记录未给可见进度文字。每步两臂同步，各臂按旋转、平移、夹爪顺序给命令。 `rotate` 用 0.1 度步进，`move` 用 0.1 mm，`grip` 用 0.01 mm，`wait` 维持该臂目标。首步相对当前姿态，后续步相对上一目标。 |
| `<think>…</think>` | SLOW ACT 与 RECOVER 的简短诊断和动作检查，随后是完整的数值控制 JSON。FAST 直接输出控制 JSON。 |
| `assistant.outcome_category`、`failure_code`、`stage_goal_met` | PREDICT 输出。 `progressed` 表示推进，`missed_grasp` 表示空抓，`stalled_or_noop` 在本版表示释放目标停滞。失败码示例为 `MISSED_GRASP`、`RETAINED_GRASP`，成功时为 `null`。布尔值记录实际阶段判定。 |
| `assistant.after_state.object_frame`、`objects[]` | 物体预测目标坐标系与对象列表。每个对象含 `name`、`pos_cm`、`held_by`、`inside_bin_xy_extent`、`supported_by_bin_floor`。PREDICT 位置按 0.1 cm 量化，审核快照保留到 0.001 cm。 |

### 审核边界

真机中间帧与末帧保留源时钟，可和完整真机轨迹对照。仿真帧只按物体交互关联各段。原始真机动作在该适配场景中的物理重放仍未通过，因此真机 FAST 的监督仅来自记录的真实动作，仿真对话保留单域。缺少仿真资产的五次真机交互沿时间线完整保留了四视角审核图与事实动作。

单条样本覆盖整条示教，内嵌的是已发布审核批次中的四视角监督行。275 条旧版单视角窗口与连续 30 Hz 数据保存在原始归档中。仿真单域续跑用于证明恢复后能入框与回位。两套阶段断点对应已验收的适配轨迹，独立于真机帧编号。释放失败采用指南结果词，当前的上游 `world_state_v1` 配置映射仍待统一。每条控制、结果及源文件均可从本页的 JSON 追溯到原证据。
