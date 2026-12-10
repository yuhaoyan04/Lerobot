# FineART 36743 · 第一枚骰子的完整五阶段数据

任务是把右侧大紫色骰子放进容器，释放后让机械臂回位。数据包括一段真实示教、五条连续正常仿真阶段、十条同起点反事实及对应的十条恢复轨迹。

[完整结构化 JSON](object_1_sample.json) · [带状态证据和数组键的轨迹 JSON](episode.json) · [完整 30 Hz 动作与状态](trajectories.npz)

## 真实示教

源片段动作帧为 **[159, 621)**，末端观测帧为 621，时长 15.40 秒。原始任务标注为 *Put the right big violet dice into the green bin*。实拍和仿真按第一枚骰子的交互关联，各自使用独立时间轴。

![第一枚骰子的完整真实示教](real_object_1.gif)

| 帧 159 · 5.30 s | 帧 274 · 9.13 s | 帧 390 · 13.00 s |
| --- | --- | --- |
| ![实拍帧 159](images/real_00159.jpg) | ![实拍帧 274](images/real_00274.jpg) | ![实拍帧 390](images/real_00390.jpg) |

| 帧 505 · 16.83 s | 帧 621 · 20.70 s |
| --- | --- |
| ![实拍帧 505](images/real_00505.jpg) | ![实拍帧 621](images/real_00621.jpg) |

## 完整仿真回放

左列是连续正常执行。中列和右列在抓取阶段从同一个夹空末态出发，分别直接继续和先恢复再继续。两路最终均回位，中列骰子留在桌面，右列骰子稳定在框底。

![五阶段完整回放，正常、夹空后继续、夹空后恢复再继续](full_object_comparison/full_object_comparison.gif)

## 五阶段图文数据

每个阶段的正常分支和两个反事实从同一仿真初态出发。恢复从对应失败末态连续执行。位移以各分支自己的起点为基准，使用仿真世界坐标 XYZ。表中的失败项来自阶段收尾窗口的物理检查。

### 1 · 靠近并对准

正常动作是朝骰子的抓取位置移动，保持夹爪张开并对准。正常仿真动作区间为 `[30, 162)`。

| 共同起点 | 正常末态 |
| --- | --- |
| ![阶段共同起点](images/ep36743_t1_approach_start.jpg) | ![正常动作的末态](images/ep36743_t1_approach_nominal.jpg) |

**反事实 1** · 横向偏离目标。恢复动作是退回偏离前的位置，再对准抓取点。

沿名义接近轴偏差 -55.0 mm · 垂直于接近轴的水平偏差 95.0 mm。

| 错误 1 · 实际失败末态 | 恢复 1 · 实际执行末态 |
| --- | --- |
| ![错误 1 的末态](images/ep36743_t1_approach_wrong_direction_wrong.jpg) | ![恢复 1 的末态](images/ep36743_t1_approach_wrong_direction_repair.jpg) |

**反事实 2** · 沿接近方向越过目标。恢复动作是沿偏移路径退回，再到达抓取点。

沿名义接近轴偏差 74.8 mm · 垂直于接近轴的水平偏差 0.3 mm。

| 错误 2 · 实际失败末态 | 恢复 2 · 实际执行末态 |
| --- | --- |
| ![错误 2 的末态](images/ep36743_t1_approach_overshoot_wrong.jpg) | ![恢复 2 的末态](images/ep36743_t1_approach_overshoot_repair.jpg) |

| 轨迹 | 本段起点 | 动作步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 双侧接触 / 框内 / 接触框底 | 未通过的判据 |
| --- | --- | --- | --- | --- | --- | --- |
| 正常 | 共同起点 | 132 / 4.40 s | (0.00, 0.00, 0.00) | (-189.44, 147.55, -177.92) | 否 / 否 / 否 | 全部通过 |
| 错误 1 | 共同起点 | 132 / 4.40 s | (0.00, 0.00, 0.00) | (-141.74, 48.62, -142.93) | 否 / 否 / 否 | 夹爪到抓取点的距离 |
| 恢复 1 | 错误 1 末态 | 96 / 3.20 s | (0.00, 0.00, 0.00) | (-47.69, 98.93, -34.99) | 否 / 否 / 否 | 全部通过 |
| 错误 2 | 共同起点 | 132 / 4.40 s | (0.00, 0.00, 0.00) | (-264.09, 152.86, -132.80) | 否 / 否 / 否 | 夹爪到抓取点的距离 |
| 恢复 2 | 错误 2 末态 | 96 / 3.20 s | (0.00, 0.00, 0.00) | (74.66, -5.31, -45.12) | 否 / 否 / 否 | 全部通过 |

