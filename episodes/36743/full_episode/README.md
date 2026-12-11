# FineART 36743 · 一条完整演示的全部物体交互

一个样本覆盖源录像的 **0–136.33 秒**，包含 **4091 帧真实机器人状态、4090 步有下一观测的源动作**。末帧附带的源动作单独保存在数组中。

[完整单样本 JSON](full_episode_sample.json) · [30 Hz 原始事实数组](real_episode_30hz.npz) · [真机 ACT 窗口 JSONL](real_episode_act_windows.jsonl)

![36743 从开场到回位结束的完整真实录像](real_full_episode.gif)

## 全部源区间

时间点沿用 FineART 的任务标注。后五条放置指令保留源物体描述，真实物体身份和位置尚未与仿真资产对应。开场和回位区间也保留在同一条记录里。

| 时间 | FineART 源描述 | 证据 | 起始 | 过程 | 结束 |
| --- | --- | --- | --- | --- | --- |
| 0.00–5.30 s | 开场未标注 | 真机事实 · 未标注 | ![开始](images/frame_00000.jpg) | ![过程](images/frame_00079.jpg) | ![结束](images/frame_00159.jpg) |
| 5.30–20.70 s | Put the right big violet dice into the green bin | 真机事实＋适配仿真审核 | ![开始](images/frame_00159.jpg) | ![过程](images/frame_00390.jpg) | ![结束](images/frame_00621.jpg) |
| 20.70–38.40 s | Put the big violet dice into the green bin | 真机事实＋适配仿真审核 | ![开始](images/frame_00621.jpg) | ![过程](images/frame_00886.jpg) | ![结束](images/frame_01152.jpg) |
| 38.40–54.60 s | Put the big orange dice into the green bin | 真机事实＋适配仿真审核 | ![开始](images/frame_01152.jpg) | ![过程](images/frame_01395.jpg) | ![结束](images/frame_01638.jpg) |
| 54.60–69.80 s | Put the big red dice into the green bin | 真机事实＋适配仿真审核 | ![开始](images/frame_01638.jpg) | ![过程](images/frame_01866.jpg) | ![结束](images/frame_02094.jpg) |
| 69.80–81.40 s | Put the green dice into the green bin | 真机事实 | ![开始](images/frame_02094.jpg) | ![过程](images/frame_02268.jpg) | ![结束](images/frame_02442.jpg) |
| 81.40–88.20 s | Put the violet dice into the green bin | 真机事实 | ![开始](images/frame_02442.jpg) | ![过程](images/frame_02544.jpg) | ![结束](images/frame_02646.jpg) |
| 88.20–95.20 s | Put the red dice into the green bin | 真机事实 | ![开始](images/frame_02646.jpg) | ![过程](images/frame_02751.jpg) | ![结束](images/frame_02856.jpg) |
| 95.20–102.90 s | Put the orange dice into the green bin | 真机事实 | ![开始](images/frame_02856.jpg) | ![过程](images/frame_02971.jpg) | ![结束](images/frame_03087.jpg) |
| 102.90–109.30 s | Put the yellow dice into the green bin | 真机事实 | ![开始](images/frame_03087.jpg) | ![过程](images/frame_03183.jpg) | ![结束](images/frame_03279.jpg) |
| 109.30–136.33 s | Return to Home Position | 真机事实 | ![开始](images/frame_03279.jpg) | ![过程](images/frame_03684.jpg) | ![结束](images/frame_04090.jpg) |

## 控制监督

有可用起始画面的区间覆盖 **4089 步原始动作**，编为 **275 个观测窗口、1082 个双臂控制步**。每个窗口仅使用该时刻的真机图像、任务和机器人当前状态，每轮输出至多 4 步 ee_delta_mm_deg_v3 控制。开场未标注的窗口只使用总任务，子任务与进度标注保持为空。

首个可见画面为真机第 1 帧。第 0 帧是黑帧，其图像、状态和动作保留在事实记录中。首个 ACT 窗口从第 1 帧开始。第 159 帧起进入第一个有明确目标的监督窗口。

离线回读最大插值误差为 **2.002 mm** 末端平移、**1.488°** 末端旋转、**0.546 mm** 单侧夹爪滑块。Qwen3.5-9B 最长输出 **456 token**，视觉开销另计。

## 已建模的四次交互

