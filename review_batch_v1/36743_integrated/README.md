# FineART 36743 · 一条完整样本的格式与质量审核

这一条样本从真机开场读到回位与末尾，共 **4091 帧、4090 条有后继观测的真实动作**。样本内嵌本批训练格式的 **9 条 FAST、32 条仿真对话**。原始连续轨迹、真实各段的四视角首中末帧、仿真正负与恢复的四视角证据共用同一个 episode 记录。

沿本页时间轴即可审核。第一枚骰子展开了完整的模型输入和控制输出。其他物体在各自位置展开。完整的机器可读对象也嵌在本页末尾。

**数据读取方式**。一条记录归档整个任务。模型每轮读取该段里的一个 `turn`，用 `images` 和 `messages` 渲染输入，用该轮 `assistant.content` 做监督。真实图像配真实示教标签，仿真图像配实际仿真执行标签。结果照片用于审核。失败末帧在 RECOVER 轮作为当前观测进入模型。

[单条时间轴](#单条样本的时间轴) · [字段字典](#schema-与字段字典) · [完整单样本 JSON](sample.json)

[原始连续真机预览](../../episodes/36743/full_episode/real_full_episode.gif) · [真机原动作重放审计](../../source_action_replay_alignment.json) · [返回批次总览](../README.md)

## 从头到尾的 11 个区间

| 区间 | 真实帧范围 | 原始任务标注 | 本次四视角监督 |
| --- | --- | --- | --- |
| interval_00 | `[0, 159)` | 开场无人工子任务标注 | 真实轨迹归档 |
| interval_01 | `[159, 621)` | Put the right big violet dice into the green bin | FAST ＋ 抓取与释放分叉 |
| interval_02 | `[621, 1152)` | Put the big violet dice into the green bin | FAST ＋ 抓取与释放分叉 |
| interval_03 | `[1152, 1638)` | Put the big orange dice into the green bin | FAST ＋ 抓取与释放分叉 |
| interval_04 | `[1638, 2094)` | Put the big red dice into the green bin | FAST ＋ 抓取与释放分叉 |
| interval_05 | `[2094, 2442)` | Put the green dice into the green bin | 真机 FAST |
| interval_06 | `[2442, 2646)` | Put the violet dice into the green bin | 真机 FAST |
| interval_07 | `[2646, 2856)` | Put the red dice into the green bin | 真机 FAST |
| interval_08 | `[2856, 3087)` | Put the orange dice into the green bin | 真机 FAST |
| interval_09 | `[3087, 3279)` | Put the yellow dice into the green bin | 真机 FAST |
| interval_10 | `[3279, 4090)` | Return to Home Position | 真实轨迹归档 |

## 单条样本的时间轴

### interval_00 · 开场上下文

无子任务标注。真机动作范围 `[0, 159)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，审核<br>f00001 · 0.03 s | ![高位](../36743_integrated/images/real_f00001_cam_high.jpg) | ![低位](../36743_integrated/images/real_f00001_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f00001_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f00001_cam_right_wrist.jpg) |
| 中间观察，审核<br>f00079 · 2.63 s | ![高位](../36743_integrated/images/real_f00079_cam_high.jpg) | ![低位](../36743_integrated/images/real_f00079_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f00079_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f00079_cam_right_wrist.jpg) |
| 末态，审核<br>f00159 · 5.30 s | ![高位](../36743/images/real_f00159_cam_high.jpg) | ![低位](../36743/images/real_f00159_cam_low.jpg) | ![左腕](../36743/images/real_f00159_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f00159_cam_right_wrist.jpg) |

该区间提供完整真实轨迹归档与多视角审核图。

</details>

### interval_01 · 物体交互

Put the right big violet dice into the green bin。真机动作范围 `[159, 621)`。

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f00159 · 5.30 s | ![高位](../36743/images/real_f00159_cam_high.jpg) | ![低位](../36743/images/real_f00159_cam_low.jpg) | ![左腕](../36743/images/real_f00159_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f00159_cam_right_wrist.jpg) |
| 中间观察，审核<br>f00390 · 13.00 s | ![高位](../36743_integrated/images/real_f00390_cam_high.jpg) | ![低位](../36743_integrated/images/real_f00390_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f00390_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f00390_cam_right_wrist.jpg) |
| 末态，审核<br>f00621 · 20.70 s | ![高位](../36743/images/real_f00621_cam_high.jpg) | ![低位](../36743/images/real_f00621_cam_low.jpg) | ![左腕](../36743/images/real_f00621_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f00621_cam_right_wrist.jpg) |

这条 FAST 监督 `[159, 179)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

**FAST 真机动作** · `ep36743_f00159_fast`

模型收到四张对应画面与下列 `user.content` JSON。

```json
{
  "task": "Pick & Place Dice",
  "subtask": "Put the right big violet dice into the green bin",
  "state": {
    "left": {
      "position_mm": [
        30.26,
        655.95,
        153.09
      ],
      "quaternion_xyzw": [
        0.021971,
        0.03673,
        -0.652308,
        0.756745
      ],
      "carriage_mm": 0.99
    },
    "right": {
      "position_mm": [
        62.09,
        246.35,
        188.72
      ],
      "quaternion_xyzw": [
        0.086547,
        0.012807,
        0.563608,
        0.821396
      ],
      "carriage_mm": 0.41
    }
  },
  "action_profile": {
    "protocol_id": "ee_delta_mm_deg_v3",
    "profile_id": "fineart_trossen_v1",
    "encoding_profile_id": "fineart_standard_v1"
  },
  "command_frame": "fineart_trossen_world",
  "position_unit": "mm",
  "control": {
    "source_fps": 30,
    "step_ticks": [
      7,
      4,
      4,
      5
    ]
  }
}
```

模型输出 JSON

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll -4.6",
        "rotate pitch -1.8",
        "move y -0.9",
        "move z +21.3"
      ],
      "right": [
        "rotate roll +0.1",
        "move z +0.3"
      ]
    },
    {
      "left": [
        "rotate roll -1.6",
        "rotate pitch +2.3",
        "rotate yaw -0.1",
        "move y +0.1",
        "move z +5.3"
      ],
      "right": [
        "wait"
      ]
    },
    {
      "left": [
        "rotate roll -0.1",
        "rotate pitch +0.5",
        "rotate yaw +1.8",
        "move x +5.8",
        "move y +0.9",
        "move z +0.2"
      ],
      "right": [
        "rotate roll -0.1",
        "rotate pitch -1.1",
        "rotate yaw -0.2",
        "move x +0.3",
        "move y -0.3",
        "move z +1.7"
      ]
    },
    {
      "left": [
        "rotate pitch +0.1",
        "rotate yaw +3.2",
        "move x +10.0",
        "move y +2.1",
        "move z +0.2"
      ],
      "right": [
        "rotate roll +2.6",
        "rotate pitch -3.4",
        "rotate yaw -0.5",
        "move x +0.1",
        "move y -2.0",
        "move z +16.3",
        "grip +0.01"
      ]
    }
  ]
}
```

#### 同一次物体交互的仿真审核

仿真快照按物体交互对应真实源区间。以下两个分叉分别从原适配仿真轨迹对应的阶段断点起步。阶段完成后的搬入与回位续跑使用已验收的仿真关节控制。

##### 抓取 · large violet die on the right

分叉 `ep36743_t1_grasp_v1`。原适配轨迹控制区间 `[162, 269]`，使用 right 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 1.38 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t1_grasp_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_grasp_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_grasp_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_grasp_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 13.93 cm，夹持 right | ![高位](../36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 1.38 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 13.94 cm，夹持 right | ![高位](../36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 1.77 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 1.77 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

先向错误横向偏移，再执行同样的闭爪和抬升。

**ACT 正常控制** · `ep36743_t1_grasp_v1_act`

模型收到四张对应画面与下列 `user.content` JSON。

```json
{
  "task": "Put the dice into the bin.",
  "subtask": "Grasp and lift the large violet die on the right with the right arm.",
  "position_unit": "mm",
  "state": {
    "left": {
      "position_mm": [
        30.26,
        655.95,
        153.09
      ],
      "quaternion_xyzw": [
        0.021971,
        0.03673,
        -0.652308,
        0.756745
      ],
      "carriage_mm": 0.99
    },
    "right": {
      "position_mm": [
        -127.37,
        393.87,
        10.74
      ],
      "quaternion_xyzw": [
        -0.35918,
        0.34779,
        0.620702,
        0.603954
      ],
      "carriage_mm": 44.0
    }
  },
  "action_profile": {
    "protocol_id": "ee_delta_mm_deg_v3",
    "profile_id": "fineart_trossen_v1",
    "encoding_profile_id": "fineart_standard_v1"
  },
  "control": {
    "source_fps": 30,
    "step_ticks": [
      30,
      36,
      60
    ]
  },
  "command_frame": "fineart_trossen_world"
}
```

原文诊断

> The right jaws are positioned at the die. Close before lifting and check that the die follows.

模型输出 JSON

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "wait"
      ],
      "right": [
        "move y +0.1"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "grip -16.14"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "move z +130.0"
      ]
    }
  ]
}
```

**两条 PREDICT 的候选与实际监督答案**

两条都读取上表共同起点、ACT 的同一本体状态和控制时间表。每条 PREDICT 额外收到一个 `candidate` 和物体坐标系 `object_frame`。下面展开候选的真实结果，完整聊天行保留在本页末尾。

正常候选

```json
{
  "candidate": {
    "progress": null,
    "steps": [
      {
        "left": [
          "wait"
        ],
        "right": [
          "move y +0.1"
        ]
      },
      {
        "left": [
          "wait"
        ],
        "right": [
          "grip -16.14"
        ]
      },
      {
        "left": [
          "wait"
        ],
        "right": [
          "move z +130.0"
        ]
      }
    ]
  },
  "assistant_target": {
    "outcome_category": "progressed",
    "failure_code": null,
    "stage_goal_met": true,
    "after_state": {
      "object_frame": "fineart_trossen_world",
      "objects": [
        {
          "name": "large violet die on the right",
          "pos_cm": [
            -12.7,
            39.4,
            13.9
          ],
          "held_by": "right",
          "inside_bin_xy_extent": false,
          "supported_by_bin_floor": false
        }
      ]
    }
  }
}
```

反事实候选

```json
{
  "candidate": {
    "progress": null,
    "steps": [
      {
        "left": [
          "wait"
        ],
        "right": [
          "move y -65.0"
        ]
      },
      {
        "left": [
          "wait"
        ],
        "right": [
          "grip -16.14"
        ]
      },
      {
        "left": [
          "wait"
        ],
        "right": [
          "move z +130.0"
        ]
      }
    ]
  },
  "assistant_target": {
    "outcome_category": "missed_grasp",
    "failure_code": "MISSED_GRASP",
    "stage_goal_met": false,
    "after_state": {
      "object_frame": "fineart_trossen_world",
      "objects": [
        {
          "name": "large violet die on the right",
          "pos_cm": [
            -12.8,
            39.4,
            1.4
          ],
          "held_by": "none",
          "inside_bin_xy_extent": false,
          "supported_by_bin_floor": false
        }
      ]
    }
  }
}
```

**RECOVER 从反事实末态恢复** · `ep36743_t1_grasp_v1_recover`

模型收到四张对应画面与下列 `user.content` JSON。

```json
{
  "task": "Put the dice into the bin.",
  "subtask": "Grasp and lift the large violet die on the right with the right arm.",
  "position_unit": "mm",
  "state": {
    "left": {
      "position_mm": [
        30.26,
        655.95,
        153.09
      ],
      "quaternion_xyzw": [
        0.021971,
        0.03673,
        -0.652308,
        0.756745
      ],
      "carriage_mm": 0.99
    },
    "right": {
      "position_mm": [
        -127.45,
        329.03,
        138.47
      ],
      "quaternion_xyzw": [
        -0.358934,
        0.347709,
        0.620847,
        0.603999
      ],
      "carriage_mm": 27.85
    }
  },
  "action_profile": {
    "protocol_id": "ee_delta_mm_deg_v3",
    "profile_id": "fineart_trossen_v1",
    "encoding_profile_id": "fineart_standard_v1"
  },
  "control": {
    "source_fps": 30,
    "step_ticks": [
      30,
      56,
      36,
      60
    ]
  },
  "command_frame": "fineart_trossen_world"
}
```

原文诊断

> The right gripper is offset and the die remains on the table. Open, realign, descend, close, and lift.

模型输出 JSON

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "wait"
      ],
      "right": [
        "move y +64.8",
        "grip +16.15"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "move z -127.7"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "grip -16.14"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "move z +130.0"
      ]
    }
  ]
}
```

##### 释放 · large violet die on the right

分叉 `ep36743_t1_release_v1`。原适配轨迹控制区间 `[441, 494]`，使用 right 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 1.79 cm，夹持 right，框底支撑 | ![高位](../36743/images/sim_ep36743_t1_release_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_release_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_release_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_release_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 1.77 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 7.44 cm，夹持 right | ![高位](../36743/images/sim_ep36743_t1_release_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_release_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_release_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_release_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 1.77 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 1.77 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 1.77 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

后撤前闭紧夹爪，物体随夹爪一起抬离框底。

**ACT 正常控制** · `ep36743_t1_release_v1_act`

模型收到四张对应画面与下列 `user.content` JSON。

```json
{
  "task": "Put the dice into the bin.",
  "subtask": "Release the large violet die on the right onto the bin floor, then raise the right gripper clear.",
  "position_unit": "mm",
  "state": {
    "left": {
      "position_mm": [
        30.26,
        655.95,
        153.09
      ],
      "quaternion_xyzw": [
        0.021971,
        0.03673,
        -0.652308,
        0.756745
      ],
      "carriage_mm": 0.99
    },
    "right": {
      "position_mm": [
        219.09,
        367.82,
        18.95
      ],
      "quaternion_xyzw": [
        0.000168,
        0.405701,
        0.000114,
        0.914006
      ],
      "carriage_mm": 32.5
    }
  },
  "action_profile": {
    "protocol_id": "ee_delta_mm_deg_v3",
    "profile_id": "fineart_trossen_v1",
    "encoding_profile_id": "fineart_standard_v1"
  },
  "control": {
    "source_fps": 30,
    "step_ticks": [
      45,
      42
    ]
  },
  "command_frame": "fineart_trossen_world"
}
```

原文诊断

> The right jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.

模型输出 JSON

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "wait"
      ],
      "right": [
        "grip +11.50"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "move z +60.0"
      ]
    }
  ]
}
```

**两条 PREDICT 的候选与实际监督答案**

两条都读取上表共同起点、ACT 的同一本体状态和控制时间表。每条 PREDICT 额外收到一个 `candidate` 和物体坐标系 `object_frame`。下面展开候选的真实结果，完整聊天行保留在本页末尾。

正常候选

```json
{
  "candidate": {
    "progress": null,
    "steps": [
      {
        "left": [
          "wait"
        ],
        "right": [
          "grip +11.50"
        ]
      },
      {
        "left": [
          "wait"
        ],
        "right": [
          "move z +60.0"
        ]
      }
    ]
  },
  "assistant_target": {
    "outcome_category": "progressed",
    "failure_code": null,
    "stage_goal_met": true,
    "after_state": {
      "object_frame": "fineart_trossen_world",
      "objects": [
        {
          "name": "large violet die on the right",
          "pos_cm": [
            21.8,
            36.8,
            1.8
          ],
          "held_by": "none",
          "inside_bin_xy_extent": true,
          "supported_by_bin_floor": true
        }
      ]
    }
  }
}
```

反事实候选

```json
{
  "candidate": {
    "progress": null,
    "steps": [
      {
        "left": [
          "wait"
        ],
        "right": [
          "grip -4.64"
        ]
      },
      {
        "left": [
          "wait"
        ],
        "right": [
          "move z +60.0"
        ]
      }
    ]
  },
  "assistant_target": {
    "outcome_category": "stalled_or_noop",
    "failure_code": "RETAINED_GRASP",
    "stage_goal_met": false,
    "after_state": {
      "object_frame": "fineart_trossen_world",
      "objects": [
        {
          "name": "large violet die on the right",
          "pos_cm": [
            21.8,
            36.8,
            7.4
          ],
          "held_by": "right",
          "inside_bin_xy_extent": true,
          "supported_by_bin_floor": false
        }
      ]
    }
  }
}
```

**RECOVER 从反事实末态恢复** · `ep36743_t1_release_v1_recover`

模型收到四张对应画面与下列 `user.content` JSON。

```json
{
  "task": "Put the dice into the bin.",
  "subtask": "Release the large violet die on the right onto the bin floor, then raise the right gripper clear.",
  "position_unit": "mm",
  "state": {
    "left": {
      "position_mm": [
        30.26,
        655.95,
        153.09
      ],
      "quaternion_xyzw": [
        0.021971,
        0.03673,
        -0.652308,
        0.756745
      ],
      "carriage_mm": 0.99
    },
    "right": {
      "position_mm": [
        219.03,
        367.83,
        76.99
      ],
      "quaternion_xyzw": [
        -2.1e-05,
        0.405954,
        8.6e-05,
        0.913894
      ],
      "carriage_mm": 32.49
    }
  },
  "action_profile": {
    "protocol_id": "ee_delta_mm_deg_v3",
    "profile_id": "fineart_trossen_v1",
    "encoding_profile_id": "fineart_standard_v1"
  },
  "control": {
    "source_fps": 30,
    "step_ticks": [
      42,
      45,
      42
    ]
  },
  "command_frame": "fineart_trossen_world"
}
```