<details>
<summary>完整判据与数值轨迹索引</summary>

分叉组 `ep36743_t1_approach`，共同起始积分状态 SHA-256 `924bf7dd1e068e624b6e5d5bd091d15c77d9a8f5f5363783060a56c3b6880a3e`。

| 轨迹 | 物理量 | 要求 | 窗口最小值 | 窗口最大值 | 检查 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 夹爪到抓取点的距离 | ≤ 18 mm | 2.1433 mm | 7.56027 mm | 通过 |
| 正常 | 夹爪对齐余弦 | ≥ 0.97 | 0.999996 | 0.999997 | 通过 |
| 正常 | 夹爪半开口 | ≥ 39 mm | 43.9894 mm | 43.9987 mm | 通过 |
| 错误 1 | 夹爪到抓取点的距离 | ≤ 18 mm | 116.432 mm | 116.446 mm | 失败 |
| 错误 1 | 夹爪对齐余弦 | ≥ 0.97 | 0.999995 | 0.999995 | 通过 |
| 错误 1 | 夹爪半开口 | ≥ 39 mm | 43.999 mm | 43.9993 mm | 通过 |
| 恢复 1 | 夹爪到抓取点的距离 | ≤ 18 mm | 2.14451 mm | 7.56077 mm | 通过 |
| 恢复 1 | 夹爪对齐余弦 | ≥ 0.97 | 0.999996 | 0.999997 | 通过 |
| 恢复 1 | 夹爪半开口 | ≥ 39 mm | 43.9891 mm | 43.9981 mm | 通过 |
| 错误 2 | 夹爪到抓取点的距离 | ≤ 18 mm | 87.8796 mm | 87.8888 mm | 失败 |
| 错误 2 | 夹爪对齐余弦 | ≥ 0.97 | 0.999998 | 0.999998 | 通过 |
| 错误 2 | 夹爪半开口 | ≥ 39 mm | 43.9985 mm | 43.9986 mm | 通过 |
| 恢复 2 | 夹爪到抓取点的距离 | ≤ 18 mm | 2.14362 mm | 7.56047 mm | 通过 |
| 恢复 2 | 夹爪对齐余弦 | ≥ 0.97 | 0.999996 | 0.999997 | 通过 |
| 恢复 2 | 夹爪半开口 | ≥ 39 mm | 43.9891 mm | 43.9981 mm | 通过 |