可展开每个物体的五阶段对照。正常、错误和恢复来自已执行的适配仿真轨迹。原始真机动作的物理重放仍未通过验收，仿真分支用于审核。

<details>
<summary>Put the right big violet dice into the green bin</summary>

| 阶段 | 共享起点 | 正常末态 | 错误末态 | 恢复末态 |
| --- | --- | --- | --- | --- |
| 靠近并对准 · 横向偏离目标 | ![同起点](../images/ep36743_t1_approach_start.jpg) | ![正常](../images/ep36743_t1_approach_nominal.jpg) | ![错误](../images/ep36743_t1_approach_wrong_direction_wrong.jpg) | ![恢复](../images/ep36743_t1_approach_wrong_direction_repair.jpg) |
| 抓住并抬升 · 保持夹爪张开并抬臂 | ![同起点](../images/ep36743_t1_grasp_start.jpg) | ![正常](../images/ep36743_t1_grasp_nominal.jpg) | ![错误](../images/ep36743_t1_grasp_no_close_wrong.jpg) | ![恢复](../images/ep36743_t1_grasp_no_close_repair.jpg) |
| 搬入并下降 · 持物搬运途中折返 | ![同起点](../images/ep36743_t1_insert_start.jpg) | ![正常](../images/ep36743_t1_insert_nominal.jpg) | ![错误](../images/ep36743_t1_insert_wrong_destination_wrong.jpg) | ![恢复](../images/ep36743_t1_insert_wrong_destination_repair.jpg) |
| 在框底释放 · 未松手便重新抬升 | ![同起点](../images/ep36743_t1_release_start.jpg) | ![正常](../images/ep36743_t1_release_nominal.jpg) | ![错误](../images/ep36743_t1_release_lift_before_release_wrong.jpg) | ![恢复](../images/ep36743_t1_release_lift_before_release_repair.jpg) |
| 撤离并回位 · 撤离后向框边折返 | ![同起点](../images/ep36743_t1_return_start.jpg) | ![正常](../images/ep36743_t1_return_nominal.jpg) | ![错误](../images/ep36743_t1_return_reverse_after_withdrawal_wrong.jpg) | ![恢复](../images/ep36743_t1_return_reverse_after_withdrawal_repair.jpg) |

</details>

<details>
<summary>Put the big violet dice into the green bin</summary>

| 阶段 | 共享起点 | 正常末态 | 错误末态 | 恢复末态 |
| --- | --- | --- | --- | --- |
| 靠近并对准 · 提前停住，未到抓取点 | ![同起点](../images/ep36743_t2_approach_start.jpg) | ![正常](../images/ep36743_t2_approach_nominal.jpg) | ![错误](../images/ep36743_t2_approach_undershoot_wrong.jpg) | ![恢复](../images/ep36743_t2_approach_undershoot_repair.jpg) |
| 抓住并抬升 · 从目标退开后闭夹 | ![同起点](../images/ep36743_t2_grasp_start.jpg) | ![正常](../images/ep36743_t2_grasp_nominal.jpg) | ![错误](../images/ep36743_t2_grasp_off_target_close_wrong.jpg) | ![恢复](../images/ep36743_t2_grasp_off_target_close_repair.jpg) |
| 搬入并下降 · 持物搬运途中折返 | ![同起点](../images/ep36743_t2_insert_start.jpg) | ![正常](../images/ep36743_t2_insert_nominal.jpg) | ![错误](../images/ep36743_t2_insert_wrong_destination_wrong.jpg) | ![恢复](../images/ep36743_t2_insert_wrong_destination_repair.jpg) |
| 在框底释放 · 未松手便重新抬升 | ![同起点](../images/ep36743_t2_release_start.jpg) | ![正常](../images/ep36743_t2_release_nominal.jpg) | ![错误](../images/ep36743_t2_release_lift_before_release_wrong.jpg) | ![恢复](../images/ep36743_t2_release_lift_before_release_repair.jpg) |
| 撤离并回位 · 撤离后向框边折返 | ![同起点](../images/ep36743_t2_return_start.jpg) | ![正常](../images/ep36743_t2_return_nominal.jpg) | ![错误](../images/ep36743_t2_return_reverse_after_withdrawal_wrong.jpg) | ![恢复](../images/ep36743_t2_return_reverse_after_withdrawal_repair.jpg) |

