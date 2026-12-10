# SLOW 样本结构与完整抓取示例

## 一条轨迹的结构

[36743 完整 episode JSON](../episodes/36743/episode.json)包含 `real` 和 `simulation`。两侧用 `operation` 对应第几次物体交互，保留各自的帧号和时间。图像路径相对于对应的 episode 目录。

| 字段 | 内容 |
|---|---|
| `real.object_interactions[]` | 来源帧区间、FineART 人工子任务标签和实拍关键帧 |
| `simulation.object_interactions[].stages[]` | 每次物体交互的五个阶段、共同初态、连续正常轨迹和若干错误分支 |
| `stages[].nominal` | 从共享初态执行的正确动作、状态变化、终点图像、判据 |
| `stages[].counterfactuals[].prediction_target` | 执行错误动作产生的实际仿真结果 |
| `stages[].counterfactuals[].recovery` | 从实际失败末态开始的纠正动作、恢复末帧和后续完成检查 |

## 示例 · 36743 第一枚骰子的抓取阶段

真机第一段记录对应源动作帧 `[159, 621)`，第 621 帧是末端观测。真实子任务要求把右侧的大紫色骰子放入绿框。下图为其真机输入和结束画面。[真实示教 GIF](../episodes/36743/real_sequence.gif)

| 实拍起点 | 实拍结束 |
|---|---|
| ![真实交互起点](../episodes/36743/images/real_00159.jpg) | ![真实交互结束](../episodes/36743/images/real_00621.jpg) |

在适配仿真里，`ep36743_t1_grasp` 从共享积分状态执行两种抓取方案。正常动作让物体抬高 130.7 mm，并建立双侧夹爪接触。夹爪保持张开时，机械臂抬升约 131.0 mm，骰子的高度几乎无变化，且没有双侧接触。恢复从这一实际失败状态下降、闭夹并重新抬升，骰子抬高约 130.7 mm。此后执行搬入、释放和回位，均通过阶段判据。

| 共同起点 | 正常末态 | 错误末态 | 恢复末态 |
|---|---|---|---|
| ![共同起点](../episodes/36743/images/ep36743_t1_grasp_start.jpg) | ![正常末态](../episodes/36743/images/ep36743_t1_grasp_nominal.jpg) | ![未闭夹末态](../episodes/36743/images/ep36743_t1_grasp_no_close_wrong.jpg) | ![纠正后末态](../episodes/36743/images/ep36743_t1_grasp_no_close_repair.jpg) |

[完整的模型输入与目标 JSON](../episodes/36743/examples.json)里，同一个 `fork_id` 可对应多个 PREDICT。以下为未闭夹分支的缩略字段示例。位移按世界坐标 XYZ 记录，单位为米。

```json
{
  "task": "PREDICT",
  "fork_id": "ep36743_t1_grasp",
  "goal": "抓住并抬升",
  "input": {
    "rgb": "images/ep36743_t1_grasp_start.jpg"
  },
  "assets": {
    "controls_key": "ep36743_t1_grasp_no_close_wrong_controls"
  },
  "target": {
    "state": {
      "rgb": "images/ep36743_t1_grasp_no_close_wrong.jpg"
    },
    "change": {
      "object_translation_m": [0.0, 0.0, 0.0],
      "gripper_translation_m": [0.0012, -0.0002, 0.1310],
      "bilateral_contact": [false, false]
    }
  }
}
```

## 读取与监督

1. 根据 episode 目录读取 `examples.json`。PREDICT 的 `input.rgb` 是分叉前图像，`input.proprio` 是当前机器人状态。用 `assets.controls_key` 从 `trajectories.npz` 取出数值动作。
2. RECOVER 的图像和本体状态来自实际错误末态。其目标提供短诊断、专家动作描述、数值动作索引和执行后的状态。
3. `target` 内保存执行结果和仿真特权状态。载入模型时解析图像与控制键，文件名、干预类型和未来状态保留在数据索引、审计或目标中。
4. 仿真数组以 30 Hz 保存。每条分支 N 条位置目标对应 N+1 条状态。左右臂各六个关节及一个夹爪命令，角度为弧度、夹爪为米。完整关节和物体位置及速度使用场景的 MuJoCo 状态顺序；对象位置和关系也直接写入 JSON。真机数组采用 FineART 源状态和动作表示。
5. 数据划分按 `split_group` 的 episode 粒度进行，让同一分叉组及其恢复始终处于同一划分。图像为压缩预览，阶段判据基于保存的实际仿真状态。

用 `python validate.py` 检查示例和数组引用、源帧时序、等长对照和恢复轨迹连续性。校验依赖 NumPy。

36747 的第三枚骰子还有一个[释放恢复样例](../episodes/36747/release_recovery.gif)。在错误分支中，夹爪未松手就重新抬升。仅执行张开指令之后仍有一侧接触，恢复动作继续消耗后续撤离阶段的前 12 步。骰子落稳、夹爪脱离后，再从实际末态续完剩余回位动作。对应记录出现在 [36747 JSON](../episodes/36747/episode.json) 的 `ep36747_t3_release` 下。