| 轨迹 | 30 Hz 动作数组键 | 位置数组键 | 速度数组键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_approach_nominal_controls` | `ep36743_t1_approach_nominal_qpos` | `ep36743_t1_approach_nominal_qvel` |
| 错误 1 | `ep36743_t1_approach_wrong_direction_wrong_controls` | `ep36743_t1_approach_wrong_direction_wrong_qpos` | `ep36743_t1_approach_wrong_direction_wrong_qvel` |
| 恢复 1 | `ep36743_t1_approach_wrong_direction_repair_controls` | `ep36743_t1_approach_wrong_direction_repair_qpos` | `ep36743_t1_approach_wrong_direction_repair_qvel` |
| 错误 2 | `ep36743_t1_approach_overshoot_wrong_controls` | `ep36743_t1_approach_overshoot_wrong_qpos` | `ep36743_t1_approach_overshoot_wrong_qvel` |
| 恢复 2 | `ep36743_t1_approach_overshoot_repair_controls` | `ep36743_t1_approach_overshoot_repair_qpos` | `ep36743_t1_approach_overshoot_repair_qvel` |

</details>

### 2 · 抓住并抬升

正常动作是闭合夹爪接触骰子，持续夹持并抬升。正常仿真动作区间为 `[162, 225)`。

| 共同起点 | 正常末态 |
| --- | --- |
| ![阶段共同起点](images/ep36743_t1_grasp_start.jpg) | ![正常动作的末态](images/ep36743_t1_grasp_nominal.jpg) |

**反事实 1** · 保持夹爪张开并抬臂。恢复动作是张开回退至抓取位，再闭合并抬升。

| 错误 1 · 实际失败末态 | 恢复 1 · 实际执行末态 |
| --- | --- |
| ![错误 1 的末态](images/ep36743_t1_grasp_no_close_wrong.jpg) | ![恢复 1 的末态](images/ep36743_t1_grasp_no_close_repair.jpg) |

**反事实 2** · 抬臂后才闭夹。恢复动作是先张开，下降重新抓取，再抬臂。

开始闭夹时末端高于骰子中心 73.8 mm。

| 错误 2 · 实际失败末态 | 恢复 2 · 实际执行末态 |
| --- | --- |
| ![错误 2 的末态](images/ep36743_t1_grasp_late_close_wrong.jpg) | ![恢复 2 的末态](images/ep36743_t1_grasp_late_close_repair.jpg) |

| 轨迹 | 本段起点 | 动作步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 双侧接触 / 框内 / 接触框底 | 未通过的判据 |
| --- | --- | --- | --- | --- | --- | --- |
| 正常 | 共同起点 | 63 / 2.10 s | (0.60, -0.42, 37.01) | (-0.34, -0.53, 35.64) | 是 / 否 / 否 | 全部通过 |
| 错误 1 | 共同起点 | 63 / 2.10 s | (0.00, 0.00, 0.00) | (-0.40, -0.34, 35.96) | 否 / 否 / 否 | 夹爪双侧接触骰子、相对物体交互起点的升高 |
| 恢复 1 | 错误 1 末态 | 139 / 4.63 s | (0.60, -0.48, 36.98) | (0.05, -0.18, -0.31) | 是 / 否 / 否 | 全部通过 |
| 错误 2 | 共同起点 | 63 / 2.10 s | (0.00, 0.00, 0.00) | (-0.32, -0.59, 76.19) | 否 / 否 / 否 | 夹爪双侧接触骰子、相对物体交互起点的升高 |
| 恢复 2 | 错误 2 末态 | 124 / 4.13 s | (0.60, -0.49, 36.97) | (-0.02, 0.06, -40.55) | 是 / 否 / 否 | 全部通过 |

<details>
<summary>完整判据与数值轨迹索引</summary>

分叉组 `ep36743_t1_grasp`，共同起始积分状态 SHA-256 `b993f79735cfffd39012fb3ca466e6ab219d320ce04df5129cd615a75133f7cb`。

| 轨迹 | 物理量 | 要求 | 窗口最小值 | 窗口最大值 | 检查 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |
| 正常 | 相对物体交互起点的升高 | ≥ 30 mm | 31.6041 mm | 37.0118 mm | 通过 |
| 错误 1 | 夹爪双侧接触骰子 | 是 | 否 | 否 | 失败 |
| 错误 1 | 相对物体交互起点的升高 | ≥ 30 mm | -1.5e-05 mm | -1.3e-05 mm | 失败 |
| 恢复 1 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |
| 恢复 1 | 相对物体交互起点的升高 | ≥ 30 mm | 31.5674 mm | 36.9751 mm | 通过 |
| 错误 2 | 夹爪双侧接触骰子 | 是 | 否 | 否 | 失败 |
| 错误 2 | 相对物体交互起点的升高 | ≥ 30 mm | -1.5e-05 mm | -1.3e-05 mm | 失败 |
| 恢复 2 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |
| 恢复 2 | 相对物体交互起点的升高 | ≥ 30 mm | 31.5602 mm | 36.968 mm | 通过 |

| 轨迹 | 30 Hz 动作数组键 | 位置数组键 | 速度数组键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_grasp_nominal_controls` | `ep36743_t1_grasp_nominal_qpos` | `ep36743_t1_grasp_nominal_qvel` |
| 错误 1 | `ep36743_t1_grasp_no_close_wrong_controls` | `ep36743_t1_grasp_no_close_wrong_qpos` | `ep36743_t1_grasp_no_close_wrong_qvel` |
| 恢复 1 | `ep36743_t1_grasp_no_close_repair_controls` | `ep36743_t1_grasp_no_close_repair_qpos` | `ep36743_t1_grasp_no_close_repair_qvel` |
| 错误 2 | `ep36743_t1_grasp_late_close_wrong_controls` | `ep36743_t1_grasp_late_close_wrong_qpos` | `ep36743_t1_grasp_late_close_wrong_qvel` |
| 恢复 2 | `ep36743_t1_grasp_late_close_repair_controls` | `ep36743_t1_grasp_late_close_repair_qpos` | `ep36743_t1_grasp_late_close_repair_qvel` |