</details>

<details>
<summary>Put the big orange dice into the green bin</summary>

| 阶段 | 共享起点 | 正常末态 | 错误末态 | 恢复末态 |
| --- | --- | --- | --- | --- |
| 靠近并对准 · 横向偏离目标 | ![同起点](../images/ep36743_t3_approach_start.jpg) | ![正常](../images/ep36743_t3_approach_nominal.jpg) | ![错误](../images/ep36743_t3_approach_wrong_direction_wrong.jpg) | ![恢复](../images/ep36743_t3_approach_wrong_direction_repair.jpg) |
| 抓住并抬升 · 保持夹爪张开并抬臂 | ![同起点](../images/ep36743_t3_grasp_start.jpg) | ![正常](../images/ep36743_t3_grasp_nominal.jpg) | ![错误](../images/ep36743_t3_grasp_no_close_wrong.jpg) | ![恢复](../images/ep36743_t3_grasp_no_close_repair.jpg) |
| 搬入并下降 · 持物搬运途中折返 | ![同起点](../images/ep36743_t3_insert_start.jpg) | ![正常](../images/ep36743_t3_insert_nominal.jpg) | ![错误](../images/ep36743_t3_insert_wrong_destination_wrong.jpg) | ![恢复](../images/ep36743_t3_insert_wrong_destination_repair.jpg) |
| 在框底释放 · 未松手便重新抬升 | ![同起点](../images/ep36743_t3_release_start.jpg) | ![正常](../images/ep36743_t3_release_nominal.jpg) | ![错误](../images/ep36743_t3_release_lift_before_release_wrong.jpg) | ![恢复](../images/ep36743_t3_release_lift_before_release_repair.jpg) |
| 撤离并回位 · 撤离后向框边折返 | ![同起点](../images/ep36743_t3_return_start.jpg) | ![正常](../images/ep36743_t3_return_nominal.jpg) | ![错误](../images/ep36743_t3_return_reverse_after_withdrawal_wrong.jpg) | ![恢复](../images/ep36743_t3_return_reverse_after_withdrawal_repair.jpg) |

</details>

<details>
<summary>Put the big red dice into the green bin</summary>

| 阶段 | 共享起点 | 正常末态 | 错误末态 | 恢复末态 |
| --- | --- | --- | --- | --- |
| 靠近并对准 · 提前停住，未到抓取点 | ![同起点](../images/ep36743_t4_approach_start.jpg) | ![正常](../images/ep36743_t4_approach_nominal.jpg) | ![错误](../images/ep36743_t4_approach_undershoot_wrong.jpg) | ![恢复](../images/ep36743_t4_approach_undershoot_repair.jpg) |
| 抓住并抬升 · 从目标退开后闭夹 | ![同起点](../images/ep36743_t4_grasp_start.jpg) | ![正常](../images/ep36743_t4_grasp_nominal.jpg) | ![错误](../images/ep36743_t4_grasp_off_target_close_wrong.jpg) | ![恢复](../images/ep36743_t4_grasp_off_target_close_repair.jpg) |
| 搬入并下降 · 持物搬运途中折返 | ![同起点](../images/ep36743_t4_insert_start.jpg) | ![正常](../images/ep36743_t4_insert_nominal.jpg) | ![错误](../images/ep36743_t4_insert_wrong_destination_wrong.jpg) | ![恢复](../images/ep36743_t4_insert_wrong_destination_repair.jpg) |
| 在框底释放 · 未松手便重新抬升 | ![同起点](../images/ep36743_t4_release_start.jpg) | ![正常](../images/ep36743_t4_release_nominal.jpg) | ![错误](../images/ep36743_t4_release_lift_before_release_wrong.jpg) | ![恢复](../images/ep36743_t4_release_lift_before_release_repair.jpg) |
| 撤离并回位 · 撤离后向框边折返 | ![同起点](../images/ep36743_t4_return_start.jpg) | ![正常](../images/ep36743_t4_return_nominal.jpg) | ![错误](../images/ep36743_t4_return_reverse_after_withdrawal_wrong.jpg) | ![恢复](../images/ep36743_t4_return_reverse_after_withdrawal_repair.jpg) |

</details>

[四枚已建模骰子的连续正常仿真](../all_objects_nominal.gif) · [原始动作重放审计](../../../source_action_replay_alignment.json)