原文诊断

> The die rose with the right jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.

模型输出 JSON

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "wait"
      ],
      "right": [
        "move z -58.0"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "grip +11.51"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "move z +60.0"
      ]
    }
  ]
}
```

### interval_02 · 物体交互

Put the big violet dice into the green bin。真机动作范围 `[621, 1152)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f00621 · 20.70 s | ![高位](../36743/images/real_f00621_cam_high.jpg) | ![低位](../36743/images/real_f00621_cam_low.jpg) | ![左腕](../36743/images/real_f00621_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f00621_cam_right_wrist.jpg) |
| 中间观察，审核<br>f00886 · 29.53 s | ![高位](../36743_integrated/images/real_f00886_cam_high.jpg) | ![低位](../36743_integrated/images/real_f00886_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f00886_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f00886_cam_right_wrist.jpg) |
| 末态，审核<br>f01152 · 38.40 s | ![高位](../36743/images/real_f01152_cam_high.jpg) | ![低位](../36743/images/real_f01152_cam_low.jpg) | ![左腕](../36743/images/real_f01152_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f01152_cam_right_wrist.jpg) |

这条 FAST 监督 `[621, 631)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f00621_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll +0.1",
        "rotate pitch -0.5",
        "move z +0.2"
      ],
      "right": [
        "rotate roll +1.0",
        "rotate pitch -0.8",
        "rotate yaw +0.5",
        "move x -5.0",
        "move y -1.0",
        "move z +14.7"
      ]
    },
    {
      "left": [
        "rotate pitch -0.4",
        "rotate yaw +0.4",
        "move x +0.8",
        "move y +0.4",
        "move z +1.0"
      ],
      "right": [
        "rotate roll +4.2",
        "rotate pitch -3.0",
        "rotate yaw +0.2",
        "move x -3.5",
        "move y +1.7",
        "move z +37.7",
        "grip -0.10"
      ]
    },
    {
      "left": [
        "rotate roll -0.4",
        "rotate pitch -0.3",
        "rotate yaw +0.1",
        "move x +0.5",
        "move y +0.4",
        "move z +2.0"
      ],
      "right": [
        "rotate roll +1.8",
        "rotate pitch +1.7",
        "rotate yaw -2.7",
        "move x -4.5",
        "move y -8.5",
        "move z +19.9",
        "grip -0.19"
      ]
    },
    {
      "left": [
        "rotate pitch +0.3",
        "move z -0.6"
      ],
      "right": [
        "rotate roll +1.6",
        "rotate pitch +2.6",
        "rotate yaw -0.1",
        "move x -10.2",
        "move y -5.7",
        "move z +13.1",
        "grip -0.75"
      ]
    }
  ]
}
```

#### 同一次物体交互的仿真审核

仿真快照按物体交互对应真实源区间。以下两个分叉分别从原适配仿真轨迹对应的阶段断点起步。阶段完成后的搬入与回位续跑使用已验收的仿真关节控制。

##### 抓取 · other large violet die

分叉 `ep36743_t2_grasp_v1`。原适配轨迹控制区间 `[749, 812]`，使用 left 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 1.20 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t2_grasp_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_grasp_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_grasp_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_grasp_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 5.23 cm，夹持 left | ![高位](../36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 1.20 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 5.04 cm，夹持 left | ![高位](../36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 1.59 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 1.59 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

夹爪保持张开时直接抬升。

`ep36743_t2_grasp_v1_act` · ACT

```text
<think>The left jaws are positioned at the die. Close before lifting and check that the die follows.</think>
{"progress":null,"steps":[{"left":["grip -17.93"],"right":["wait"]},{"left":["move z +41.0"],"right":["wait"]}]}
```

`ep36743_t2_grasp_v1_predict_a` · PREDICT 正常候选

```text
{"outcome_category":"progressed","failure_code":null,"stage_goal_met":true,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"other large violet die","pos_cm":[1.4,54.8,5.2],"held_by":"left","inside_bin_xy_extent":false,"supported_by_bin_floor":false}]}}
```

`ep36743_t2_grasp_v1_predict_b` · PREDICT 反事实候选

```text
{"outcome_category":"missed_grasp","failure_code":"MISSED_GRASP","stage_goal_met":false,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"other large violet die","pos_cm":[1.4,54.7,1.2],"held_by":"none","inside_bin_xy_extent":false,"supported_by_bin_floor":false}]}}
```

`ep36743_t2_grasp_v1_recover` · RECOVER

```text
<think>The left gripper rose without the die. Return to the grasp point, close, and lift again.</think>
{"progress":null,"steps":[{"left":["move z -40.0"],"right":["wait"]},{"left":["grip -17.93"],"right":["wait"]},{"left":["move z +41.0"],"right":["wait"]}]}
```

##### 释放 · other large violet die

分叉 `ep36743_t2_release_v1`。原适配轨迹控制区间 `[1028, 1081]`，使用 left 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 1.60 cm，夹持 left，框底支撑 | ![高位](../36743/images/sim_ep36743_t2_release_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_release_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_release_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_release_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 1.59 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 7.27 cm，夹持 left | ![高位](../36743/images/sim_ep36743_t2_release_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_release_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_release_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_release_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 1.59 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 1.59 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 1.59 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

后撤前闭紧夹爪，物体随夹爪一起抬离框底。

`ep36743_t2_release_v1_act` · ACT

```text
<think>The left jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.</think>
{"progress":null,"steps":[{"left":["grip +13.30"],"right":["wait"]},{"left":["move z +60.0"],"right":["wait"]}]}
```

`ep36743_t2_release_v1_predict_a` · PREDICT 正常候选

```text
{"outcome_category":"progressed","failure_code":null,"stage_goal_met":true,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"other large violet die","pos_cm":[21.9,48.8,1.6],"held_by":"none","inside_bin_xy_extent":true,"supported_by_bin_floor":true}]}}
```

`ep36743_t2_release_v1_predict_b` · PREDICT 反事实候选

```text
{"outcome_category":"stalled_or_noop","failure_code":"RETAINED_GRASP","stage_goal_met":false,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"other large violet die","pos_cm":[21.9,48.9,7.3],"held_by":"left","inside_bin_xy_extent":true,"supported_by_bin_floor":false}]}}
```

`ep36743_t2_release_v1_recover` · RECOVER

```text
<think>The die rose with the left jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.</think>
{"progress":null,"steps":[{"left":["move z -58.0"],"right":["wait"]},{"left":["grip +13.30"],"right":["wait"]},{"left":["move z +60.0"],"right":["wait"]}]}
```

</details>

### interval_03 · 物体交互

Put the big orange dice into the green bin。真机动作范围 `[1152, 1638)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f01152 · 38.40 s | ![高位](../36743/images/real_f01152_cam_high.jpg) | ![低位](../36743/images/real_f01152_cam_low.jpg) | ![左腕](../36743/images/real_f01152_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f01152_cam_right_wrist.jpg) |
| 中间观察，审核<br>f01395 · 46.50 s | ![高位](../36743_integrated/images/real_f01395_cam_high.jpg) | ![低位](../36743_integrated/images/real_f01395_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f01395_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f01395_cam_right_wrist.jpg) |
| 末态，审核<br>f01638 · 54.60 s | ![高位](../36743/images/real_f01638_cam_high.jpg) | ![低位](../36743/images/real_f01638_cam_low.jpg) | ![左腕](../36743/images/real_f01638_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f01638_cam_right_wrist.jpg) |

这条 FAST 监督 `[1152, 1160)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f01152_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll -1.3",
        "rotate pitch -1.3",
        "rotate yaw -1.4",
        "move x -10.7",
        "move y +7.0",
        "move z +24.0",
        "grip -0.24"
      ],
      "right": [
        "rotate roll -0.4",
        "rotate pitch +0.2",
        "rotate yaw +0.1",
        "move x -0.2",
        "move y +0.2",
        "move z -1.9"
      ]
    },
    {
      "left": [
        "rotate roll -2.0",
        "rotate pitch -1.3",
        "rotate yaw -1.1",
        "move x -18.2",
        "move y +21.8",
        "move z +39.2",
        "grip -0.11"
      ],
      "right": [
        "rotate roll -0.8",
        "rotate pitch +0.3",
        "move x +0.1",
        "move y +0.3",
        "move z -3.6"
      ]
    },
    {
      "left": [
        "rotate roll -3.0",
        "rotate pitch -1.6",
        "rotate yaw -1.2",
        "move x -14.3",
        "move y +12.5",
        "move z +29.4",
        "grip +0.28"
      ],
      "right": [
        "rotate roll -0.5",
        "rotate pitch +0.3",
        "move x -0.1",
        "move y +0.2",
        "move z -2.6"
      ]
    },
    {
      "left": [
        "rotate roll -1.3",
        "rotate pitch -0.8",
        "rotate yaw -0.6",
        "move x -6.2",
        "move y +6.7",
        "move z +10.0",
        "grip +0.07"
      ],
      "right": [
        "rotate roll -0.2",
        "rotate pitch +0.1",
        "move x +0.1",
        "move y +0.1",
        "move z -0.7"
      ]
    }
  ]
}
```

#### 同一次物体交互的仿真审核

仿真快照按物体交互对应真实源区间。以下两个分叉分别从原适配仿真轨迹对应的阶段断点起步。阶段完成后的搬入与回位续跑使用已验收的仿真关节控制。

##### 抓取 · large orange die

分叉 `ep36743_t3_grasp_v1`。原适配轨迹控制区间 `[1336, 1399]`，使用 right 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 1.61 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t3_grasp_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_grasp_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_grasp_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_grasp_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 5.56 cm，夹持 right | ![高位](../36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 1.61 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 5.38 cm，夹持 right | ![高位](../36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 2.00 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 2.00 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

夹爪保持张开时直接抬升。

`ep36743_t3_grasp_v1_act` · ACT

```text
<think>The right jaws are positioned at the die. Close before lifting and check that the die follows.</think>
{"progress":null,"steps":[{"left":["wait"],"right":["grip -13.86"]},{"left":["wait"],"right":["move z +41.0"]}]}
```

`ep36743_t3_grasp_v1_predict_a` · PREDICT 正常候选

```text
{"outcome_category":"progressed","failure_code":null,"stage_goal_met":true,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large orange die","pos_cm":[-4.0,44.6,5.6],"held_by":"right","inside_bin_xy_extent":false,"supported_by_bin_floor":false}]}}
```

`ep36743_t3_grasp_v1_predict_b` · PREDICT 反事实候选

```text
{"outcome_category":"missed_grasp","failure_code":"MISSED_GRASP","stage_goal_met":false,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large orange die","pos_cm":[-4.1,44.6,1.6],"held_by":"none","inside_bin_xy_extent":false,"supported_by_bin_floor":false}]}}
```

`ep36743_t3_grasp_v1_recover` · RECOVER

```text
<think>The right gripper rose without the die. Return to the grasp point, close, and lift again.</think>
{"progress":null,"steps":[{"left":["wait"],"right":["move z -40.0"]},{"left":["wait"],"right":["grip -13.86"]},{"left":["wait"],"right":["move z +41.0"]}]}
```

##### 释放 · large orange die

分叉 `ep36743_t3_release_v1`。原适配轨迹控制区间 `[1615, 1668]`，使用 right 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 2.10 cm，夹持 right，框底支撑 | ![高位](../36743/images/sim_ep36743_t3_release_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_release_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_release_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_release_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 2.00 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 7.69 cm，夹持 right | ![高位](../36743/images/sim_ep36743_t3_release_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_release_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_release_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_release_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 2.00 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 2.00 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 2.00 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

后撤前闭紧夹爪，物体随夹爪一起抬离框底。

`ep36743_t3_release_v1_act` · ACT

```text
<think>The right jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.</think>
{"progress":null,"steps":[{"left":["wait"],"right":["grip +9.22"]},{"left":["wait"],"right":["move z +60.0"]}]}
```

`ep36743_t3_release_v1_predict_a` · PREDICT 正常候选

```text
{"outcome_category":"progressed","failure_code":null,"stage_goal_met":true,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large orange die","pos_cm":[31.0,36.7,2.0],"held_by":"none","inside_bin_xy_extent":true,"supported_by_bin_floor":true}]}}
```

`ep36743_t3_release_v1_predict_b` · PREDICT 反事实候选

```text
{"outcome_category":"stalled_or_noop","failure_code":"RETAINED_GRASP","stage_goal_met":false,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large orange die","pos_cm":[31.0,36.6,7.7],"held_by":"right","inside_bin_xy_extent":true,"supported_by_bin_floor":false}]}}
```

`ep36743_t3_release_v1_recover` · RECOVER

```text
<think>The die rose with the right jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.</think>
{"progress":null,"steps":[{"left":["wait"],"right":["move z -58.0"]},{"left":["wait"],"right":["grip +9.22"]},{"left":["wait"],"right":["move z +60.0"]}]}
```

</details>

### interval_04 · 物体交互

Put the big red dice into the green bin。真机动作范围 `[1638, 2094)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f01638 · 54.60 s | ![高位](../36743/images/real_f01638_cam_high.jpg) | ![低位](../36743/images/real_f01638_cam_low.jpg) | ![左腕](../36743/images/real_f01638_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f01638_cam_right_wrist.jpg) |
| 中间观察，审核<br>f01866 · 62.20 s | ![高位](../36743_integrated/images/real_f01866_cam_high.jpg) | ![低位](../36743_integrated/images/real_f01866_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f01866_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f01866_cam_right_wrist.jpg) |
| 末态，审核<br>f02094 · 69.80 s | ![高位](../36743/images/real_f02094_cam_high.jpg) | ![低位](../36743/images/real_f02094_cam_low.jpg) | ![左腕](../36743/images/real_f02094_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02094_cam_right_wrist.jpg) |

这条 FAST 监督 `[1638, 1649)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f01638_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll +0.4",
        "rotate pitch -1.6",
        "rotate yaw -0.9",
        "move x +0.7",
        "move y +0.5",
        "move z +2.7",
        "grip -0.33"
      ],
      "right": [
        "rotate roll +0.3",
        "rotate pitch +0.7",
        "rotate yaw +0.2",
        "move x -1.4",
        "move y +0.4",
        "move z +0.3"
      ]
    },
    {
      "left": [
        "rotate roll -0.5",
        "rotate pitch -1.6",
        "rotate yaw -0.7",
        "move x -0.2",
        "move y +0.2",
        "move z +9.5"
      ],
      "right": [
        "rotate roll +0.4",
        "rotate pitch +0.7",
        "rotate yaw -0.2",
        "move x -0.4",
        "move y -0.6",
        "move z +3.6"
      ]
    },
    {
      "left": [
        "rotate roll -1.2",
        "rotate pitch -2.6",
        "rotate yaw -0.1",
        "move x -0.2",
        "move y +1.7",
        "move z +19.3",
        "grip +0.04"
      ],
      "right": [
        "rotate roll +0.9",
        "rotate pitch +1.2",
        "rotate yaw -1.4",
        "move x +1.3",
        "move y -3.3",
        "move z +9.7",
        "grip -0.01"
      ]
    },
    {
      "left": [
        "rotate roll -1.4",
        "rotate pitch -2.6",
        "rotate yaw +0.4",
        "move x -0.8",
        "move y +5.5",
        "move z +24.3",
        "grip -0.14"
      ],
      "right": [
        "rotate roll +1.4",
        "rotate pitch +0.2",
        "rotate yaw -2.7",
        "move x +6.7",
        "move y -5.7",
        "move z +16.1",
        "grip -0.28"
      ]
    }
  ]
}
```

#### 同一次物体交互的仿真审核

仿真快照按物体交互对应真实源区间。以下两个分叉分别从原适配仿真轨迹对应的阶段断点起步。阶段完成后的搬入与回位续跑使用已验收的仿真关节控制。

##### 抓取 · large red die

分叉 `ep36743_t4_grasp_v1`。原适配轨迹控制区间 `[1923, 1986]`，使用 left 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 1.54 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t4_grasp_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_grasp_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_grasp_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_grasp_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 5.54 cm，夹持 left | ![高位](../36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 1.54 cm，夹持 none | ![高位](../36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 5.33 cm，夹持 left | ![高位](../36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 1.93 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 1.93 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

夹爪保持张开时直接抬升。

`ep36743_t4_grasp_v1_act` · ACT

```text
<think>The left jaws are positioned at the die. Close before lifting and check that the die follows.</think>
{"progress":null,"steps":[{"left":["grip -14.51"],"right":["wait"]},{"left":["move z +41.0"],"right":["wait"]}]}
```

`ep36743_t4_grasp_v1_predict_a` · PREDICT 正常候选

```text
{"outcome_category":"progressed","failure_code":null,"stage_goal_met":true,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large red die","pos_cm":[-12.7,53.8,5.5],"held_by":"left","inside_bin_xy_extent":false,"supported_by_bin_floor":false}]}}
```

`ep36743_t4_grasp_v1_predict_b` · PREDICT 反事实候选

```text
{"outcome_category":"missed_grasp","failure_code":"MISSED_GRASP","stage_goal_met":false,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large red die","pos_cm":[-12.7,53.8,1.5],"held_by":"none","inside_bin_xy_extent":false,"supported_by_bin_floor":false}]}}
```

`ep36743_t4_grasp_v1_recover` · RECOVER

```text
<think>The left gripper rose without the die. Return to the grasp point, close, and lift again.</think>
{"progress":null,"steps":[{"left":["move z -40.0"],"right":["wait"]},{"left":["grip -14.55"],"right":["wait"]},{"left":["move z +41.0"],"right":["wait"]}]}
```

##### 释放 · large red die

分叉 `ep36743_t4_release_v1`。原适配轨迹控制区间 `[2202, 2255]`，使用 left 臂。

| 仿真时刻与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>Z 2.09 cm，夹持 left，框底支撑 | ![高位](../36743/images/sim_ep36743_t4_release_v1_start_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_release_v1_start_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_release_v1_start_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_release_v1_start_cam_right_wrist.jpg) |
| 正常末态<br>Z 1.93 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，也是恢复输入<br>Z 7.69 cm，夹持 left | ![高位](../36743/images/sim_ep36743_t4_release_v1_negative_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_release_v1_negative_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_release_v1_negative_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_release_v1_negative_end_cam_right_wrist.jpg) |
| 恢复末态<br>Z 1.93 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_right_wrist.jpg) |
| 正常续跑并回位<br>Z 1.93 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_right_wrist.jpg) |
| 恢复续跑并回位<br>Z 1.93 cm，夹持 none，框底支撑 | ![高位](../36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_high.jpg) | ![低位](../36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_low.jpg) | ![左腕](../36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_left_wrist.jpg) | ![右腕](../36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_right_wrist.jpg) |

ACT 和两条 PREDICT 看共同起点。RECOVER 看反事实末态。两条续跑均通过稳定入框与回位检查。

后撤前闭紧夹爪，物体随夹爪一起抬离框底。

`ep36743_t4_release_v1_act` · ACT

```text
<think>The left jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.</think>
{"progress":null,"steps":[{"left":["grip +9.91"],"right":["wait"]},{"left":["move z +60.0"],"right":["wait"]}]}
```

`ep36743_t4_release_v1_predict_a` · PREDICT 正常候选

```text
{"outcome_category":"progressed","failure_code":null,"stage_goal_met":true,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large red die","pos_cm":[31.0,48.9,1.9],"held_by":"none","inside_bin_xy_extent":true,"supported_by_bin_floor":true}]}}
```

`ep36743_t4_release_v1_predict_b` · PREDICT 反事实候选

```text
{"outcome_category":"stalled_or_noop","failure_code":"RETAINED_GRASP","stage_goal_met":false,"after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"large red die","pos_cm":[31.0,48.9,7.7],"held_by":"left","inside_bin_xy_extent":true,"supported_by_bin_floor":false}]}}
```

`ep36743_t4_release_v1_recover` · RECOVER

```text
<think>The die rose with the left jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.</think>
{"progress":null,"steps":[{"left":["move z -57.9"],"right":["wait"]},{"left":["grip +9.92"],"right":["wait"]},{"left":["move z +60.0"],"right":["wait"]}]}
```

</details>

### interval_05 · 物体交互

Put the green dice into the green bin。真机动作范围 `[2094, 2442)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f02094 · 69.80 s | ![高位](../36743/images/real_f02094_cam_high.jpg) | ![低位](../36743/images/real_f02094_cam_low.jpg) | ![左腕](../36743/images/real_f02094_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02094_cam_right_wrist.jpg) |
| 中间观察，审核<br>f02268 · 75.60 s | ![高位](../36743_integrated/images/real_f02268_cam_high.jpg) | ![低位](../36743_integrated/images/real_f02268_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f02268_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f02268_cam_right_wrist.jpg) |
| 末态，审核<br>f02442 · 81.40 s | ![高位](../36743/images/real_f02442_cam_high.jpg) | ![低位](../36743/images/real_f02442_cam_low.jpg) | ![左腕](../36743/images/real_f02442_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02442_cam_right_wrist.jpg) |

这条 FAST 监督 `[2094, 2104)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f02094_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll -1.1",
        "rotate pitch -2.2",
        "rotate yaw -2.2",
        "move x -7.6",
        "move y -0.7",
        "move z +15.2",
        "grip -0.04"
      ],
      "right": [
        "rotate roll +0.4",
        "rotate pitch +0.3",
        "rotate yaw -0.4",
        "move x +0.3",
        "move y -1.3",
        "move z +3.3",
        "grip +0.02"
      ]
    },
    {
      "left": [
        "rotate roll -1.2",
        "rotate pitch -1.4",
        "rotate yaw -0.9",
        "move x -3.9",
        "move y +1.9",
        "move z +16.4",
        "grip -0.45"
      ],
      "right": [
        "rotate roll -0.8",
        "rotate pitch +1.2",
        "rotate yaw -0.7",
        "move x -1.5",
        "move y -5.1",
        "move z -1.4",
        "grip +0.01"
      ]
    },
    {
      "left": [
        "rotate roll -1.6",
        "rotate pitch -1.5",
        "rotate yaw -0.9",
        "move x -5.1",
        "move y +4.5",
        "move z +22.2",
        "grip +0.14"
      ],
      "right": [
        "rotate roll +0.3",
        "rotate pitch -0.2",
        "rotate yaw -0.7",
        "move x +0.7",
        "move y -3.1",
        "move z +5.1"
      ]
    },
    {
      "left": [
        "rotate roll -0.8",
        "rotate pitch -1.4",
        "rotate yaw -0.8",
        "move x -5.1",
        "move y +11.4",
        "move z +22.4",
        "grip +0.24"
      ],
      "right": [
        "rotate roll +0.5",
        "rotate pitch -0.1",
        "rotate yaw -2.0",
        "move x +3.1",
        "move y -7.2",
        "move z +9.3",
        "grip -0.05"
      ]
    }
  ]
}
```

此物体缺少经验证的仿真对应，保留真机动作和观察。

</details>

### interval_06 · 物体交互

Put the violet dice into the green bin。真机动作范围 `[2442, 2646)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f02442 · 81.40 s | ![高位](../36743/images/real_f02442_cam_high.jpg) | ![低位](../36743/images/real_f02442_cam_low.jpg) | ![左腕](../36743/images/real_f02442_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02442_cam_right_wrist.jpg) |
| 中间观察，审核<br>f02544 · 84.80 s | ![高位](../36743_integrated/images/real_f02544_cam_high.jpg) | ![低位](../36743_integrated/images/real_f02544_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f02544_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f02544_cam_right_wrist.jpg) |
| 末态，审核<br>f02646 · 88.20 s | ![高位](../36743/images/real_f02646_cam_high.jpg) | ![低位](../36743/images/real_f02646_cam_low.jpg) | ![左腕](../36743/images/real_f02646_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02646_cam_right_wrist.jpg) |

这条 FAST 监督 `[2442, 2450)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f02442_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll +0.8",
        "rotate pitch -0.3",
        "rotate yaw +0.4",
        "move x +4.8",
        "move y -7.1",
        "move z +1.1",
        "grip +0.02"
      ],
      "right": [
        "rotate roll -0.5",
        "rotate pitch -0.2",
        "rotate yaw -0.9",
        "move x +1.6",
        "move y -4.2",
        "move z +1.8",
        "grip -0.01"
      ]
    },
    {
      "left": [
        "rotate roll +1.4",
        "rotate pitch -0.1",
        "rotate yaw +0.5",
        "move x +9.2",
        "move y -14.1",
        "move z -0.2",
        "grip +0.15"
      ],
      "right": [
        "rotate roll +0.8",
        "rotate pitch -0.3",
        "rotate yaw -0.1",
        "move x -0.3",
        "move y -1.6",
        "move z +8.1"
      ]
    },
    {
      "left": [
        "rotate roll +1.7",
        "rotate yaw -0.7",
        "move x +5.2",
        "move y -11.9",
        "move z -3.8",
        "grip -0.17"
      ],
      "right": [
        "rotate roll -0.3",
        "rotate pitch +0.8",
        "rotate yaw -0.1",
        "move x -1.3",
        "move y -2.8",
        "move z +0.9"
      ]
    },
    {
      "left": [
        "rotate roll +0.6",
        "rotate pitch -0.6",
        "rotate yaw -1.2",
        "move x +4.4",
        "move y -12.8",
        "move z -0.4",
        "grip +0.03"
      ],
      "right": [
        "rotate roll -0.4",
        "rotate pitch +0.8",
        "rotate yaw -0.1",
        "move x -1.3",
        "move y -3.3"
      ]
    }
  ]
}
```

此物体缺少经验证的仿真对应，保留真机动作和观察。

</details>

### interval_07 · 物体交互

Put the red dice into the green bin。真机动作范围 `[2646, 2856)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f02646 · 88.20 s | ![高位](../36743/images/real_f02646_cam_high.jpg) | ![低位](../36743/images/real_f02646_cam_low.jpg) | ![左腕](../36743/images/real_f02646_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02646_cam_right_wrist.jpg) |
| 中间观察，审核<br>f02751 · 91.70 s | ![高位](../36743_integrated/images/real_f02751_cam_high.jpg) | ![低位](../36743_integrated/images/real_f02751_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f02751_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f02751_cam_right_wrist.jpg) |
| 末态，审核<br>f02856 · 95.20 s | ![高位](../36743/images/real_f02856_cam_high.jpg) | ![低位](../36743/images/real_f02856_cam_low.jpg) | ![左腕](../36743/images/real_f02856_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02856_cam_right_wrist.jpg) |

这条 FAST 监督 `[2646, 2656)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f02646_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll +0.3",
        "rotate pitch -0.6",
        "rotate yaw +0.3",
        "move x +1.8",
        "move y +0.8",
        "move z -0.5"
      ],
      "right": [
        "rotate pitch +0.1",
        "rotate yaw -0.2",
        "move x +0.6",
        "move y -0.3",
        "move z -0.2"
      ]
    },
    {
      "left": [
        "rotate roll -0.1",
        "rotate pitch -0.8",
        "rotate yaw -2.4",
        "move x -7.9",
        "move y -1.4",
        "move z +3.7"
      ],
      "right": [
        "rotate roll -0.5",
        "rotate pitch +0.5",
        "move x -0.3",
        "move z -2.8"
      ]
    },
    {
      "left": [
        "rotate roll -1.0",
        "rotate pitch -1.5",
        "rotate yaw -2.5",
        "move x -11.2",
        "move y -0.7",
        "move z +13.7"
      ],
      "right": [
        "rotate roll -0.7",
        "rotate pitch +1.0",
        "rotate yaw -0.3",
        "move x +0.3",
        "move y -1.6",
        "move z -2.9"
      ]
    },
    {
      "left": [
        "rotate roll -1.2",
        "rotate pitch -3.3",
        "rotate yaw -3.0",
        "move x -20.3",
        "move y +7.3",
        "move z +30.3"
      ],
      "right": [
        "rotate roll -1.0",
        "rotate pitch +1.9",
        "rotate yaw -1.8",
        "move x +3.4",
        "move y -7.9",
        "move z +1.3",
        "grip -0.07"
      ]
    }
  ]
}
```

此物体缺少经验证的仿真对应，保留真机动作和观察。

</details>

### interval_08 · 物体交互

Put the orange dice into the green bin。真机动作范围 `[2856, 3087)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f02856 · 95.20 s | ![高位](../36743/images/real_f02856_cam_high.jpg) | ![低位](../36743/images/real_f02856_cam_low.jpg) | ![左腕](../36743/images/real_f02856_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f02856_cam_right_wrist.jpg) |
| 中间观察，审核<br>f02971 · 99.03 s | ![高位](../36743_integrated/images/real_f02971_cam_high.jpg) | ![低位](../36743_integrated/images/real_f02971_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f02971_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f02971_cam_right_wrist.jpg) |
| 末态，审核<br>f03087 · 102.90 s | ![高位](../36743/images/real_f03087_cam_high.jpg) | ![低位](../36743/images/real_f03087_cam_low.jpg) | ![左腕](../36743/images/real_f03087_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f03087_cam_right_wrist.jpg) |