</details>

### 3 · 搬入并下降

正常动作是保持夹持，搬至框内并下降至可放置高度。正常仿真动作区间为 `[225, 441)`。

| 共同起点 | 正常末态 |
| --- | --- |
| ![阶段共同起点](images/ep36743_t1_insert_start.jpg) | ![正常动作的末态](images/ep36743_t1_insert_nominal.jpg) |

**反事实 1** · 搬到框上方但下降不足。恢复动作是继续下降至可放置高度。

| 错误 1 · 实际失败末态 | 恢复 1 · 实际执行末态 |
| --- | --- |
| ![错误 1 的末态](images/ep36743_t1_insert_insufficient_descent_wrong.jpg) | ![恢复 1 的末态](images/ep36743_t1_insert_insufficient_descent_repair.jpg) |

**反事实 2** · 持物搬运途中折返。恢复动作是保持夹持，重新搬入并下降。

| 错误 2 · 实际失败末态 | 恢复 2 · 实际执行末态 |
| --- | --- |
| ![错误 2 的末态](images/ep36743_t1_insert_wrong_destination_wrong.jpg) | ![恢复 2 的末态](images/ep36743_t1_insert_wrong_destination_repair.jpg) |

| 轨迹 | 本段起点 | 动作步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 双侧接触 / 框内 / 接触框底 | 未通过的判据 |
| --- | --- | --- | --- | --- | --- | --- |
| 正常 | 共同起点 | 216 / 7.20 s | (345.61, -26.21, -32.85) | (346.75, -25.49, -27.44) | 是 / 是 / 是 | 全部通过 |
| 错误 1 | 共同起点 | 216 / 7.20 s | (344.98, -26.15, 84.60) | (346.58, -25.41, 91.14) | 是 / 是 / 否 | 骰子底部与框底的间隙 |
| 恢复 1 | 错误 1 末态 | 72 / 2.40 s | (0.40, 0.08, -117.67) | (0.20, 0.08, -118.32) | 是 / 是 / 是 | 全部通过 |
| 错误 2 | 共同起点 | 216 / 7.20 s | (0.14, -1.78, -4.58) | (0.08, -0.18, 1.84) | 是 / 否 / 否 | 骰子水平投影在框内、骰子底部与框底的间隙 |
| 恢复 2 | 错误 2 末态 | 228 / 7.60 s | (344.82, -24.08, -28.54) | (346.77, -24.95, -28.68) | 是 / 是 / 是 | 全部通过 |

<details>
<summary>完整判据与数值轨迹索引</summary>

分叉组 `ep36743_t1_insert`，共同起始积分状态 SHA-256 `5e6b47764efbaa5ceb46db76cb704fc6d88b9b8dc6e892f6c6cf20d190d9be42`。

| 轨迹 | 物理量 | 要求 | 窗口最小值 | 窗口最大值 | 检查 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 正常 | 骰子底部与框底的间隙 | ≥ -3 mm 且 ≤ 8 mm | -0.064423 mm | -0.061509 mm | 通过 |
| 正常 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |
| 错误 1 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 错误 1 | 骰子底部与框底的间隙 | ≥ -3 mm 且 ≤ 8 mm | 111.168 mm | 111.282 mm | 失败 |
| 错误 1 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |
| 恢复 1 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 恢复 1 | 骰子底部与框底的间隙 | ≥ -3 mm 且 ≤ 8 mm | -0.123543 mm | -0.107488 mm | 通过 |
| 恢复 1 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |
| 错误 2 | 骰子水平投影在框内 | 是 | 否 | 否 | 失败 |
| 错误 2 | 骰子底部与框底的间隙 | ≥ -3 mm 且 ≤ 8 mm | 20.326 mm | 20.4272 mm | 失败 |
| 错误 2 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |
| 恢复 2 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 恢复 2 | 骰子底部与框底的间隙 | ≥ -3 mm 且 ≤ 8 mm | -0.252024 mm | -0.199073 mm | 通过 |
| 恢复 2 | 夹爪双侧接触骰子 | 是 | 是 | 是 | 通过 |