这条 FAST 监督 `[2856, 2865)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f02856_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll +0.7",
        "rotate pitch -0.9",
        "rotate yaw -0.9",
        "move x -2.0",
        "move y +0.1",
        "move z -1.4",
        "grip -0.01"
      ],
      "right": [
        "rotate roll -0.6",
        "rotate pitch -0.4",
        "rotate yaw +0.3",
        "move x -2.4",
        "move y +0.9",
        "move z -1.0"
      ]
    },
    {
      "left": [
        "rotate roll +0.3",
        "rotate pitch -2.2",
        "rotate yaw -1.4",
        "move x -3.3",
        "move y +0.3",
        "move z +5.1"
      ],
      "right": [
        "rotate roll +0.4",
        "rotate pitch +1.0",
        "rotate yaw -0.2",
        "move x -0.1",
        "move y -0.2",
        "move z -1.3"
      ]
    },
    {
      "left": [
        "rotate roll +0.2",
        "rotate pitch -0.9",
        "rotate yaw -0.7",
        "move x -3.6",
        "move y +1.4",
        "move z +4.8"
      ],
      "right": [
        "rotate roll -0.1",
        "rotate pitch +0.6",
        "rotate yaw -0.1",
        "move x -0.1",
        "move y -0.9",
        "move z -1.1"
      ]
    },
    {
      "left": [
        "rotate roll -0.6",
        "rotate pitch -1.3",
        "rotate yaw -0.8",
        "move x -4.4",
        "move y -0.1",
        "move z +9.6",
        "grip -0.01"
      ],
      "right": [
        "rotate roll -0.4",
        "rotate pitch +0.8",
        "rotate yaw -0.2",
        "move x -0.8",
        "move y -1.8",
        "move z -1.7"
      ]
    }
  ]
}
```

此物体缺少经验证的仿真对应，保留真机动作和观察。

</details>

### interval_09 · 物体交互

Put the yellow dice into the green bin。真机动作范围 `[3087, 3279)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，模型输入<br>f03087 · 102.90 s | ![高位](../36743/images/real_f03087_cam_high.jpg) | ![低位](../36743/images/real_f03087_cam_low.jpg) | ![左腕](../36743/images/real_f03087_cam_left_wrist.jpg) | ![右腕](../36743/images/real_f03087_cam_right_wrist.jpg) |
| 中间观察，审核<br>f03183 · 106.10 s | ![高位](../36743_integrated/images/real_f03183_cam_high.jpg) | ![低位](../36743_integrated/images/real_f03183_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f03183_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f03183_cam_right_wrist.jpg) |
| 末态，审核<br>f03279 · 109.30 s | ![高位](../36743_integrated/images/real_f03279_cam_high.jpg) | ![低位](../36743_integrated/images/real_f03279_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f03279_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f03279_cam_right_wrist.jpg) |

这条 FAST 监督 `[3087, 3095)` 的示教动作。同一区间内的完整真实动作保存在原始轨迹中。

`ep36743_f03087_fast` 的实际输出

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate roll +0.9",
        "rotate pitch -0.5",
        "rotate yaw -0.5",
        "move x -1.3",
        "move y +3.9",
        "move z +2.2",
        "grip -0.01"
      ],
      "right": [
        "rotate roll +0.1",
        "rotate pitch +0.6",
        "move x -1.8",
        "move y -4.1",
        "move z +5.2"
      ]
    },
    {
      "left": [
        "rotate roll +0.9",
        "rotate pitch -0.5",
        "rotate yaw -0.6",
        "move x -1.8",
        "move y +1.7",
        "move z -1.0"
      ],
      "right": [
        "rotate pitch +0.1",
        "rotate yaw -0.2",
        "move x -0.3",
        "move y -1.6",
        "move z +2.2"
      ]
    },
    {
      "left": [
        "rotate roll +0.1",
        "rotate pitch -1.3",
        "rotate yaw -1.0",
        "move x -2.9",
        "move y -1.0",
        "move z +3.5",
        "grip +0.01"
      ],
      "right": [
        "rotate roll +0.2",
        "rotate pitch +0.6",
        "rotate yaw -0.1",
        "move x -0.6",
        "move y -1.6",
        "move z +2.1"
      ]
    },
    {
      "left": [
        "rotate roll +1.1",
        "rotate pitch -2.3",
        "rotate yaw -2.7",
        "move x -12.3",
        "move y +4.5",
        "move z +13.4",
        "grip -0.01"
      ],
      "right": [
        "rotate roll +0.1",
        "rotate pitch +3.0",
        "rotate yaw -0.2",
        "move x -2.4",
        "move y -5.1",
        "move z +0.6"
      ]
    }
  ]
}
```

此物体缺少经验证的仿真对应，保留真机动作和观察。

</details>

### interval_10 · 回位与末尾

Return to Home Position。真机动作范围 `[3279, 4090)`。

<details>
<summary>展开本区间的多视角观察和实际输出</summary>

#### 真机观察与 FAST

| 源帧与用途 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 入口，审核<br>f03279 · 109.30 s | ![高位](../36743_integrated/images/real_f03279_cam_high.jpg) | ![低位](../36743_integrated/images/real_f03279_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f03279_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f03279_cam_right_wrist.jpg) |
| 中间观察，审核<br>f03684 · 122.80 s | ![高位](../36743_integrated/images/real_f03684_cam_high.jpg) | ![低位](../36743_integrated/images/real_f03684_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f03684_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f03684_cam_right_wrist.jpg) |
| 末态，审核<br>f04090 · 136.33 s | ![高位](../36743_integrated/images/real_f04090_cam_high.jpg) | ![低位](../36743_integrated/images/real_f04090_cam_low.jpg) | ![左腕](../36743_integrated/images/real_f04090_cam_left_wrist.jpg) | ![右腕](../36743_integrated/images/real_f04090_cam_right_wrist.jpg) |