| 轨迹 | 30 Hz 动作数组键 | 位置数组键 | 速度数组键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_insert_nominal_controls` | `ep36743_t1_insert_nominal_qpos` | `ep36743_t1_insert_nominal_qvel` |
| 错误 1 | `ep36743_t1_insert_insufficient_descent_wrong_controls` | `ep36743_t1_insert_insufficient_descent_wrong_qpos` | `ep36743_t1_insert_insufficient_descent_wrong_qvel` |
| 恢复 1 | `ep36743_t1_insert_insufficient_descent_repair_controls` | `ep36743_t1_insert_insufficient_descent_repair_qpos` | `ep36743_t1_insert_insufficient_descent_repair_qvel` |
| 错误 2 | `ep36743_t1_insert_wrong_destination_wrong_controls` | `ep36743_t1_insert_wrong_destination_wrong_qpos` | `ep36743_t1_insert_wrong_destination_wrong_qvel` |
| 恢复 2 | `ep36743_t1_insert_wrong_destination_repair_controls` | `ep36743_t1_insert_wrong_destination_repair_qpos` | `ep36743_t1_insert_wrong_destination_repair_qvel` |

</details>

### 4 · 在框底释放

正常动作是张开夹爪，让骰子由框底支撑并稳定。正常仿真动作区间为 `[441, 494)`。

| 共同起点 | 正常末态 |
| --- | --- |
| ![阶段共同起点](images/ep36743_t1_release_start.jpg) | ![正常动作的末态](images/ep36743_t1_release_nominal.jpg) |

**反事实 1** · 到达框底仍保持夹持。恢复动作是继续执行松夹直至脱离物体。

| 错误 1 · 实际失败末态 | 恢复 1 · 实际执行末态 |
| --- | --- |
| ![错误 1 的末态](images/ep36743_t1_release_no_release_wrong.jpg) | ![恢复 1 的末态](images/ep36743_t1_release_no_release_repair.jpg) |

**反事实 2** · 未松手便重新抬升。恢复动作是把持有的物体降回框底后松开。

| 错误 2 · 实际失败末态 | 恢复 2 · 实际执行末态 |
| --- | --- |
| ![错误 2 的末态](images/ep36743_t1_release_lift_before_release_wrong.jpg) | ![恢复 2 的末态](images/ep36743_t1_release_lift_before_release_repair.jpg) |

| 轨迹 | 本段起点 | 动作步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 双侧接触 / 框内 / 接触框底 | 未通过的判据 |
| --- | --- | --- | --- | --- | --- | --- |
| 正常 | 共同起点 | 53 / 1.77 s | (0.19, 0.04, -0.22) | (0.33, -0.20, 0.08) | 否 / 是 / 是 | 全部通过 |
| 错误 1 | 共同起点 | 53 / 1.77 s | (0.28, -0.22, -0.22) | (0.32, -0.21, 0.06) | 是 / 是 / 是 | 机械臂或夹爪仍与骰子接触 |
| 恢复 1 | 错误 1 末态 | 53 / 1.77 s | (0.01, 0.19, 0.00) | (0.02, 0.00, 0.03) | 否 / 是 / 是 | 全部通过 |
| 错误 2 | 共同起点 | 53 / 1.77 s | (-0.35, -0.12, 64.20) | (0.20, -0.11, 65.47) | 是 / 是 / 否 | 骰子接触框底、机械臂或夹爪仍与骰子接触 |
| 恢复 2 | 错误 2 末态 | 99 / 3.30 s | (0.06, 0.31, -64.42) | (0.14, -0.08, -65.36) | 否 / 是 / 是 | 全部通过 |

<details>
<summary>完整判据与数值轨迹索引</summary>

分叉组 `ep36743_t1_release`，共同起始积分状态 SHA-256 `33c391dfab63e1fc673547bb1d9ebee62ba01621f6f8b18dc62407dde5e3bf9f`。

| 轨迹 | 物理量 | 要求 | 窗口最小值 | 窗口最大值 | 检查 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 正常 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 正常 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 正常 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 正常 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |
| 错误 1 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 错误 1 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 错误 1 | 机械臂或夹爪仍与骰子接触 | 否 | 是 | 是 | 失败 |
| 错误 1 | 骰子平移速度 | ≤ 30 mm/s | 0.019349 mm/s | 0.024607 mm/s | 通过 |
| 错误 1 | 骰子角速度 | ≤ 0.15 rad/s | 0.00032 rad/s | 0.000377 rad/s | 通过 |
| 恢复 1 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 恢复 1 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 恢复 1 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 恢复 1 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 恢复 1 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |
| 错误 2 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 错误 2 | 骰子接触框底 | 是 | 否 | 否 | 失败 |
| 错误 2 | 机械臂或夹爪仍与骰子接触 | 否 | 是 | 是 | 失败 |
| 错误 2 | 骰子平移速度 | ≤ 30 mm/s | 5.63267 mm/s | 7.4611 mm/s | 通过 |
| 错误 2 | 骰子角速度 | ≤ 0.15 rad/s | 0.052812 rad/s | 0.061047 rad/s | 通过 |
| 恢复 2 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 恢复 2 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 恢复 2 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 恢复 2 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 恢复 2 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |

| 轨迹 | 30 Hz 动作数组键 | 位置数组键 | 速度数组键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_release_nominal_controls` | `ep36743_t1_release_nominal_qpos` | `ep36743_t1_release_nominal_qvel` |
| 错误 1 | `ep36743_t1_release_no_release_wrong_controls` | `ep36743_t1_release_no_release_wrong_qpos` | `ep36743_t1_release_no_release_wrong_qvel` |
| 恢复 1 | `ep36743_t1_release_no_release_repair_controls` | `ep36743_t1_release_no_release_repair_qpos` | `ep36743_t1_release_no_release_repair_qvel` |
| 错误 2 | `ep36743_t1_release_lift_before_release_wrong_controls` | `ep36743_t1_release_lift_before_release_wrong_qpos` | `ep36743_t1_release_lift_before_release_wrong_qvel` |
| 恢复 2 | `ep36743_t1_release_lift_before_release_repair_controls` | `ep36743_t1_release_lift_before_release_repair_qpos` | `ep36743_t1_release_lift_before_release_repair_qvel` |

</details>

### 5 · 撤离并回位

正常动作是撤离容器并回到初始关节位置。正常仿真动作区间为 `[494, 617)`。

| 共同起点 | 正常末态 |
| --- | --- |
| ![阶段共同起点](images/ep36743_t1_return_start.jpg) | ![正常动作的末态](images/ep36743_t1_return_nominal.jpg) |

**反事实 1** · 撤离途中提前停住。恢复动作是补完撤离和回位。

| 错误 1 · 实际失败末态 | 恢复 1 · 实际执行末态 |
| --- | --- |
| ![错误 1 的末态](images/ep36743_t1_return_incomplete_return_wrong.jpg) | ![恢复 1 的末态](images/ep36743_t1_return_incomplete_return_repair.jpg) |

**反事实 2** · 撤离后向框边折返。恢复动作是重走撤离路径并回位。

| 错误 2 · 实际失败末态 | 恢复 2 · 实际执行末态 |
| --- | --- |
| ![错误 2 的末态](images/ep36743_t1_return_reverse_after_withdrawal_wrong.jpg) | ![恢复 2 的末态](images/ep36743_t1_return_reverse_after_withdrawal_repair.jpg) |

| 轨迹 | 本段起点 | 动作步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 双侧接触 / 框内 / 接触框底 | 未通过的判据 |
| --- | --- | --- | --- | --- | --- | --- |
| 正常 | 共同起点 | 123 / 4.10 s | (0.00, 0.00, 0.00) | (-157.17, -121.36, 169.63) | 否 / 是 / 是 | 全部通过 |
| 错误 1 | 共同起点 | 123 / 4.10 s | (0.00, 0.00, 0.00) | (-0.07, -0.30, 93.78) | 否 / 是 / 是 | 回位最大关节误差 |
| 恢复 1 | 错误 1 末态 | 78 / 2.60 s | (0.00, 0.00, 0.00) | (-157.10, -121.06, 75.85) | 否 / 是 / 是 | 全部通过 |
| 错误 2 | 共同起点 | 123 / 4.10 s | (0.00, 0.00, 0.00) | (-0.10, -0.40, 36.50) | 否 / 是 / 是 | 回位最大关节误差 |
| 恢复 2 | 错误 2 末态 | 107 / 3.57 s | (0.00, 0.00, 0.00) | (-157.08, -120.96, 133.13) | 否 / 是 / 是 | 全部通过 |

<details>
<summary>完整判据与数值轨迹索引</summary>

分叉组 `ep36743_t1_return`，共同起始积分状态 SHA-256 `876b0052b943f8bcef3b0251fa13c3e983124cf834e8bbcf581aa77025f0f307`。