该区间提供完整真实轨迹归档与多视角审核图。

</details>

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

## 完整机器可读对象

下面只有一个 episode JSON 对象。它保留原始聊天与图像路径字段，可直接核对模型所见内容。

<details>
<summary>展开整条 JSON 样本与全部训练行</summary>

```json
{
  "schema_version": "fineart_integrated_review_v1",
  "asset_root": "..",
  "episode": 36743,
  "split_group": "FineART-episode-36743",
  "task": "Pick & Place Dice",
  "camera_order": [
    "cam_high",
    "cam_low",
    "cam_left_wrist",
    "cam_right_wrist"
  ],
  "source": {
    "dataset": "lerobot/FineART",
    "source_manifest_sha256": "00582def43c6cb01b5735023c6ea4530dabf188c1d9b74babc029f9c43b34a2b",
    "source_fps": 30,
    "source_state_count": 4091,
    "source_action_count_with_next_observation": 4090,
    "first_observable_frame": 1,
    "real_trajectory": {
      "record_index": "../episodes/36743/full_episode/full_episode_sample.json",
      "trajectory_npz": "../episodes/36743/full_episode/real_episode_30hz.npz",
      "trajectory_sha256": "ef6f96e71651d0de42efd6aa69eeec20a7ed4b12f526f77863eb6b0ee0d1e2bd",
      "video_gif": "../episodes/36743/full_episode/real_full_episode.gif",
      "legacy_act_jsonl": "../episodes/36743/full_episode/real_episode_act_windows.jsonl",
      "legacy_act_count": 275,
      "terminal_action_policy": "retained_without_supervision"
    },
    "adapted_simulation": {
      "scope": "adapted_simulation_only",
      "raw_real_replay_passed": false,
      "run_json": "36743/sim_run.json",
      "trace_npz": "36743/sim_trace.npz",
      "trace_sha256": "39e2592478f32449d9a90e70a8f1fdf24ba93e57a38d8dd11cf021375f4e0c83",
      "mujoco_version": "3.3.7",
      "model_sha256": "9a13076e0ada11c400ec6d242911bcabe3842c0a014ff18fb83781b858bedbc1",
      "guide_revision": "c24f404c2c07d26c2b5adeec07068d177e28106d",
      "physics_substeps_per_control_tick": 20
    }
  },
  "timeline": [
    {
      "segment_id": "interval_00",
      "role": "unlabeled_context",
      "source_action_interval": [
        0,
        159
      ],
      "source_state_interval": [
        0,
        160
      ],
      "source_annotation": null,
      "real_observations": [
        {
          "role": "entry",
          "frame": 1,
          "timestamp_s": 0.03333333507180214,
          "images": [
            "36743_integrated/images/real_f00001_cam_high.jpg",
            "36743_integrated/images/real_f00001_cam_low.jpg",
            "36743_integrated/images/real_f00001_cam_left_wrist.jpg",
            "36743_integrated/images/real_f00001_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 79,
          "timestamp_s": 2.633333444595337,
          "images": [
            "36743_integrated/images/real_f00079_cam_high.jpg",
            "36743_integrated/images/real_f00079_cam_low.jpg",
            "36743_integrated/images/real_f00079_cam_left_wrist.jpg",
            "36743_integrated/images/real_f00079_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 159,
          "timestamp_s": 5.300000190734863,
          "images": [
            "36743/images/real_f00159_cam_high.jpg",
            "36743/images/real_f00159_cam_low.jpg",
            "36743/images/real_f00159_cam_left_wrist.jpg",
            "36743/images/real_f00159_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 4,
      "fast": null,
      "simulation_status": "fact_only",
      "simulation_stages": []
    },
    {
      "segment_id": "interval_01",
      "role": "object_interaction",
      "source_action_interval": [
        159,
        621
      ],
      "source_state_interval": [
        159,
        622
      ],
      "source_annotation": {
        "text": "Put the right big violet dice into the green bin",
        "timestamp_s": 5.300000190734863,
        "frame": 159,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 159,
          "timestamp_s": 5.300000190734863,
          "images": [
            "36743/images/real_f00159_cam_high.jpg",
            "36743/images/real_f00159_cam_low.jpg",
            "36743/images/real_f00159_cam_left_wrist.jpg",
            "36743/images/real_f00159_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 390,
          "timestamp_s": 13.0,
          "images": [
            "36743_integrated/images/real_f00390_cam_high.jpg",
            "36743_integrated/images/real_f00390_cam_low.jpg",
            "36743_integrated/images/real_f00390_cam_left_wrist.jpg",
            "36743_integrated/images/real_f00390_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 621,
          "timestamp_s": 20.700000762939453,
          "images": [
            "36743/images/real_f00621_cam_high.jpg",
            "36743/images/real_f00621_cam_low.jpg",
            "36743/images/real_f00621_cam_left_wrist.jpg",
            "36743/images/real_f00621_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 35,
      "fast": {
        "source_action_window": [
          159,
          179
        ],
        "turn": {
          "sample_id": "ep36743_f00159_fast",
          "sample_type": "fast_real",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f00159_cam_high.jpg",
            "36743/images/real_f00159_cam_low.jpg",
            "36743/images/real_f00159_cam_left_wrist.jpg",
            "36743/images/real_f00159_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the right big violet dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":0.41}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[7,4,4,5]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll -4.6\",\"rotate pitch -1.8\",\"move y -0.9\",\"move z +21.3\"],\"right\":[\"rotate roll +0.1\",\"move z +0.3\"]},{\"left\":[\"rotate roll -1.6\",\"rotate pitch +2.3\",\"rotate yaw -0.1\",\"move y +0.1\",\"move z +5.3\"],\"right\":[\"wait\"]},{\"left\":[\"rotate roll -0.1\",\"rotate pitch +0.5\",\"rotate yaw +1.8\",\"move x +5.8\",\"move y +0.9\",\"move z +0.2\"],\"right\":[\"rotate roll -0.1\",\"rotate pitch -1.1\",\"rotate yaw -0.2\",\"move x +0.3\",\"move y -0.3\",\"move z +1.7\"]},{\"left\":[\"rotate pitch +0.1\",\"rotate yaw +3.2\",\"move x +10.0\",\"move y +2.1\",\"move z +0.2\"],\"right\":[\"rotate roll +2.6\",\"rotate pitch -3.4\",\"rotate yaw -0.5\",\"move x +0.1\",\"move y -2.0\",\"move z +16.3\",\"grip +0.01\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the right big violet dice inside the green bin.",
          "Move the right big violet dice into the green bin."
        ]
      },
      "simulation_status": "adapted_simulation_review_only",
      "simulation_stages": [
        {
          "stage": "grasp",
          "fork_group_id": "ep36743_t1_grasp_v1",
          "object_name": "large violet die on the right",
          "active_arm": "right",
          "parent_control_interval": [
            162,
            269
          ],
          "intervention": "wrong_lateral_offset",
          "goal_predicate": {
            "bilateral_contact": {
              "min": 1
            },
            "rise_m": {
              "min": 0.03
            }
          },
          "goal_consecutive_ticks": 3,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "b993f79735cfffd39012fb3ca466e6ab219d320ce04df5129cd615a75133f7cb",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    -127.37,
                    393.87,
                    10.74
                  ],
                  "quaternion_xyzw": [
                    -0.35918,
                    0.34779,
                    0.620702,
                    0.603954
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                -12.802,
                39.415,
                1.378
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_end": {
              "checkpoint_sha256": "44c5f27272865f3d426c54dcc7e6e2b94bd299515eda3d12fc367ae227546701",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    -127.41,
                    394.01,
                    138.14
                  ],
                  "quaternion_xyzw": [
                    -0.35933,
                    0.347886,
                    0.620641,
                    0.603872
                  ],
                  "carriage_mm": 32.5
                }
              },
              "object_pos_cm": [
                -12.711,
                39.404,
                13.932
              ],
              "held_by": "right",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "negative_end": {
              "checkpoint_sha256": "9bcfccbcb3b2be9bfe042378eb0fcc70a7bfb18a4a043182acf5ebfd4a6d11af",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    -127.45,
                    329.03,
                    138.47
                  ],
                  "quaternion_xyzw": [
                    -0.358934,
                    0.347709,
                    0.620847,
                    0.603999
                  ],
                  "carriage_mm": 27.85
                }
              },
              "object_pos_cm": [
                -12.802,
                39.415,
                1.378
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "23f6f121f156cc3ec528f594e56803ff7580f63a1ed4c870996ef32643c22c43",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    -127.49,
                    393.87,
                    138.17
                  ],
                  "quaternion_xyzw": [
                    -0.359084,
                    0.347805,
                    0.620785,
                    0.603917
                  ],
                  "carriage_mm": 32.5
                }
              },
              "object_pos_cm": [
                -12.719,
                39.398,
                13.935
              ],
              "held_by": "right",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_placed": {
              "checkpoint_sha256": "1ec1388c2d01c8b1dff8344cded7dc4d72e3072545f11753c57541d214b7a0df",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    62.23,
                    246.32,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086664,
                    0.012949,
                    0.563312,
                    0.821585
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.826,
                36.781,
                1.772
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "28876135d75b6c24fe812b95f4635bbeff9c4d8caa6f002344dab73022c2e38f",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    62.23,
                    246.32,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086664,
                    0.012949,
                    0.563312,
                    0.821585
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.833,
                36.781,
                1.772
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 126,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t1_grasp_v1_nominal_controls",
                "qpos_key": "ep36743_t1_grasp_v1_nominal_qpos",
                "qvel_key": "ep36743_t1_grasp_v1_nominal_qvel",
                "end_state_key": "ep36743_t1_grasp_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 126,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t1_grasp_v1_negative_controls",
                "qpos_key": "ep36743_t1_grasp_v1_negative_qpos",
                "qvel_key": "ep36743_t1_grasp_v1_negative_qvel",
                "end_state_key": "ep36743_t1_grasp_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 182,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t1_grasp_v1_recovery_controls",
                "qpos_key": "ep36743_t1_grasp_v1_recovery_qpos",
                "qvel_key": "ep36743_t1_grasp_v1_recovery_qvel",
                "end_state_key": "ep36743_t1_grasp_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t1_grasp_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large violet die on the right with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[-127.37,393.87,10.74],\"quaternion_xyzw\":[-0.35918,0.34779,0.620702,0.603954],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[30,36,60]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The right jaws are positioned at the die. Close before lifting and check that the die follows.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"move y +0.1\"]},{\"left\":[\"wait\"],\"right\":[\"grip -16.14\"]},{\"left\":[\"wait\"],\"right\":[\"move z +130.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_grasp_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t1_grasp_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large violet die on the right with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[-127.37,393.87,10.74],\"quaternion_xyzw\":[-0.35918,0.34779,0.620702,0.603954],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[30,36,60]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"move y +0.1\"]},{\"left\":[\"wait\"],\"right\":[\"grip -16.14\"]},{\"left\":[\"wait\"],\"right\":[\"move z +130.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large violet die on the right\",\"pos_cm\":[-12.7,39.4,13.9],\"held_by\":\"right\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_grasp_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t1_grasp_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large violet die on the right with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[-127.37,393.87,10.74],\"quaternion_xyzw\":[-0.35918,0.34779,0.620702,0.603954],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[30,36,60]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"move y -65.0\"]},{\"left\":[\"wait\"],\"right\":[\"grip -16.14\"]},{\"left\":[\"wait\"],\"right\":[\"move z +130.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"missed_grasp\",\"failure_code\":\"MISSED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large violet die on the right\",\"pos_cm\":[-12.8,39.4,1.4],\"held_by\":\"none\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_grasp_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t1_grasp_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large violet die on the right with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[-127.45,329.03,138.47],\"quaternion_xyzw\":[-0.358934,0.347709,0.620847,0.603999],\"carriage_mm\":27.85}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[30,56,36,60]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The right gripper is offset and the die remains on the table. Open, realign, descend, close, and lift.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"move y +64.8\",\"grip +16.15\"]},{\"left\":[\"wait\"],\"right\":[\"move z -127.7\"]},{\"left\":[\"wait\"],\"right\":[\"grip -16.14\"]},{\"left\":[\"wait\"],\"right\":[\"move z +130.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_grasp_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Use the right gripper to pick up and raise the large violet die on the right.",
            "Pick up the large violet die on the right and lift it using the right arm."
          ]
        },
        {
          "stage": "release",
          "fork_group_id": "ep36743_t1_release_v1",
          "object_name": "large violet die on the right",
          "active_arm": "right",
          "parent_control_interval": [
            441,
            494
          ],
          "intervention": "tighten_then_withdraw",
          "goal_predicate": {
            "inside_bin": {
              "min": 1
            },
            "floor_contact": {
              "min": 1
            },
            "robot_object_contact": {
              "max": 0
            },
            "linear_speed_m_s": {
              "max": 0.03
            },
            "angular_speed_rad_s": {
              "max": 0.15
            }
          },
          "goal_consecutive_ticks": 5,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "33c391dfab63e1fc673547bb1d9ebee62ba01621f6f8b18dc62407dde5e3bf9f",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    219.09,
                    367.82,
                    18.95
                  ],
                  "quaternion_xyzw": [
                    0.000168,
                    0.405701,
                    0.000114,
                    0.914006
                  ],
                  "carriage_mm": 32.5
                }
              },
              "object_pos_cm": [
                21.818,
                36.752,
                1.794
              ],
              "held_by": "right",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_end": {
              "checkpoint_sha256": "0f0e1c489468dbe54f599fc56a9066e9c42d1533a1cb687b4d9a7b492bfdd720",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    219.12,
                    367.9,
                    77.28
                  ],
                  "quaternion_xyzw": [
                    0.000283,
                    0.405671,
                    0.000166,
                    0.914019
                  ],
                  "carriage_mm": 43.98
                }
              },
              "object_pos_cm": [
                21.823,
                36.764,
                1.772
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "negative_end": {
              "checkpoint_sha256": "35a735e189eb3bff8cf6fc7d9b9588cfb902d0eec94a69d24ccba8582723aebb",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    219.03,
                    367.83,
                    76.99
                  ],
                  "quaternion_xyzw": [
                    -2.1e-05,
                    0.405954,
                    8.6e-05,
                    0.913894
                  ],
                  "carriage_mm": 32.49
                }
              },
              "object_pos_cm": [
                21.762,
                36.753,
                7.44
              ],
              "held_by": "right",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "5c512be2a80b2ccf88b2675bb492d31fa8e2953cbc7265f88cc0f6f4b0d6318b",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    219.05,
                    367.91,
                    77.32
                  ],
                  "quaternion_xyzw": [
                    9.1e-05,
                    0.405925,
                    0.000145,
                    0.913906
                  ],
                  "carriage_mm": 43.98
                }
              },
              "object_pos_cm": [
                21.589,
                36.782,
                1.772
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_placed": {
              "checkpoint_sha256": "541356a37ca6e0bc247249052f570cb884863bd15a66155e2b43305673a409b6",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    62.23,
                    246.32,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086664,
                    0.012949,
                    0.563312,
                    0.821585
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.823,
                36.764,
                1.772
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "6aad412c7755d165b8f75a6de15cdbd18a654d34fb9f56ca017e87b59bacdc28",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 0.99
                },
                "right": {
                  "position_mm": [
                    62.23,
                    246.32,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086664,
                    0.012949,
                    0.563312,
                    0.821585
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.589,
                36.782,
                1.772
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 87,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t1_release_v1_nominal_controls",
                "qpos_key": "ep36743_t1_release_v1_nominal_qpos",
                "qvel_key": "ep36743_t1_release_v1_nominal_qvel",
                "end_state_key": "ep36743_t1_release_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 87,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t1_release_v1_negative_controls",
                "qpos_key": "ep36743_t1_release_v1_negative_qpos",
                "qvel_key": "ep36743_t1_release_v1_negative_qvel",
                "end_state_key": "ep36743_t1_release_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 129,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t1_release_v1_recovery_controls",
                "qpos_key": "ep36743_t1_release_v1_recovery_qpos",
                "qvel_key": "ep36743_t1_release_v1_recovery_qvel",
                "end_state_key": "ep36743_t1_release_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t1_release_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large violet die on the right onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[219.09,367.82,18.95],\"quaternion_xyzw\":[0.000168,0.405701,0.000114,0.914006],\"carriage_mm\":32.5}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The right jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip +11.50\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_release_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t1_release_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large violet die on the right onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[219.09,367.82,18.95],\"quaternion_xyzw\":[0.000168,0.405701,0.000114,0.914006],\"carriage_mm\":32.5}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip +11.50\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large violet die on the right\",\"pos_cm\":[21.8,36.8,1.8],\"held_by\":\"none\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":true}]}}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_release_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t1_release_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large violet die on the right onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[219.09,367.82,18.95],\"quaternion_xyzw\":[0.000168,0.405701,0.000114,0.914006],\"carriage_mm\":32.5}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip -4.64\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"stalled_or_noop\",\"failure_code\":\"RETAINED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large violet die on the right\",\"pos_cm\":[21.8,36.8,7.4],\"held_by\":\"right\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_release_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t1_release_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t1_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large violet die on the right onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[219.03,367.83,76.99],\"quaternion_xyzw\":[-2.1e-05,0.405954,8.6e-05,0.913894],\"carriage_mm\":32.49}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[42,45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The die rose with the right jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"move z -58.0\"]},{\"left\":[\"wait\"],\"right\":[\"grip +11.51\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj1",
              "fork_group_id": "ep36743_t1_release_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Let go of the large violet die on the right at the bottom of the bin before lifting the right gripper away.",
            "Set the large violet die on the right down in the bin with the right gripper, open the jaws, and lift clear."
          ]
        }
      ]
    },
    {
      "segment_id": "interval_02",
      "role": "object_interaction",
      "source_action_interval": [
        621,
        1152
      ],
      "source_state_interval": [
        621,
        1153
      ],
      "source_annotation": {
        "text": "Put the big violet dice into the green bin",
        "timestamp_s": 20.700000762939453,
        "frame": 621,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 621,
          "timestamp_s": 20.700000762939453,
          "images": [
            "36743/images/real_f00621_cam_high.jpg",
            "36743/images/real_f00621_cam_low.jpg",
            "36743/images/real_f00621_cam_left_wrist.jpg",
            "36743/images/real_f00621_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 886,
          "timestamp_s": 29.53333282470703,
          "images": [
            "36743_integrated/images/real_f00886_cam_high.jpg",
            "36743_integrated/images/real_f00886_cam_low.jpg",
            "36743_integrated/images/real_f00886_cam_left_wrist.jpg",
            "36743_integrated/images/real_f00886_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 1152,
          "timestamp_s": 38.400001525878906,
          "images": [
            "36743/images/real_f01152_cam_high.jpg",
            "36743/images/real_f01152_cam_low.jpg",
            "36743/images/real_f01152_cam_left_wrist.jpg",
            "36743/images/real_f01152_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 39,
      "fast": {
        "source_action_window": [
          621,
          631
        ],
        "turn": {
          "sample_id": "ep36743_f00621_fast",
          "sample_type": "fast_real",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f00621_cam_high.jpg",
            "36743/images/real_f00621_cam_low.jpg",
            "36743/images/real_f00621_cam_left_wrist.jpg",
            "36743/images/real_f00621_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the big violet dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[73.17,667.54,194.72],\"quaternion_xyzw\":[-0.052604,-0.012304,-0.558103,0.828011],\"carriage_mm\":0.99},\"right\":{\"position_mm\":[245.57,419.39,142.69],\"quaternion_xyzw\":[-0.291697,0.115763,0.600858,0.735175],\"carriage_mm\":39.93}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[2,3,3,2]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll +0.1\",\"rotate pitch -0.5\",\"move z +0.2\"],\"right\":[\"rotate roll +1.0\",\"rotate pitch -0.8\",\"rotate yaw +0.5\",\"move x -5.0\",\"move y -1.0\",\"move z +14.7\"]},{\"left\":[\"rotate pitch -0.4\",\"rotate yaw +0.4\",\"move x +0.8\",\"move y +0.4\",\"move z +1.0\"],\"right\":[\"rotate roll +4.2\",\"rotate pitch -3.0\",\"rotate yaw +0.2\",\"move x -3.5\",\"move y +1.7\",\"move z +37.7\",\"grip -0.10\"]},{\"left\":[\"rotate roll -0.4\",\"rotate pitch -0.3\",\"rotate yaw +0.1\",\"move x +0.5\",\"move y +0.4\",\"move z +2.0\"],\"right\":[\"rotate roll +1.8\",\"rotate pitch +1.7\",\"rotate yaw -2.7\",\"move x -4.5\",\"move y -8.5\",\"move z +19.9\",\"grip -0.19\"]},{\"left\":[\"rotate pitch +0.3\",\"move z -0.6\"],\"right\":[\"rotate roll +1.6\",\"rotate pitch +2.6\",\"rotate yaw -0.1\",\"move x -10.2\",\"move y -5.7\",\"move z +13.1\",\"grip -0.75\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the big violet dice inside the green bin.",
          "Move the big violet dice into the green bin."
        ]
      },
      "simulation_status": "adapted_simulation_review_only",
      "simulation_stages": [
        {
          "stage": "grasp",
          "fork_group_id": "ep36743_t2_grasp_v1",
          "object_name": "other large violet die",
          "active_arm": "left",
          "parent_control_interval": [
            749,
            812
          ],
          "intervention": "lift_with_open_jaws",
          "goal_predicate": {
            "bilateral_contact": {
              "min": 1
            },
            "rise_m": {
              "min": 0.03
            }
          },
          "goal_consecutive_ticks": 3,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "46bb76964d15d7e42ce5a4ae0c3cb339addd0a517cf61c138f42d05d3507bf6e",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    14.41,
                    547.69,
                    8.88
                  ],
                  "quaternion_xyzw": [
                    0.399957,
                    0.459318,
                    -0.520353,
                    0.598577
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                1.434,
                54.716,
                1.198
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_end": {
              "checkpoint_sha256": "736154bbeb786d854e69c81dd1bd7e9c252c2bdebb0aa42c2f808c5db62b83c0",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    14.41,
                    547.75,
                    48.63
                  ],
                  "quaternion_xyzw": [
                    0.40014,
                    0.459494,
                    -0.520214,
                    0.59844
                  ],
                  "carriage_mm": 30.71
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                1.412,
                54.75,
                5.227
              ],
              "held_by": "left",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "negative_end": {
              "checkpoint_sha256": "b9e8e5b5b55d782d037e55499997d068a0e5d4ee762b904acd211d980ba707c1",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    14.41,
                    547.61,
                    48.85
                  ],
                  "quaternion_xyzw": [
                    0.399917,
                    0.459283,
                    -0.520383,
                    0.598605
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                1.434,
                54.716,
                1.198
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "03a0c878dd6aede2acfed44978c806267a540d156848cba0f357d4f0b16806fe",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    14.4,
                    547.67,
                    48.6
                  ],
                  "quaternion_xyzw": [
                    0.4001,
                    0.459458,
                    -0.520245,
                    0.598468
                  ],
                  "carriage_mm": 30.71
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                1.411,
                54.753,
                5.038
              ],
              "held_by": "left",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_placed": {
              "checkpoint_sha256": "86853b1afce91fc7d25ddd01d9afe40f51b699fedfaf0dca529ba47eb5959f2a",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.22,
                    655.93,
                    153.06
                  ],
                  "quaternion_xyzw": [
                    0.022138,
                    0.036737,
                    -0.652438,
                    0.756627
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.911,
                48.819,
                1.592
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "b78d7f1b8997797a9b8be9e3ef1ac3ca8e70ea3b47d2b5293822f591d41c1fe1",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.22,
                    655.93,
                    153.06
                  ],
                  "quaternion_xyzw": [
                    0.022138,
                    0.036737,
                    -0.652438,
                    0.756627
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.923,
                48.809,
                1.592
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 88,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t2_grasp_v1_nominal_controls",
                "qpos_key": "ep36743_t2_grasp_v1_nominal_qpos",
                "qvel_key": "ep36743_t2_grasp_v1_nominal_qvel",
                "end_state_key": "ep36743_t2_grasp_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 88,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t2_grasp_v1_negative_controls",
                "qpos_key": "ep36743_t2_grasp_v1_negative_qpos",
                "qvel_key": "ep36743_t2_grasp_v1_negative_qvel",
                "end_state_key": "ep36743_t2_grasp_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 136,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t2_grasp_v1_recovery_controls",
                "qpos_key": "ep36743_t2_grasp_v1_recovery_qpos",
                "qvel_key": "ep36743_t2_grasp_v1_recovery_qvel",
                "end_state_key": "ep36743_t2_grasp_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t2_grasp_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the other large violet die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[14.41,547.69,8.88],\"quaternion_xyzw\":[0.399957,0.459318,-0.520353,0.598577],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The left jaws are positioned at the die. Close before lifting and check that the die follows.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"grip -17.93\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_grasp_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t2_grasp_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the other large violet die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[14.41,547.69,8.88],\"quaternion_xyzw\":[0.399957,0.459318,-0.520353,0.598577],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"grip -17.93\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"other large violet die\",\"pos_cm\":[1.4,54.8,5.2],\"held_by\":\"left\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_grasp_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t2_grasp_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the other large violet die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[14.41,547.69,8.88],\"quaternion_xyzw\":[0.399957,0.459318,-0.520353,0.598577],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"missed_grasp\",\"failure_code\":\"MISSED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"other large violet die\",\"pos_cm\":[1.4,54.7,1.2],\"held_by\":\"none\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_grasp_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t2_grasp_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the other large violet die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[14.41,547.61,48.85],\"quaternion_xyzw\":[0.399917,0.459283,-0.520383,0.598605],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[48,36,52]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The left gripper rose without the die. Return to the grasp point, close, and lift again.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"move z -40.0\"],\"right\":[\"wait\"]},{\"left\":[\"grip -17.93\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_grasp_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Use the left gripper to pick up and raise the other large violet die.",
            "Pick up the other large violet die and lift it using the left arm."
          ]
        },
        {
          "stage": "release",
          "fork_group_id": "ep36743_t2_release_v1",
          "object_name": "other large violet die",
          "active_arm": "left",
          "parent_control_interval": [
            1028,
            1081
          ],
          "intervention": "tighten_then_withdraw",
          "goal_predicate": {
            "inside_bin": {
              "min": 1
            },
            "floor_contact": {
              "min": 1
            },
            "robot_object_contact": {
              "max": 0
            },
            "linear_speed_m_s": {
              "max": 0.03
            },
            "angular_speed_rad_s": {
              "max": 0.15
            }
          },
          "goal_consecutive_ticks": 5,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "c1a5e3fc79cd063a96d82ed4f6e714f06d7e26a87dec7eb350e3bd64fb3426da",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    219.22,
                    487.62,
                    16.18
                  ],
                  "quaternion_xyzw": [
                    0.387938,
                    0.387804,
                    -0.591162,
                    0.591303
                  ],
                  "carriage_mm": 30.7
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.891,
                48.836,
                1.597
              ],
              "held_by": "left",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_end": {
              "checkpoint_sha256": "baafad77e1435d9c7054a9ca2d8c3fc0fed8434b6e1ead8004c127146556c385",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    219.28,
                    487.51,
                    74.53
                  ],
                  "quaternion_xyzw": [
                    0.387906,
                    0.387668,
                    -0.591184,
                    0.591391
                  ],
                  "carriage_mm": 43.99
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.904,
                48.834,
                1.592
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "negative_end": {
              "checkpoint_sha256": "99c0db2828ee8a3a9631f38a0ddb2f9fec8028d2a0b7e7392df0ccd5894f3da6",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    219.23,
                    487.64,
                    74.19
                  ],
                  "quaternion_xyzw": [
                    0.38804,
                    0.38805,
                    -0.591075,
                    0.591162
                  ],
                  "carriage_mm": 30.7
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.893,
                48.881,
                7.272
              ],
              "held_by": "left",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "b0af324f50e3da91c9b4c28df31878b3a2f0d8656672f79b89e3b0641adacdc6",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    219.3,
                    487.53,
                    74.54
                  ],
                  "quaternion_xyzw": [
                    0.388006,
                    0.387915,
                    -0.591094,
                    0.591253
                  ],
                  "carriage_mm": 43.99
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.915,
                48.993,
                1.592
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_placed": {
              "checkpoint_sha256": "97db0a089af353352da3d754d89079403bbbb43b4cc7ce7535db61258081dc6d",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.22,
                    655.93,
                    153.06
                  ],
                  "quaternion_xyzw": [
                    0.022138,
                    0.036737,
                    -0.652438,
                    0.756627
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.904,
                48.834,
                1.592
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "ef5b1afecabc6a5eeeb8d8f54d033ada9d74d4170fd9651d02b7dd4cf49cd36c",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.22,
                    655.93,
                    153.06
                  ],
                  "quaternion_xyzw": [
                    0.022138,
                    0.036737,
                    -0.652438,
                    0.756627
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                21.915,
                48.993,
                1.592
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 87,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t2_release_v1_nominal_controls",
                "qpos_key": "ep36743_t2_release_v1_nominal_qpos",
                "qvel_key": "ep36743_t2_release_v1_nominal_qvel",
                "end_state_key": "ep36743_t2_release_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 87,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t2_release_v1_negative_controls",
                "qpos_key": "ep36743_t2_release_v1_negative_qpos",
                "qvel_key": "ep36743_t2_release_v1_negative_qvel",
                "end_state_key": "ep36743_t2_release_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 129,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t2_release_v1_recovery_controls",
                "qpos_key": "ep36743_t2_release_v1_recovery_qpos",
                "qvel_key": "ep36743_t2_release_v1_recovery_qvel",
                "end_state_key": "ep36743_t2_release_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t2_release_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the other large violet die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[219.22,487.62,16.18],\"quaternion_xyzw\":[0.387938,0.387804,-0.591162,0.591303],\"carriage_mm\":30.7},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The left jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"grip +13.30\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_release_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t2_release_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the other large violet die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[219.22,487.62,16.18],\"quaternion_xyzw\":[0.387938,0.387804,-0.591162,0.591303],\"carriage_mm\":30.7},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"grip +13.30\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"other large violet die\",\"pos_cm\":[21.9,48.8,1.6],\"held_by\":\"none\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":true}]}}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_release_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t2_release_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the other large violet die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[219.22,487.62,16.18],\"quaternion_xyzw\":[0.387938,0.387804,-0.591162,0.591303],\"carriage_mm\":30.7},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"grip -4.63\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"stalled_or_noop\",\"failure_code\":\"RETAINED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"other large violet die\",\"pos_cm\":[21.9,48.9,7.3],\"held_by\":\"left\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_release_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t2_release_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t2_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the other large violet die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[219.23,487.64,74.19],\"quaternion_xyzw\":[0.38804,0.38805,-0.591075,0.591162],\"carriage_mm\":30.7},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[42,45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The die rose with the left jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"move z -58.0\"],\"right\":[\"wait\"]},{\"left\":[\"grip +13.30\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj2",
              "fork_group_id": "ep36743_t2_release_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Let go of the other large violet die at the bottom of the bin before lifting the left gripper away.",
            "Set the other large violet die down in the bin with the left gripper, open the jaws, and lift clear."
          ]
        }
      ]
    },
    {
      "segment_id": "interval_03",
      "role": "object_interaction",
      "source_action_interval": [
        1152,
        1638
      ],
      "source_state_interval": [
        1152,
        1639
      ],
      "source_annotation": {
        "text": "Put the big orange dice into the green bin",
        "timestamp_s": 38.400001525878906,
        "frame": 1152,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 1152,
          "timestamp_s": 38.400001525878906,
          "images": [
            "36743/images/real_f01152_cam_high.jpg",
            "36743/images/real_f01152_cam_low.jpg",
            "36743/images/real_f01152_cam_left_wrist.jpg",
            "36743/images/real_f01152_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 1395,
          "timestamp_s": 46.5,
          "images": [
            "36743_integrated/images/real_f01395_cam_high.jpg",
            "36743_integrated/images/real_f01395_cam_low.jpg",
            "36743_integrated/images/real_f01395_cam_left_wrist.jpg",
            "36743_integrated/images/real_f01395_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 1638,
          "timestamp_s": 54.599998474121094,
          "images": [
            "36743/images/real_f01638_cam_high.jpg",
            "36743/images/real_f01638_cam_low.jpg",
            "36743/images/real_f01638_cam_left_wrist.jpg",
            "36743/images/real_f01638_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 38,
      "fast": {
        "source_action_window": [
          1152,
          1160
        ],
        "turn": {
          "sample_id": "ep36743_f01152_fast",
          "sample_type": "fast_real",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f01152_cam_high.jpg",
            "36743/images/real_f01152_cam_low.jpg",
            "36743/images/real_f01152_cam_left_wrist.jpg",
            "36743/images/real_f01152_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the big orange dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[218.77,476.32,172.44],\"quaternion_xyzw\":[0.208334,0.264281,-0.499582,0.798229],\"carriage_mm\":0.76},\"right\":{\"position_mm\":[68.97,288.66,282.94],\"quaternion_xyzw\":[0.010883,-0.053848,0.660179,0.749097],\"carriage_mm\":0.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[2,3,2,1]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll -1.3\",\"rotate pitch -1.3\",\"rotate yaw -1.4\",\"move x -10.7\",\"move y +7.0\",\"move z +24.0\",\"grip -0.24\"],\"right\":[\"rotate roll -0.4\",\"rotate pitch +0.2\",\"rotate yaw +0.1\",\"move x -0.2\",\"move y +0.2\",\"move z -1.9\"]},{\"left\":[\"rotate roll -2.0\",\"rotate pitch -1.3\",\"rotate yaw -1.1\",\"move x -18.2\",\"move y +21.8\",\"move z +39.2\",\"grip -0.11\"],\"right\":[\"rotate roll -0.8\",\"rotate pitch +0.3\",\"move x +0.1\",\"move y +0.3\",\"move z -3.6\"]},{\"left\":[\"rotate roll -3.0\",\"rotate pitch -1.6\",\"rotate yaw -1.2\",\"move x -14.3\",\"move y +12.5\",\"move z +29.4\",\"grip +0.28\"],\"right\":[\"rotate roll -0.5\",\"rotate pitch +0.3\",\"move x -0.1\",\"move y +0.2\",\"move z -2.6\"]},{\"left\":[\"rotate roll -1.3\",\"rotate pitch -0.8\",\"rotate yaw -0.6\",\"move x -6.2\",\"move y +6.7\",\"move z +10.0\",\"grip +0.07\"],\"right\":[\"rotate roll -0.2\",\"rotate pitch +0.1\",\"move x +0.1\",\"move y +0.1\",\"move z -0.7\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the big orange dice inside the green bin.",
          "Move the big orange dice into the green bin."
        ]
      },
      "simulation_status": "adapted_simulation_review_only",
      "simulation_stages": [
        {
          "stage": "grasp",
          "fork_group_id": "ep36743_t3_grasp_v1",
          "object_name": "large orange die",
          "active_arm": "right",
          "parent_control_interval": [
            1336,
            1399
          ],
          "intervention": "lift_with_open_jaws",
          "goal_predicate": {
            "bilateral_contact": {
              "min": 1
            },
            "rise_m": {
              "min": 0.03
            }
          },
          "goal_consecutive_ticks": 3,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "a4046f7a17ca84fcdcf663a1c374d41b768070a57e53864952fd586ee49a5c81",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    -40.69,
                    445.7,
                    12.87
                  ],
                  "quaternion_xyzw": [
                    -0.277129,
                    0.264452,
                    0.667668,
                    0.638345
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                -4.109,
                44.61,
                1.606
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_end": {
              "checkpoint_sha256": "3622e1b9e0563bca9e9dc2dd80326b76cbcdfa47b6cf109e2450462acbbf4aa3",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    -40.68,
                    445.51,
                    52.49
                  ],
                  "quaternion_xyzw": [
                    -0.277487,
                    0.264758,
                    0.667527,
                    0.63821
                  ],
                  "carriage_mm": 34.78
                }
              },
              "object_pos_cm": [
                -4.038,
                44.586,
                5.558
              ],
              "held_by": "right",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "negative_end": {
              "checkpoint_sha256": "cd12852f4c1ed05667c7bbfdfce12bdafdcd755d861fc2a9c3c6f91c0af1164c",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    -40.69,
                    445.72,
                    52.88
                  ],
                  "quaternion_xyzw": [
                    -0.277081,
                    0.264411,
                    0.667689,
                    0.638361
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                -4.109,
                44.61,
                1.606
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "5a4f68b84879ed1b84b585e6517010e8dfa52adddff20f9e80704ba4218a7810",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    -40.67,
                    445.53,
                    52.5
                  ],
                  "quaternion_xyzw": [
                    -0.277438,
                    0.264717,
                    0.667547,
                    0.638227
                  ],
                  "carriage_mm": 34.78
                }
              },
              "object_pos_cm": [
                -4.038,
                44.576,
                5.38
              ],
              "held_by": "right",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_placed": {
              "checkpoint_sha256": "a7ae7a014418d4458118ab9cb2c09cacff791e6c0ca070e5566871c8dca078d2",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    61.98,
                    246.41,
                    188.73
                  ],
                  "quaternion_xyzw": [
                    0.08633,
                    0.012749,
                    0.563924,
                    0.821203
                  ],
                  "carriage_mm": 43.98
                }
              },
              "object_pos_cm": [
                30.966,
                36.657,
                2.0
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "e437587c28bddd49d63c6c6833d37aaed62a83e20aafcb90be9722f6ba827be3",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    61.98,
                    246.41,
                    188.73
                  ],
                  "quaternion_xyzw": [
                    0.08633,
                    0.012749,
                    0.563924,
                    0.821203
                  ],
                  "carriage_mm": 43.98
                }
              },
              "object_pos_cm": [
                30.966,
                36.678,
                2.0
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 88,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t3_grasp_v1_nominal_controls",
                "qpos_key": "ep36743_t3_grasp_v1_nominal_qpos",
                "qvel_key": "ep36743_t3_grasp_v1_nominal_qvel",
                "end_state_key": "ep36743_t3_grasp_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 88,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t3_grasp_v1_negative_controls",
                "qpos_key": "ep36743_t3_grasp_v1_negative_qpos",
                "qvel_key": "ep36743_t3_grasp_v1_negative_qvel",
                "end_state_key": "ep36743_t3_grasp_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 136,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t3_grasp_v1_recovery_controls",
                "qpos_key": "ep36743_t3_grasp_v1_recovery_qpos",
                "qvel_key": "ep36743_t3_grasp_v1_recovery_qvel",
                "end_state_key": "ep36743_t3_grasp_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t3_grasp_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large orange die with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[-40.69,445.7,12.87],\"quaternion_xyzw\":[-0.277129,0.264452,0.667668,0.638345],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The right jaws are positioned at the die. Close before lifting and check that the die follows.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip -13.86\"]},{\"left\":[\"wait\"],\"right\":[\"move z +41.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_grasp_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t3_grasp_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large orange die with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[-40.69,445.7,12.87],\"quaternion_xyzw\":[-0.277129,0.264452,0.667668,0.638345],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip -13.86\"]},{\"left\":[\"wait\"],\"right\":[\"move z +41.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large orange die\",\"pos_cm\":[-4.0,44.6,5.6],\"held_by\":\"right\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_grasp_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t3_grasp_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large orange die with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[-40.69,445.7,12.87],\"quaternion_xyzw\":[-0.277129,0.264452,0.667668,0.638345],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"wait\"]},{\"left\":[\"wait\"],\"right\":[\"move z +41.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"missed_grasp\",\"failure_code\":\"MISSED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large orange die\",\"pos_cm\":[-4.1,44.6,1.6],\"held_by\":\"none\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_grasp_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t3_grasp_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large orange die with the right arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[-40.69,445.72,52.88],\"quaternion_xyzw\":[-0.277081,0.264411,0.667689,0.638361],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[48,36,52]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The right gripper rose without the die. Return to the grasp point, close, and lift again.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"move z -40.0\"]},{\"left\":[\"wait\"],\"right\":[\"grip -13.86\"]},{\"left\":[\"wait\"],\"right\":[\"move z +41.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_grasp_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Use the right gripper to pick up and raise the large orange die.",
            "Pick up the large orange die and lift it using the right arm."
          ]
        },
        {
          "stage": "release",
          "fork_group_id": "ep36743_t3_release_v1",
          "object_name": "large orange die",
          "active_arm": "right",
          "parent_control_interval": [
            1615,
            1668
          ],
          "intervention": "tighten_then_withdraw",
          "goal_predicate": {
            "inside_bin": {
              "min": 1
            },
            "floor_contact": {
              "min": 1
            },
            "robot_object_contact": {
              "max": 0
            },
            "linear_speed_m_s": {
              "max": 0.03
            },
            "angular_speed_rad_s": {
              "max": 0.15
            }
          },
          "goal_consecutive_ticks": 5,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "0be059ac6267c93344436855dfa4f99178d8b73a2f0274d61f04c5957a264243",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    309.43,
                    367.38,
                    23.24
                  ],
                  "quaternion_xyzw": [
                    -0.180394,
                    0.179896,
                    0.683387,
                    0.684162
                  ],
                  "carriage_mm": 34.78
                }
              },
              "object_pos_cm": [
                30.974,
                36.699,
                2.095
              ],
              "held_by": "right",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_end": {
              "checkpoint_sha256": "7056d3ae4a40511123a540201f066812350db4bff05ef018a5cf8a99a121d2b7",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    309.45,
                    367.39,
                    81.6
                  ],
                  "quaternion_xyzw": [
                    -0.180414,
                    0.179782,
                    0.683375,
                    0.684198
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                30.959,
                36.662,
                2.0
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "negative_end": {
              "checkpoint_sha256": "44789dc8d4c7acc9a838d7106aa677efd9160e649a08e12cb0a28a37b9b3a619",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    309.38,
                    367.29,
                    81.21
                  ],
                  "quaternion_xyzw": [
                    -0.180417,
                    0.180328,
                    0.683278,
                    0.684151
                  ],
                  "carriage_mm": 34.78
                }
              },
              "object_pos_cm": [
                30.97,
                36.645,
                7.688
              ],
              "held_by": "right",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "acd42fbf1d4f6548ec22ae66b10c876ef28678b83e2e2a6193019ff42c410435",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    309.4,
                    367.3,
                    81.57
                  ],
                  "quaternion_xyzw": [
                    -0.180438,
                    0.180214,
                    0.683265,
                    0.684188
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                30.94,
                36.393,
                2.0
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_placed": {
              "checkpoint_sha256": "75855f9640ade2b487027a023707b87d2d5909f1112a8e0d593a64a189208384",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    61.98,
                    246.41,
                    188.73
                  ],
                  "quaternion_xyzw": [
                    0.08633,
                    0.012749,
                    0.563924,
                    0.821203
                  ],
                  "carriage_mm": 43.98
                }
              },
              "object_pos_cm": [
                30.959,
                36.662,
                2.0
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "bba6f712ab8e049bc6a33c01649447153c4b4b6976f1dd18c7e0fb2a4c5c9f6b",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021971,
                    0.03673,
                    -0.652308,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    61.98,
                    246.41,
                    188.73
                  ],
                  "quaternion_xyzw": [
                    0.08633,
                    0.012749,
                    0.563924,
                    0.821203
                  ],
                  "carriage_mm": 43.98
                }
              },
              "object_pos_cm": [
                30.94,
                36.393,
                2.0
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 87,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t3_release_v1_nominal_controls",
                "qpos_key": "ep36743_t3_release_v1_nominal_qpos",
                "qvel_key": "ep36743_t3_release_v1_nominal_qvel",
                "end_state_key": "ep36743_t3_release_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 87,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t3_release_v1_negative_controls",
                "qpos_key": "ep36743_t3_release_v1_negative_qpos",
                "qvel_key": "ep36743_t3_release_v1_negative_qvel",
                "end_state_key": "ep36743_t3_release_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 129,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t3_release_v1_recovery_controls",
                "qpos_key": "ep36743_t3_release_v1_recovery_qpos",
                "qvel_key": "ep36743_t3_release_v1_recovery_qvel",
                "end_state_key": "ep36743_t3_release_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t3_release_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large orange die onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[309.43,367.38,23.24],\"quaternion_xyzw\":[-0.180394,0.179896,0.683387,0.684162],\"carriage_mm\":34.78}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The right jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip +9.22\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_release_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t3_release_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large orange die onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[309.43,367.38,23.24],\"quaternion_xyzw\":[-0.180394,0.179896,0.683387,0.684162],\"carriage_mm\":34.78}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip +9.22\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large orange die\",\"pos_cm\":[31.0,36.7,2.0],\"held_by\":\"none\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":true}]}}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_release_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t3_release_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large orange die onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[309.43,367.38,23.24],\"quaternion_xyzw\":[-0.180394,0.179896,0.683387,0.684162],\"carriage_mm\":34.78}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"grip -4.64\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"stalled_or_noop\",\"failure_code\":\"RETAINED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large orange die\",\"pos_cm\":[31.0,36.6,7.7],\"held_by\":\"right\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_release_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t3_release_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t3_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large orange die onto the bin floor, then raise the right gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[30.26,655.95,153.09],\"quaternion_xyzw\":[0.021971,0.03673,-0.652308,0.756745],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[309.38,367.29,81.21],\"quaternion_xyzw\":[-0.180417,0.180328,0.683278,0.684151],\"carriage_mm\":34.78}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[42,45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The die rose with the right jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"wait\"],\"right\":[\"move z -58.0\"]},{\"left\":[\"wait\"],\"right\":[\"grip +9.22\"]},{\"left\":[\"wait\"],\"right\":[\"move z +60.0\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj3",
              "fork_group_id": "ep36743_t3_release_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Let go of the large orange die at the bottom of the bin before lifting the right gripper away.",
            "Set the large orange die down in the bin with the right gripper, open the jaws, and lift clear."
          ]
        }
      ]
    },
    {
      "segment_id": "interval_04",
      "role": "object_interaction",
      "source_action_interval": [
        1638,
        2094
      ],
      "source_state_interval": [
        1638,
        2095
      ],
      "source_annotation": {
        "text": "Put the big red dice into the green bin",
        "timestamp_s": 54.599998474121094,
        "frame": 1638,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 1638,
          "timestamp_s": 54.599998474121094,
          "images": [
            "36743/images/real_f01638_cam_high.jpg",
            "36743/images/real_f01638_cam_low.jpg",
            "36743/images/real_f01638_cam_left_wrist.jpg",
            "36743/images/real_f01638_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 1866,
          "timestamp_s": 62.20000076293945,
          "images": [
            "36743_integrated/images/real_f01866_cam_high.jpg",
            "36743_integrated/images/real_f01866_cam_low.jpg",
            "36743_integrated/images/real_f01866_cam_left_wrist.jpg",
            "36743_integrated/images/real_f01866_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 2094,
          "timestamp_s": 69.80000305175781,
          "images": [
            "36743/images/real_f02094_cam_high.jpg",
            "36743/images/real_f02094_cam_low.jpg",
            "36743/images/real_f02094_cam_left_wrist.jpg",
            "36743/images/real_f02094_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 37,
      "fast": {
        "source_action_window": [
          1638,
          1649
        ],
        "turn": {
          "sample_id": "ep36743_f01638_fast",
          "sample_type": "fast_real",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f01638_cam_high.jpg",
            "36743/images/real_f01638_cam_low.jpg",
            "36743/images/real_f01638_cam_left_wrist.jpg",
            "36743/images/real_f01638_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the big red dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[253.29,505.19,104.85],\"quaternion_xyzw\":[0.091259,0.331353,-0.488607,0.80196],\"carriage_mm\":0.71},\"right\":{\"position_mm\":[253.63,541.52,174.91],\"quaternion_xyzw\":[-0.305808,-0.046264,0.603133,0.735235],\"carriage_mm\":40.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[5,2,2,2]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll +0.4\",\"rotate pitch -1.6\",\"rotate yaw -0.9\",\"move x +0.7\",\"move y +0.5\",\"move z +2.7\",\"grip -0.33\"],\"right\":[\"rotate roll +0.3\",\"rotate pitch +0.7\",\"rotate yaw +0.2\",\"move x -1.4\",\"move y +0.4\",\"move z +0.3\"]},{\"left\":[\"rotate roll -0.5\",\"rotate pitch -1.6\",\"rotate yaw -0.7\",\"move x -0.2\",\"move y +0.2\",\"move z +9.5\"],\"right\":[\"rotate roll +0.4\",\"rotate pitch +0.7\",\"rotate yaw -0.2\",\"move x -0.4\",\"move y -0.6\",\"move z +3.6\"]},{\"left\":[\"rotate roll -1.2\",\"rotate pitch -2.6\",\"rotate yaw -0.1\",\"move x -0.2\",\"move y +1.7\",\"move z +19.3\",\"grip +0.04\"],\"right\":[\"rotate roll +0.9\",\"rotate pitch +1.2\",\"rotate yaw -1.4\",\"move x +1.3\",\"move y -3.3\",\"move z +9.7\",\"grip -0.01\"]},{\"left\":[\"rotate roll -1.4\",\"rotate pitch -2.6\",\"rotate yaw +0.4\",\"move x -0.8\",\"move y +5.5\",\"move z +24.3\",\"grip -0.14\"],\"right\":[\"rotate roll +1.4\",\"rotate pitch +0.2\",\"rotate yaw -2.7\",\"move x +6.7\",\"move y -5.7\",\"move z +16.1\",\"grip -0.28\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the big red dice inside the green bin.",
          "Move the big red dice into the green bin."
        ]
      },
      "simulation_status": "adapted_simulation_review_only",
      "simulation_stages": [
        {
          "stage": "grasp",
          "fork_group_id": "ep36743_t4_grasp_v1",
          "object_name": "large red die",
          "active_arm": "left",
          "parent_control_interval": [
            1923,
            1986
          ],
          "intervention": "lift_with_open_jaws",
          "goal_predicate": {
            "bilateral_contact": {
              "min": 1
            },
            "rise_m": {
              "min": 0.03
            }
          },
          "goal_consecutive_ticks": 3,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "4df48f3c487bf8ce13533f467f0778c6175eb20254ff0934c37d6dd49ea50409",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    -126.31,
                    538.0,
                    12.49
                  ],
                  "quaternion_xyzw": [
                    0.160477,
                    0.346518,
                    -0.385227,
                    0.840102
                  ],
                  "carriage_mm": 43.96
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                -12.677,
                53.78,
                1.536
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_end": {
              "checkpoint_sha256": "a913ea7521ad53cbba85a5b6c8a0ce6daa9d8c54f757e57bfdc63e46f73d75f2",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    -126.32,
                    538.09,
                    52.18
                  ],
                  "quaternion_xyzw": [
                    0.160805,
                    0.34667,
                    -0.385144,
                    0.840015
                  ],
                  "carriage_mm": 34.09
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                -12.664,
                53.796,
                5.535
              ],
              "held_by": "left",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "negative_end": {
              "checkpoint_sha256": "d9f80cd7744853beaa50fba08a2a73c6c576330891a649ee9f8ec8a8a7d2d66e",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    -126.33,
                    537.97,
                    52.45
                  ],
                  "quaternion_xyzw": [
                    0.160425,
                    0.346532,
                    -0.385252,
                    0.840096
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                -12.677,
                53.78,
                1.536
              ],
              "held_by": "none",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "bbe82d0a6defa1606abc4ca0bd734350520ba10a82fa463122eeea20be2212e5",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    -126.34,
                    538.06,
                    52.14
                  ],
                  "quaternion_xyzw": [
                    0.160753,
                    0.346683,
                    -0.385169,
                    0.840008
                  ],
                  "carriage_mm": 34.09
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                -12.689,
                53.821,
                5.328
              ],
              "held_by": "left",
              "inside_bin_xy_extent": false,
              "supported_by_bin_floor": false
            },
            "nominal_placed": {
              "checkpoint_sha256": "f16a3aeefbf9b8e59a63107df80fa7cb3fb1ff7b4d5c6c53897f9edb87974cb6",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021972,
                    0.036731,
                    -0.652307,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                31.016,
                48.943,
                1.93
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "a244847af0c378cdcd09de6533e472bdceeb9168b88175d0a2e5aab19e09d8e9",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021972,
                    0.036731,
                    -0.652307,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                31.02,
                48.857,
                1.93
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 88,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t4_grasp_v1_nominal_controls",
                "qpos_key": "ep36743_t4_grasp_v1_nominal_qpos",
                "qvel_key": "ep36743_t4_grasp_v1_nominal_qvel",
                "end_state_key": "ep36743_t4_grasp_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 88,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t4_grasp_v1_negative_controls",
                "qpos_key": "ep36743_t4_grasp_v1_negative_qpos",
                "qvel_key": "ep36743_t4_grasp_v1_negative_qvel",
                "end_state_key": "ep36743_t4_grasp_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 136,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t4_grasp_v1_recovery_controls",
                "qpos_key": "ep36743_t4_grasp_v1_recovery_qpos",
                "qvel_key": "ep36743_t4_grasp_v1_recovery_qvel",
                "end_state_key": "ep36743_t4_grasp_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "insert",
                "release",
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t4_grasp_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large red die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[-126.31,538.0,12.49],\"quaternion_xyzw\":[0.160477,0.346518,-0.385227,0.840102],\"carriage_mm\":43.96},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The left jaws are positioned at the die. Close before lifting and check that the die follows.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"grip -14.51\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_grasp_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t4_grasp_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large red die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[-126.31,538.0,12.49],\"quaternion_xyzw\":[0.160477,0.346518,-0.385227,0.840102],\"carriage_mm\":43.96},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"grip -14.51\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large red die\",\"pos_cm\":[-12.7,53.8,5.5],\"held_by\":\"left\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_grasp_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t4_grasp_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large red die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[-126.31,538.0,12.49],\"quaternion_xyzw\":[0.160477,0.346518,-0.385227,0.840102],\"carriage_mm\":43.96},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[36,52]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"grip +0.04\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"missed_grasp\",\"failure_code\":\"MISSED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large red die\",\"pos_cm\":[-12.7,53.8,1.5],\"held_by\":\"none\",\"inside_bin_xy_extent\":false,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_grasp_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t4_grasp_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_grasp_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Grasp and lift the large red die with the left arm.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[-126.33,537.97,52.45],\"quaternion_xyzw\":[0.160425,0.346532,-0.385252,0.840096],\"carriage_mm\":44.0},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[48,36,52]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The left gripper rose without the die. Return to the grasp point, close, and lift again.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"move z -40.0\"],\"right\":[\"wait\"]},{\"left\":[\"grip -14.55\"],\"right\":[\"wait\"]},{\"left\":[\"move z +41.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_grasp_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Use the left gripper to pick up and raise the large red die.",
            "Pick up the large red die and lift it using the left arm."
          ]
        },
        {
          "stage": "release",
          "fork_group_id": "ep36743_t4_release_v1",
          "object_name": "large red die",
          "active_arm": "left",
          "parent_control_interval": [
            2202,
            2255
          ],
          "intervention": "tighten_then_withdraw",
          "goal_predicate": {
            "inside_bin": {
              "min": 1
            },
            "floor_contact": {
              "min": 1
            },
            "robot_object_contact": {
              "max": 0
            },
            "linear_speed_m_s": {
              "max": 0.03
            },
            "angular_speed_rad_s": {
              "max": 0.15
            }
          },
          "goal_consecutive_ticks": 5,
          "snapshots": {
            "start": {
              "checkpoint_sha256": "675d0bbcf489a414cd390ece957f30d11e001f9905a42095a96b1241fe96c25d",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    310.05,
                    487.27,
                    23.82
                  ],
                  "quaternion_xyzw": [
                    -0.183075,
                    -0.182129,
                    0.683178,
                    -0.683067
                  ],
                  "carriage_mm": 34.09
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                30.974,
                48.82,
                2.094
              ],
              "held_by": "left",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_end": {
              "checkpoint_sha256": "827419db4fd2bc695623dfb8793adc1dbcf5185bf5890d56b1cc43d93d424590",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_nominal_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    310.07,
                    487.26,
                    82.16
                  ],
                  "quaternion_xyzw": [
                    -0.183079,
                    -0.182023,
                    0.683165,
                    -0.683107
                  ],
                  "carriage_mm": 43.99
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                30.986,
                48.89,
                1.93
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "negative_end": {
              "checkpoint_sha256": "724a338d6f2a199b0edf84d337e782ddb73e9b5c11158182694ada9c5a77bab1",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    310.01,
                    487.37,
                    81.71
                  ],
                  "quaternion_xyzw": [
                    -0.183116,
                    -0.182609,
                    0.683069,
                    -0.683037
                  ],
                  "carriage_mm": 34.08
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                30.971,
                48.873,
                7.689
              ],
              "held_by": "left",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": false
            },
            "recovery_end": {
              "checkpoint_sha256": "0743163cb4b4e305b4784c7c49d3b5e61da3ab1a3875fe54f4629aead7f5df53",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_recovery_end_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    310.03,
                    487.36,
                    82.15
                  ],
                  "quaternion_xyzw": [
                    0.183122,
                    0.182502,
                    -0.683062,
                    0.683071
                  ],
                  "carriage_mm": 43.99
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                31.035,
                49.162,
                1.93
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "nominal_placed": {
              "checkpoint_sha256": "d4ba9943041ee782528e6308d3e08fda64d1418e1ff84487579cfafa5c0b658d",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_nominal_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021972,
                    0.036731,
                    -0.652307,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                30.986,
                48.89,
                1.93
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            },
            "recovery_placed": {
              "checkpoint_sha256": "428edbaa9c7d348770bc15e4d4f3bc74b3d38f3a1f4c379920237365c20b6501",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_recovery_placed_cam_right_wrist.jpg"
              ],
              "robot_state": {
                "left": {
                  "position_mm": [
                    30.26,
                    655.95,
                    153.09
                  ],
                  "quaternion_xyzw": [
                    0.021972,
                    0.036731,
                    -0.652307,
                    0.756745
                  ],
                  "carriage_mm": 44.0
                },
                "right": {
                  "position_mm": [
                    62.09,
                    246.35,
                    188.72
                  ],
                  "quaternion_xyzw": [
                    0.086547,
                    0.012807,
                    0.563608,
                    0.821396
                  ],
                  "carriage_mm": 44.0
                }
              },
              "object_pos_cm": [
                31.035,
                49.162,
                1.93
              ],
              "held_by": "none",
              "inside_bin_xy_extent": true,
              "supported_by_bin_floor": true
            }
          },
          "branches": {
            "nominal": {
              "from": "start",
              "to": "nominal_end",
              "executed_ticks": 87,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t4_release_v1_nominal_controls",
                "qpos_key": "ep36743_t4_release_v1_nominal_qpos",
                "qvel_key": "ep36743_t4_release_v1_nominal_qvel",
                "end_state_key": "ep36743_t4_release_v1_nominal_end"
              }
            },
            "negative": {
              "from": "start",
              "to": "negative_end",
              "executed_ticks": 87,
              "stage_goal_met": false,
              "trace_keys": {
                "controls_key": "ep36743_t4_release_v1_negative_controls",
                "qpos_key": "ep36743_t4_release_v1_negative_qpos",
                "qvel_key": "ep36743_t4_release_v1_negative_qvel",
                "end_state_key": "ep36743_t4_release_v1_negative_end"
              }
            },
            "recovery": {
              "from": "negative_end",
              "to": "recovery_end",
              "executed_ticks": 129,
              "stage_goal_met": true,
              "trace_keys": {
                "controls_key": "ep36743_t4_release_v1_recovery_controls",
                "qpos_key": "ep36743_t4_release_v1_recovery_qpos",
                "qvel_key": "ep36743_t4_release_v1_recovery_qvel",
                "end_state_key": "ep36743_t4_release_v1_recovery_end"
              }
            }
          },
          "continuation": {
            "nominal": {
              "stages": [
                "return"
              ],
              "end_snapshot": "nominal_placed",
              "passed": true
            },
            "recovery": {
              "stages": [
                "return"
              ],
              "end_snapshot": "recovery_placed",
              "passed": true
            }
          },
          "training_turns": [
            {
              "sample_id": "ep36743_t4_release_v1_act",
              "sample_type": "slow_start_plan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large red die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[310.05,487.27,23.82],\"quaternion_xyzw\":[-0.183075,-0.182129,0.683178,-0.683067],\"carriage_mm\":34.09},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The left jaws hold the die low inside the bin. Open, let it settle, then raise the gripper clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"grip +9.91\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_release_v1",
              "cot_style": "free"
            },
            {
              "sample_id": "ep36743_t4_release_v1_predict_a",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large red die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[310.05,487.27,23.82],\"quaternion_xyzw\":[-0.183075,-0.182129,0.683178,-0.683067],\"carriage_mm\":34.09},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"grip +9.91\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"progressed\",\"failure_code\":null,\"stage_goal_met\":true,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large red die\",\"pos_cm\":[31.0,48.9,1.9],\"held_by\":\"none\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":true}]}}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_release_v1",
              "branch_type": "nominal"
            },
            {
              "sample_id": "ep36743_t4_release_v1_predict_b",
              "sample_type": "counterfactual_predict",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_start_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_start_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use the current four views, dual-arm state, fixed timestep schedule, and one candidate to predict the local physical result. Return JSON with outcome_category, failure_code, and after_state. Object positions are in cm in the named frame. Command and robot position units are mm. Mark whether the local stage goal was met with stage_goal_met."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large red die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[310.05,487.27,23.82],\"quaternion_xyzw\":[-0.183075,-0.182129,0.683178,-0.683067],\"carriage_mm\":34.09},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[45,42]},\"command_frame\":\"fineart_trossen_world\",\"candidate\":{\"progress\":null,\"steps\":[{\"left\":[\"grip -4.64\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]},\"object_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "{\"outcome_category\":\"stalled_or_noop\",\"failure_code\":\"RETAINED_GRASP\",\"stage_goal_met\":false,\"after_state\":{\"object_frame\":\"fineart_trossen_world\",\"objects\":[{\"name\":\"large red die\",\"pos_cm\":[31.0,48.9,7.7],\"held_by\":\"left\",\"inside_bin_xy_extent\":true,\"supported_by_bin_floor\":false}]}}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_release_v1",
              "branch_type": "counterfactual"
            },
            {
              "sample_id": "ep36743_t4_release_v1_recover",
              "sample_type": "slow_perturbation_replan",
              "visual_domain": "sim",
              "split_group": "FineART-episode-36743",
              "images": [
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_high.jpg",
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_low.jpg",
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_left_wrist.jpg",
                "36743/images/sim_ep36743_t4_release_v1_negative_end_cam_right_wrist.jpg"
              ],
              "messages": [
                {
                  "role": "system",
                  "content": "Use ee_delta_mm_deg_v3 with the FineART Trossen robot and the fixed schedule. Motion commands use signed world-axis translation in 0.1 mm increments and rotations in 0.1 degrees. Gripper carriage deltas are in 0.01 mm, with positive opening and targets between 0 and 44 mm. Briefly state the observation and action check in <think>, then output JSON with progress and synchronized left and right steps. Use wait for an unchanged arm."
                },
                {
                  "role": "user",
                  "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Put the dice into the bin.\",\"subtask\":\"Release the large red die onto the bin floor, then raise the left gripper clear.\",\"position_unit\":\"mm\",\"state\":{\"left\":{\"position_mm\":[310.01,487.37,81.71],\"quaternion_xyzw\":[-0.183116,-0.182609,0.683069,-0.683037],\"carriage_mm\":34.08},\"right\":{\"position_mm\":[62.09,246.35,188.72],\"quaternion_xyzw\":[0.086547,0.012807,0.563608,0.821396],\"carriage_mm\":44.0}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"control\":{\"source_fps\":30,\"step_ticks\":[42,45,42]},\"command_frame\":\"fineart_trossen_world\"}"
                },
                {
                  "role": "assistant",
                  "content": "<think>The die rose with the left jaws. Lower it back inside the bin, open, and check that it stays before lifting clear.</think>\n{\"progress\":null,\"steps\":[{\"left\":[\"move z -57.9\"],\"right\":[\"wait\"]},{\"left\":[\"grip +9.92\"],\"right\":[\"wait\"]},{\"left\":[\"move z +60.0\"],\"right\":[\"wait\"]}]}"
                }
              ],
              "scene_id": "ep36743_obj4",
              "fork_group_id": "ep36743_t4_release_v1",
              "cot_style": "free"
            }
          ],
          "wording_alternatives": [
            "Let go of the large red die at the bottom of the bin before lifting the left gripper away.",
            "Set the large red die down in the bin with the left gripper, open the jaws, and lift clear."
          ]
        }
      ]
    },
    {
      "segment_id": "interval_05",
      "role": "object_interaction",
      "source_action_interval": [
        2094,
        2442
      ],
      "source_state_interval": [
        2094,
        2443
      ],
      "source_annotation": {
        "text": "Put the green dice into the green bin",
        "timestamp_s": 69.80000305175781,
        "frame": 2094,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 2094,
          "timestamp_s": 69.80000305175781,
          "images": [
            "36743/images/real_f02094_cam_high.jpg",
            "36743/images/real_f02094_cam_low.jpg",
            "36743/images/real_f02094_cam_left_wrist.jpg",
            "36743/images/real_f02094_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 2268,
          "timestamp_s": 75.5999984741211,
          "images": [
            "36743_integrated/images/real_f02268_cam_high.jpg",
            "36743_integrated/images/real_f02268_cam_low.jpg",
            "36743_integrated/images/real_f02268_cam_left_wrist.jpg",
            "36743_integrated/images/real_f02268_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 2442,
          "timestamp_s": 81.4000015258789,
          "images": [
            "36743/images/real_f02442_cam_high.jpg",
            "36743/images/real_f02442_cam_low.jpg",
            "36743/images/real_f02442_cam_left_wrist.jpg",
            "36743/images/real_f02442_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 25,
      "fast": {
        "source_action_window": [
          2094,
          2104
        ],
        "turn": {
          "sample_id": "ep36743_f02094_fast",
          "sample_type": "fast_real_fallback",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f02094_cam_high.jpg",
            "36743/images/real_f02094_cam_low.jpg",
            "36743/images/real_f02094_cam_left_wrist.jpg",
            "36743/images/real_f02094_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the green dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[164.61,425.16,119.37],\"quaternion_xyzw\":[0.133975,0.288968,-0.569683,0.757634],\"carriage_mm\":0.87},\"right\":{\"position_mm\":[183.96,459.45,200.25],\"quaternion_xyzw\":[-0.340713,0.073026,0.599487,0.720554],\"carriage_mm\":39.93}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[4,2,2,2]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll -1.1\",\"rotate pitch -2.2\",\"rotate yaw -2.2\",\"move x -7.6\",\"move y -0.7\",\"move z +15.2\",\"grip -0.04\"],\"right\":[\"rotate roll +0.4\",\"rotate pitch +0.3\",\"rotate yaw -0.4\",\"move x +0.3\",\"move y -1.3\",\"move z +3.3\",\"grip +0.02\"]},{\"left\":[\"rotate roll -1.2\",\"rotate pitch -1.4\",\"rotate yaw -0.9\",\"move x -3.9\",\"move y +1.9\",\"move z +16.4\",\"grip -0.45\"],\"right\":[\"rotate roll -0.8\",\"rotate pitch +1.2\",\"rotate yaw -0.7\",\"move x -1.5\",\"move y -5.1\",\"move z -1.4\",\"grip +0.01\"]},{\"left\":[\"rotate roll -1.6\",\"rotate pitch -1.5\",\"rotate yaw -0.9\",\"move x -5.1\",\"move y +4.5\",\"move z +22.2\",\"grip +0.14\"],\"right\":[\"rotate roll +0.3\",\"rotate pitch -0.2\",\"rotate yaw -0.7\",\"move x +0.7\",\"move y -3.1\",\"move z +5.1\"]},{\"left\":[\"rotate roll -0.8\",\"rotate pitch -1.4\",\"rotate yaw -0.8\",\"move x -5.1\",\"move y +11.4\",\"move z +22.4\",\"grip +0.24\"],\"right\":[\"rotate roll +0.5\",\"rotate pitch -0.1\",\"rotate yaw -2.0\",\"move x +3.1\",\"move y -7.2\",\"move z +9.3\",\"grip -0.05\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the green dice inside the green bin.",
          "Move the green dice into the green bin."
        ]
      },
      "simulation_status": "fact_only",
      "simulation_stages": []
    },
    {
      "segment_id": "interval_06",
      "role": "object_interaction",
      "source_action_interval": [
        2442,
        2646
      ],
      "source_state_interval": [
        2442,
        2647
      ],
      "source_annotation": {
        "text": "Put the violet dice into the green bin",
        "timestamp_s": 81.4000015258789,
        "frame": 2442,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 2442,
          "timestamp_s": 81.4000015258789,
          "images": [
            "36743/images/real_f02442_cam_high.jpg",
            "36743/images/real_f02442_cam_low.jpg",
            "36743/images/real_f02442_cam_left_wrist.jpg",
            "36743/images/real_f02442_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 2544,
          "timestamp_s": 84.80000305175781,
          "images": [
            "36743_integrated/images/real_f02544_cam_high.jpg",
            "36743_integrated/images/real_f02544_cam_low.jpg",
            "36743_integrated/images/real_f02544_cam_left_wrist.jpg",
            "36743_integrated/images/real_f02544_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 2646,
          "timestamp_s": 88.19999694824219,
          "images": [
            "36743/images/real_f02646_cam_high.jpg",
            "36743/images/real_f02646_cam_low.jpg",
            "36743/images/real_f02646_cam_left_wrist.jpg",
            "36743/images/real_f02646_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 18,
      "fast": {
        "source_action_window": [
          2442,
          2450
        ],
        "turn": {
          "sample_id": "ep36743_f02442_fast",
          "sample_type": "fast_real_fallback",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f02442_cam_high.jpg",
            "36743/images/real_f02442_cam_low.jpg",
            "36743/images/real_f02442_cam_left_wrist.jpg",
            "36743/images/real_f02442_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the violet dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[91.15,529.67,216.04],\"quaternion_xyzw\":[-0.008558,0.134039,-0.582598,0.801586],\"carriage_mm\":0.34},\"right\":{\"position_mm\":[202.38,429.62,148.59],\"quaternion_xyzw\":[-0.282718,0.033116,0.493644,0.82176],\"carriage_mm\":32.76}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[1,2,2,3]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll +0.8\",\"rotate pitch -0.3\",\"rotate yaw +0.4\",\"move x +4.8\",\"move y -7.1\",\"move z +1.1\",\"grip +0.02\"],\"right\":[\"rotate roll -0.5\",\"rotate pitch -0.2\",\"rotate yaw -0.9\",\"move x +1.6\",\"move y -4.2\",\"move z +1.8\",\"grip -0.01\"]},{\"left\":[\"rotate roll +1.4\",\"rotate pitch -0.1\",\"rotate yaw +0.5\",\"move x +9.2\",\"move y -14.1\",\"move z -0.2\",\"grip +0.15\"],\"right\":[\"rotate roll +0.8\",\"rotate pitch -0.3\",\"rotate yaw -0.1\",\"move x -0.3\",\"move y -1.6\",\"move z +8.1\"]},{\"left\":[\"rotate roll +1.7\",\"rotate yaw -0.7\",\"move x +5.2\",\"move y -11.9\",\"move z -3.8\",\"grip -0.17\"],\"right\":[\"rotate roll -0.3\",\"rotate pitch +0.8\",\"rotate yaw -0.1\",\"move x -1.3\",\"move y -2.8\",\"move z +0.9\"]},{\"left\":[\"rotate roll +0.6\",\"rotate pitch -0.6\",\"rotate yaw -1.2\",\"move x +4.4\",\"move y -12.8\",\"move z -0.4\",\"grip +0.03\"],\"right\":[\"rotate roll -0.4\",\"rotate pitch +0.8\",\"rotate yaw -0.1\",\"move x -1.3\",\"move y -3.3\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the violet dice inside the green bin.",
          "Move the violet dice into the green bin."
        ]
      },
      "simulation_status": "fact_only",
      "simulation_stages": []
    },
    {
      "segment_id": "interval_07",
      "role": "object_interaction",
      "source_action_interval": [
        2646,
        2856
      ],
      "source_state_interval": [
        2646,
        2857
      ],
      "source_annotation": {
        "text": "Put the red dice into the green bin",
        "timestamp_s": 88.19999694824219,
        "frame": 2646,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 2646,
          "timestamp_s": 88.19999694824219,
          "images": [
            "36743/images/real_f02646_cam_high.jpg",
            "36743/images/real_f02646_cam_low.jpg",
            "36743/images/real_f02646_cam_left_wrist.jpg",
            "36743/images/real_f02646_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 2751,
          "timestamp_s": 91.69999694824219,
          "images": [
            "36743_integrated/images/real_f02751_cam_high.jpg",
            "36743_integrated/images/real_f02751_cam_low.jpg",
            "36743_integrated/images/real_f02751_cam_left_wrist.jpg",
            "36743_integrated/images/real_f02751_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 2856,
          "timestamp_s": 95.19999694824219,
          "images": [
            "36743/images/real_f02856_cam_high.jpg",
            "36743/images/real_f02856_cam_low.jpg",
            "36743/images/real_f02856_cam_left_wrist.jpg",
            "36743/images/real_f02856_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 17,
      "fast": {
        "source_action_window": [
          2646,
          2656
        ],
        "turn": {
          "sample_id": "ep36743_f02646_fast",
          "sample_type": "fast_real_fallback",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f02646_cam_high.jpg",
            "36743/images/real_f02646_cam_low.jpg",
            "36743/images/real_f02646_cam_left_wrist.jpg",
            "36743/images/real_f02646_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the red dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[194.13,389.2,162.49],\"quaternion_xyzw\":[0.048504,0.237183,-0.571919,0.783773],\"carriage_mm\":0.03},\"right\":{\"position_mm\":[168.29,438.17,197.66],\"quaternion_xyzw\":[-0.163026,-0.07351,0.556272,0.811529],\"carriage_mm\":34.3}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[3,2,2,3]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll +0.3\",\"rotate pitch -0.6\",\"rotate yaw +0.3\",\"move x +1.8\",\"move y +0.8\",\"move z -0.5\"],\"right\":[\"rotate pitch +0.1\",\"rotate yaw -0.2\",\"move x +0.6\",\"move y -0.3\",\"move z -0.2\"]},{\"left\":[\"rotate roll -0.1\",\"rotate pitch -0.8\",\"rotate yaw -2.4\",\"move x -7.9\",\"move y -1.4\",\"move z +3.7\"],\"right\":[\"rotate roll -0.5\",\"rotate pitch +0.5\",\"move x -0.3\",\"move z -2.8\"]},{\"left\":[\"rotate roll -1.0\",\"rotate pitch -1.5\",\"rotate yaw -2.5\",\"move x -11.2\",\"move y -0.7\",\"move z +13.7\"],\"right\":[\"rotate roll -0.7\",\"rotate pitch +1.0\",\"rotate yaw -0.3\",\"move x +0.3\",\"move y -1.6\",\"move z -2.9\"]},{\"left\":[\"rotate roll -1.2\",\"rotate pitch -3.3\",\"rotate yaw -3.0\",\"move x -20.3\",\"move y +7.3\",\"move z +30.3\"],\"right\":[\"rotate roll -1.0\",\"rotate pitch +1.9\",\"rotate yaw -1.8\",\"move x +3.4\",\"move y -7.9\",\"move z +1.3\",\"grip -0.07\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the red dice inside the green bin.",
          "Move the red dice into the green bin."
        ]
      },
      "simulation_status": "fact_only",
      "simulation_stages": []
    },
    {
      "segment_id": "interval_08",
      "role": "object_interaction",
      "source_action_interval": [
        2856,
        3087
      ],
      "source_state_interval": [
        2856,
        3088
      ],
      "source_annotation": {
        "text": "Put the orange dice into the green bin",
        "timestamp_s": 95.19999694824219,
        "frame": 2856,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 2856,
          "timestamp_s": 95.19999694824219,
          "images": [
            "36743/images/real_f02856_cam_high.jpg",
            "36743/images/real_f02856_cam_low.jpg",
            "36743/images/real_f02856_cam_left_wrist.jpg",
            "36743/images/real_f02856_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 2971,
          "timestamp_s": 99.03333282470703,
          "images": [
            "36743_integrated/images/real_f02971_cam_high.jpg",
            "36743_integrated/images/real_f02971_cam_low.jpg",
            "36743_integrated/images/real_f02971_cam_left_wrist.jpg",
            "36743_integrated/images/real_f02971_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 3087,
          "timestamp_s": 102.9000015258789,
          "images": [
            "36743/images/real_f03087_cam_high.jpg",
            "36743/images/real_f03087_cam_low.jpg",
            "36743/images/real_f03087_cam_left_wrist.jpg",
            "36743/images/real_f03087_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 20,
      "fast": {
        "source_action_window": [
          2856,
          2865
        ],
        "turn": {
          "sample_id": "ep36743_f02856_fast",
          "sample_type": "fast_real_fallback",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f02856_cam_high.jpg",
            "36743/images/real_f02856_cam_low.jpg",
            "36743/images/real_f02856_cam_left_wrist.jpg",
            "36743/images/real_f02856_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the orange dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[192.17,378.65,151.94],\"quaternion_xyzw\":[0.049212,0.265552,-0.545573,0.793354],\"carriage_mm\":0.13},\"right\":{\"position_mm\":[215.63,412.21,188.49],\"quaternion_xyzw\":[-0.291676,-0.049043,0.457965,0.838325],\"carriage_mm\":25.36}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[5,2,1,1]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll +0.7\",\"rotate pitch -0.9\",\"rotate yaw -0.9\",\"move x -2.0\",\"move y +0.1\",\"move z -1.4\",\"grip -0.01\"],\"right\":[\"rotate roll -0.6\",\"rotate pitch -0.4\",\"rotate yaw +0.3\",\"move x -2.4\",\"move y +0.9\",\"move z -1.0\"]},{\"left\":[\"rotate roll +0.3\",\"rotate pitch -2.2\",\"rotate yaw -1.4\",\"move x -3.3\",\"move y +0.3\",\"move z +5.1\"],\"right\":[\"rotate roll +0.4\",\"rotate pitch +1.0\",\"rotate yaw -0.2\",\"move x -0.1\",\"move y -0.2\",\"move z -1.3\"]},{\"left\":[\"rotate roll +0.2\",\"rotate pitch -0.9\",\"rotate yaw -0.7\",\"move x -3.6\",\"move y +1.4\",\"move z +4.8\"],\"right\":[\"rotate roll -0.1\",\"rotate pitch +0.6\",\"rotate yaw -0.1\",\"move x -0.1\",\"move y -0.9\",\"move z -1.1\"]},{\"left\":[\"rotate roll -0.6\",\"rotate pitch -1.3\",\"rotate yaw -0.8\",\"move x -4.4\",\"move y -0.1\",\"move z +9.6\",\"grip -0.01\"],\"right\":[\"rotate roll -0.4\",\"rotate pitch +0.8\",\"rotate yaw -0.2\",\"move x -0.8\",\"move y -1.8\",\"move z -1.7\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the orange dice inside the green bin.",
          "Move the orange dice into the green bin."
        ]
      },
      "simulation_status": "fact_only",
      "simulation_stages": []
    },
    {
      "segment_id": "interval_09",
      "role": "object_interaction",
      "source_action_interval": [
        3087,
        3279
      ],
      "source_state_interval": [
        3087,
        3280
      ],
      "source_annotation": {
        "text": "Put the yellow dice into the green bin",
        "timestamp_s": 102.9000015258789,
        "frame": 3087,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 3087,
          "timestamp_s": 102.9000015258789,
          "images": [
            "36743/images/real_f03087_cam_high.jpg",
            "36743/images/real_f03087_cam_low.jpg",
            "36743/images/real_f03087_cam_left_wrist.jpg",
            "36743/images/real_f03087_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 3183,
          "timestamp_s": 106.0999984741211,
          "images": [
            "36743_integrated/images/real_f03183_cam_high.jpg",
            "36743_integrated/images/real_f03183_cam_low.jpg",
            "36743_integrated/images/real_f03183_cam_left_wrist.jpg",
            "36743_integrated/images/real_f03183_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 3279,
          "timestamp_s": 109.30000305175781,
          "images": [
            "36743_integrated/images/real_f03279_cam_high.jpg",
            "36743_integrated/images/real_f03279_cam_low.jpg",
            "36743_integrated/images/real_f03279_cam_left_wrist.jpg",
            "36743_integrated/images/real_f03279_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 15,
      "fast": {
        "source_action_window": [
          3087,
          3095
        ],
        "turn": {
          "sample_id": "ep36743_f03087_fast",
          "sample_type": "fast_real_fallback",
          "visual_domain": "real",
          "split_group": "FineART-episode-36743",
          "images": [
            "36743/images/real_f03087_cam_high.jpg",
            "36743/images/real_f03087_cam_low.jpg",
            "36743/images/real_f03087_cam_left_wrist.jpg",
            "36743/images/real_f03087_cam_right_wrist.jpg"
          ],
          "messages": [
            {
              "role": "system",
              "content": "Control FineART Trossen with ee_delta_mm_deg_v3. Output JSON with progress and 1 to 4 synchronized steps. Each step gives left and right arrays. Use signed world-axis roll, pitch, yaw in 0.1 degree increments then x, y, z in 0.1 mm increments then grip in 0.01 mm increments. Positive grip opens the single mirrored carriage, range 0 to 44 mm. Use wait for an unchanged arm and omit zero commands. Use the current pose, then the previous target as origin. In SLOW ACT a brief <think> block may precede the action JSON."
            },
            {
              "role": "user",
              "content": "cam_high <image>\ncam_low <image>\ncam_left_wrist <image>\ncam_right_wrist <image>\n{\"task\":\"Pick & Place Dice\",\"subtask\":\"Put the yellow dice into the green bin\",\"state\":{\"left\":{\"position_mm\":[200.2,388.86,161.28],\"quaternion_xyzw\":[0.03791,0.252695,-0.499655,0.827679],\"carriage_mm\":0.07},\"right\":{\"position_mm\":[212.96,418.51,205.55],\"quaternion_xyzw\":[-0.271071,-0.122267,0.480601,0.824981],\"carriage_mm\":26.74}},\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"command_frame\":\"fineart_trossen_world\",\"position_unit\":\"mm\",\"control\":{\"source_fps\":30,\"step_ticks\":[4,1,1,2]}}"
            },
            {
              "role": "assistant",
              "content": "{\"progress\":null,\"steps\":[{\"left\":[\"rotate roll +0.9\",\"rotate pitch -0.5\",\"rotate yaw -0.5\",\"move x -1.3\",\"move y +3.9\",\"move z +2.2\",\"grip -0.01\"],\"right\":[\"rotate roll +0.1\",\"rotate pitch +0.6\",\"move x -1.8\",\"move y -4.1\",\"move z +5.2\"]},{\"left\":[\"rotate roll +0.9\",\"rotate pitch -0.5\",\"rotate yaw -0.6\",\"move x -1.8\",\"move y +1.7\",\"move z -1.0\"],\"right\":[\"rotate pitch +0.1\",\"rotate yaw -0.2\",\"move x -0.3\",\"move y -1.6\",\"move z +2.2\"]},{\"left\":[\"rotate roll +0.1\",\"rotate pitch -1.3\",\"rotate yaw -1.0\",\"move x -2.9\",\"move y -1.0\",\"move z +3.5\",\"grip +0.01\"],\"right\":[\"rotate roll +0.2\",\"rotate pitch +0.6\",\"rotate yaw -0.1\",\"move x -0.6\",\"move y -1.6\",\"move z +2.1\"]},{\"left\":[\"rotate roll +1.1\",\"rotate pitch -2.3\",\"rotate yaw -2.7\",\"move x -12.3\",\"move y +4.5\",\"move z +13.4\",\"grip -0.01\"],\"right\":[\"rotate roll +0.1\",\"rotate pitch +3.0\",\"rotate yaw -0.2\",\"move x -2.4\",\"move y -5.1\",\"move z +0.6\"]}]}"
            }
          ],
          "scene_id": "ep36743",
          "cot_style": "fast"
        },
        "wording_alternatives": [
          "Place the yellow dice inside the green bin.",
          "Move the yellow dice into the green bin."
        ]
      },
      "simulation_status": "fact_only",
      "simulation_stages": []
    },
    {
      "segment_id": "interval_10",
      "role": "return_and_terminal_context",
      "source_action_interval": [
        3279,
        4090
      ],
      "source_state_interval": [
        3279,
        4091
      ],
      "source_annotation": {
        "text": "Return to Home Position",
        "timestamp_s": 109.30000305175781,
        "frame": 3279,
        "source": "FineART_human_annotation"
      },
      "real_observations": [
        {
          "role": "entry",
          "frame": 3279,
          "timestamp_s": 109.30000305175781,
          "images": [
            "36743_integrated/images/real_f03279_cam_high.jpg",
            "36743_integrated/images/real_f03279_cam_low.jpg",
            "36743_integrated/images/real_f03279_cam_left_wrist.jpg",
            "36743_integrated/images/real_f03279_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "midpoint",
          "frame": 3684,
          "timestamp_s": 122.80000305175781,
          "images": [
            "36743_integrated/images/real_f03684_cam_high.jpg",
            "36743_integrated/images/real_f03684_cam_low.jpg",
            "36743_integrated/images/real_f03684_cam_left_wrist.jpg",
            "36743_integrated/images/real_f03684_cam_right_wrist.jpg"
          ]
        },
        {
          "role": "exit",
          "frame": 4090,
          "timestamp_s": 136.3333282470703,
          "images": [
            "36743_integrated/images/real_f04090_cam_high.jpg",
            "36743_integrated/images/real_f04090_cam_low.jpg",
            "36743_integrated/images/real_f04090_cam_left_wrist.jpg",
            "36743_integrated/images/real_f04090_cam_right_wrist.jpg"
          ]
        }
      ],
      "legacy_window_count": 27,
      "fast": null,
      "simulation_status": "fact_only",
      "simulation_stages": []
    }
  ]
}
```

</details>