| 轨迹 | 物理量 | 要求 | 窗口最小值 | 窗口最大值 | 检查 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 回位最大关节误差 | ≤ 0.025 rad | 0.000501 rad | 0.001031 rad | 通过 |
| 正常 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 正常 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 正常 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 正常 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 正常 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |
| 错误 1 | 回位最大关节误差 | ≤ 0.025 rad | 1.82515 rad | 1.82515 rad | 失败 |
| 错误 1 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 错误 1 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 错误 1 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 错误 1 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 错误 1 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |
| 恢复 1 | 回位最大关节误差 | ≤ 0.025 rad | 0.000501 rad | 0.001031 rad | 通过 |
| 恢复 1 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 恢复 1 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 恢复 1 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 恢复 1 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 恢复 1 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |
| 错误 2 | 回位最大关节误差 | ≤ 0.025 rad | 1.87773 rad | 1.87779 rad | 失败 |
| 错误 2 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 错误 2 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 错误 2 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 错误 2 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 错误 2 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |
| 恢复 2 | 回位最大关节误差 | ≤ 0.025 rad | 0.000501 rad | 0.001031 rad | 通过 |
| 恢复 2 | 骰子水平投影在框内 | 是 | 是 | 是 | 通过 |
| 恢复 2 | 骰子接触框底 | 是 | 是 | 是 | 通过 |
| 恢复 2 | 机械臂或夹爪仍与骰子接触 | 否 | 否 | 否 | 通过 |
| 恢复 2 | 骰子平移速度 | ≤ 30 mm/s | 0 mm/s | 0 mm/s | 通过 |
| 恢复 2 | 骰子角速度 | ≤ 0.15 rad/s | 0 rad/s | 0 rad/s | 通过 |

| 轨迹 | 30 Hz 动作数组键 | 位置数组键 | 速度数组键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_return_nominal_controls` | `ep36743_t1_return_nominal_qpos` | `ep36743_t1_return_nominal_qvel` |
| 错误 1 | `ep36743_t1_return_incomplete_return_wrong_controls` | `ep36743_t1_return_incomplete_return_wrong_qpos` | `ep36743_t1_return_incomplete_return_wrong_qvel` |
| 恢复 1 | `ep36743_t1_return_incomplete_return_repair_controls` | `ep36743_t1_return_incomplete_return_repair_qpos` | `ep36743_t1_return_incomplete_return_repair_qvel` |
| 错误 2 | `ep36743_t1_return_reverse_after_withdrawal_wrong_controls` | `ep36743_t1_return_reverse_after_withdrawal_wrong_qpos` | `ep36743_t1_return_reverse_after_withdrawal_wrong_qvel` |
| 恢复 2 | `ep36743_t1_return_reverse_after_withdrawal_repair_controls` | `ep36743_t1_return_reverse_after_withdrawal_repair_qpos` | `ep36743_t1_return_reverse_after_withdrawal_repair_qvel` |

</details>

## 同一夹空末态的后续对照

| 搬入并下降 · 直接继续 | 搬入并下降 · 恢复后继续 |
| --- | --- |
| ![直接继续的阶段末态](full_object_comparison/without_recovery_insert.jpg) | ![恢复后继续的阶段末态](full_object_comparison/after_recovery_insert.jpg) |
| 未通过 · 骰子水平投影在框内、骰子底部与框底的间隙、夹爪双侧接触骰子 | 通过 · 骰子位于框内并接触框底 |

| 在框底释放 · 直接继续 | 在框底释放 · 恢复后继续 |
| --- | --- |
| ![直接继续的阶段末态](full_object_comparison/without_recovery_release.jpg) | ![恢复后继续的阶段末态](full_object_comparison/after_recovery_release.jpg) |
| 未通过 · 骰子水平投影在框内、骰子接触框底 | 通过 · 骰子位于框内并接触框底 |

| 撤离并回位 · 直接继续 | 撤离并回位 · 恢复后继续 |
| --- | --- |
| ![直接继续的阶段末态](full_object_comparison/without_recovery_return.jpg) | ![恢复后继续的阶段末态](full_object_comparison/after_recovery_return.jpg) |
| 未通过 · 骰子水平投影在框内、骰子接触框底 | 通过 · 骰子位于框内并接触框底 |

[两路续跑的实测 JSON](full_object_comparison/comparison.json) · [两路续跑的原始数值轨迹](full_object_comparison/continuations.npz)
