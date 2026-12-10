# FineART 36743 · 第一枚骰子的完整五阶段样本

目标是将右侧大紫色骰子放入容器，松开夹爪并回位。这个完整任务样本含一段真机示教。仿真中的每个阶段各有一条正常动作、一条同起点的错误动作，以及从实际失败末态开始的恢复。

[完整任务 JSON](object_1_sample.json) · [阶段与候选库 JSON](episode.json) · [30 Hz 动作和状态](trajectories.npz)

## 真机示教

源动作帧为 **[159, 621)**，末端观测为 621，时长 15.40 秒。真机与仿真通过物体交互对应，各自使用独立时间轴。

![第一枚骰子的完整真实示教](real_object_1.gif)

| 源帧 159 · 5.30 s | 源帧 274 · 9.13 s | 源帧 390 · 13.00 s |
| --- | --- | --- |
| ![真机关键帧](images/real_00159.jpg) | ![真机关键帧](images/real_00274.jpg) | ![真机关键帧](images/real_00390.jpg) |

| 源帧 505 · 16.83 s | 源帧 621 · 20.70 s |
| --- | --- |
| ![真机关键帧](images/real_00505.jpg) | ![真机关键帧](images/real_00621.jpg) |

## 仿真五阶段数据

位移按仿真世界 XYZ 轴表示。正常和错误动作以共同初态为起点，恢复以对应失败末态为起点。

### 1 · 靠近并对准

正常动作是朝骰子的抓取位置移动，保持夹爪张开并对准。正常仿真动作区间为 `[30, 162)`。

**错误动作** · 横向偏离目标。

**恢复动作** · 退回偏离前的位置，再对准抓取点。

| 共同起点 | 正常末态 |
| --- | --- |
| ![共享初始状态](images/ep36743_t1_approach_start.jpg) | ![正常动作后的状态](images/ep36743_t1_approach_nominal.jpg) |

| 错误末态 | 从错误末态恢复后的画面 |
| --- | --- |
| ![错误动作后的状态](images/ep36743_t1_approach_wrong_direction_wrong.jpg) | ![恢复后的状态](images/ep36743_t1_approach_wrong_direction_repair.jpg) |

| 轨迹 | 本段起点 | 步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 阶段判据 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 共同初态 | 132 / 4.40 s | (0.0, 0.0, 0.0) | (-189.4, 147.5, -177.9) | 通过 |
| 错误 | 共同初态 | 132 / 4.40 s | (0.0, 0.0, 0.0) | (-141.7, 48.6, -142.9) | 未通过 · 抓取点距离 |
| 恢复 | 错误末态 | 96 / 3.20 s | (0.0, 0.0, 0.0) | (-47.7, 98.9, -35.0) | 通过 |

<details>
<summary>数值轨迹索引和检查条件</summary>

分叉组 `ep36743_t1_approach`，反事实样本 `ep36743_t1_approach_wrong_direction`。

共享起始积分状态 SHA-256 为 `924bf7dd1e068e624b6e5d5bd091d15c77d9a8f5f5363783060a56c3b6880a3e`。

| 轨迹 | 动作键 | 位置键 | 速度键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_approach_nominal_controls` | `ep36743_t1_approach_nominal_qpos` | `ep36743_t1_approach_nominal_qvel` |
| 错误 | `ep36743_t1_approach_wrong_direction_wrong_controls` | `ep36743_t1_approach_wrong_direction_wrong_qpos` | `ep36743_t1_approach_wrong_direction_wrong_qvel` |
| 恢复 | `ep36743_t1_approach_wrong_direction_repair_controls` | `ep36743_t1_approach_wrong_direction_repair_qpos` | `ep36743_t1_approach_wrong_direction_repair_qvel` |

**正常的阶段检查**

```json
{
  "grasp_distance_m": {
    "passed": true,
    "minimum": 0.0021432994846122023,
    "maximum": 0.007560271060324914,
    "limits": {
      "max": 0.018
    }
  },
  "jaw_alignment_cos": {
    "passed": true,
    "minimum": 0.9999964253954697,
    "maximum": 0.9999972142067651,
    "limits": {
      "min": 0.97
    }
  },
  "jaw_half_opening_m": {
    "passed": true,
    "minimum": 0.043989449921174054,
    "maximum": 0.04399873081704619,
    "limits": {
      "min": 0.039
    }
  }
}
```

**错误的阶段检查**

```json
{
  "grasp_distance_m": {
    "passed": false,
    "minimum": 0.1164319508064581,
    "maximum": 0.11644591448638708,
    "limits": {
      "max": 0.018
    }
  },
  "jaw_alignment_cos": {
    "passed": true,
    "minimum": 0.9999948449941942,
    "maximum": 0.9999953350976682,
    "limits": {
      "min": 0.97
    }
  },
  "jaw_half_opening_m": {
    "passed": true,
    "minimum": 0.04399901490772561,
    "maximum": 0.04399934808765378,
    "limits": {
      "min": 0.039
    }
  }
}
```

**恢复的阶段检查**

```json
{
  "grasp_distance_m": {
    "passed": true,
    "minimum": 0.0021445113357932404,
    "maximum": 0.007560768012747733,
    "limits": {
      "max": 0.018
    }
  },
  "jaw_alignment_cos": {
    "passed": true,
    "minimum": 0.9999964050180064,
    "maximum": 0.9999971887601371,
    "limits": {
      "min": 0.97
    }
  },
  "jaw_half_opening_m": {
    "passed": true,
    "minimum": 0.043989065853095394,
    "maximum": 0.04399812516705323,
    "limits": {
      "min": 0.039
    }
  }
}
```

</details>

### 2 · 抓住并抬升

正常动作是闭合夹爪，保持夹持并完成垂直抬升。正常仿真动作区间为 `[162, 269)`。

**错误动作** · 保持夹爪张开并抬臂。

**恢复动作** · 张开回退至抓取位，再闭合并抬升。

抓取片段从闭夹前一直播放到垂直抬升结束。骰子在正常动作后升高 **130.7 mm**，夹空后仍在桌面，恢复后升高 **130.7 mm**。两列使用同一个固定近景。

![抓取近景，左侧抓起并抬升，右侧夹空后重新抓起](grasp_fork.gif)

| 共同起点 | 正常末态 |
| --- | --- |
| ![共享初始状态](images/ep36743_t1_grasp_start.jpg) | ![正常动作后的状态](images/ep36743_t1_grasp_nominal.jpg) |

| 错误末态 | 从错误末态恢复后的画面 |
| --- | --- |
| ![错误动作后的状态](images/ep36743_t1_grasp_no_close_wrong.jpg) | ![恢复后的状态](images/ep36743_t1_grasp_no_close_repair.jpg) |

| 轨迹 | 本段起点 | 步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 阶段判据 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 共同初态 | 107 / 3.57 s | (2.2, -0.4, 130.7) | (1.2, -0.3, 130.7) | 通过 |
| 错误 | 共同初态 | 107 / 3.57 s | (0.0, 0.0, 0.0) | (1.2, -0.2, 131.0) | 未通过 · 双侧接触、骰子抬升高度 |
| 恢复 | 错误末态 | 242 / 8.07 s | (2.2, -0.5, 130.7) | (0.0, -0.1, -0.3) | 通过 |

<details>
<summary>数值轨迹索引和检查条件</summary>

分叉组 `ep36743_t1_grasp`，反事实样本 `ep36743_t1_grasp_no_close`。

共享起始积分状态 SHA-256 为 `b993f79735cfffd39012fb3ca466e6ab219d320ce04df5129cd615a75133f7cb`。

| 轨迹 | 动作键 | 位置键 | 速度键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_grasp_nominal_controls` | `ep36743_t1_grasp_nominal_qpos` | `ep36743_t1_grasp_nominal_qvel` |
| 错误 | `ep36743_t1_grasp_no_close_wrong_controls` | `ep36743_t1_grasp_no_close_wrong_qpos` | `ep36743_t1_grasp_no_close_wrong_qvel` |
| 恢复 | `ep36743_t1_grasp_no_close_repair_controls` | `ep36743_t1_grasp_no_close_repair_qpos` | `ep36743_t1_grasp_no_close_repair_qvel` |

**正常的阶段检查**

```json
{
  "bilateral_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "rise_m": {
    "passed": true,
    "minimum": 0.12811209755319158,
    "maximum": 0.13069581564352833,
    "limits": {
      "min": 0.03
    }
  }
}
```

**错误的阶段检查**

```json
{
  "bilateral_contact": {
    "passed": false,
    "minimum": false,
    "maximum": false,
    "limits": {
      "min": 1
    }
  },
  "rise_m": {
    "passed": false,
    "minimum": -1.4919717489236817e-08,
    "maximum": -1.4022775426947298e-08,
    "limits": {
      "min": 0.03
    }
  }
}
```

**恢复的阶段检查**

```json
{
  "bilateral_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "rise_m": {
    "passed": true,
    "minimum": 0.12808227140271522,
    "maximum": 0.13066601813755804,
    "limits": {
      "min": 0.03
    }
  }
}
```

</details>

### 3 · 搬入并下降

正常动作是保持夹持，横向搬到框内并下降。正常仿真动作区间为 `[269, 441)`。

**错误动作** · 持物搬运途中折返。

**恢复动作** · 保持夹持，重新搬入并下降。

| 共同起点 | 正常末态 |
| --- | --- |
| ![共享初始状态](images/ep36743_t1_insert_start.jpg) | ![正常动作后的状态](images/ep36743_t1_insert_nominal.jpg) |

| 错误末态 | 从错误末态恢复后的画面 |
| --- | --- |
| ![错误动作后的状态](images/ep36743_t1_insert_wrong_destination_wrong.jpg) | ![恢复后的状态](images/ep36743_t1_insert_wrong_destination_repair.jpg) |

| 轨迹 | 本段起点 | 步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 阶段判据 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 共同初态 | 172 / 5.73 s | (344.0, -26.2, -126.5) | (345.2, -25.7, -122.5) | 通过 |
| 错误 | 共同初态 | 172 / 5.73 s | (-1.5, -1.8, -98.3) | (-1.5, -0.4, -93.2) | 未通过 · 物体水平投影在框内、骰子底部距框底高度 |
| 恢复 | 错误末态 | 228 / 7.60 s | (344.8, -24.1, -28.5) | (346.8, -25.0, -28.7) | 通过 |

<details>
<summary>数值轨迹索引和检查条件</summary>

分叉组 `ep36743_t1_insert`，反事实样本 `ep36743_t1_insert_wrong_destination`。

共享起始积分状态 SHA-256 为 `a762a1f32557ad185b2a1368c99b9db973e46d1c120a1f7617637347025fc6ef`。

| 轨迹 | 动作键 | 位置键 | 速度键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_insert_nominal_controls` | `ep36743_t1_insert_nominal_qpos` | `ep36743_t1_insert_nominal_qvel` |
| 错误 | `ep36743_t1_insert_wrong_destination_wrong_controls` | `ep36743_t1_insert_wrong_destination_wrong_qpos` | `ep36743_t1_insert_wrong_destination_wrong_qvel` |
| 恢复 | `ep36743_t1_insert_wrong_destination_repair_controls` | `ep36743_t1_insert_wrong_destination_repair_qpos` | `ep36743_t1_insert_wrong_destination_repair_qvel` |

**正常的阶段检查**

```json
{
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_gap_m": {
    "passed": true,
    "minimum": -6.442315635442342e-05,
    "maximum": -6.150917502914521e-05,
    "limits": {
      "min": -0.003,
      "max": 0.008
    }
  },
  "bilateral_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  }
}
```

**错误的阶段检查**

```json
{
  "inside_bin": {
    "passed": false,
    "minimum": false,
    "maximum": false,
    "limits": {
      "min": 1
    }
  },
  "floor_gap_m": {
    "passed": false,
    "minimum": 0.020325996774388212,
    "maximum": 0.020427238358931753,
    "limits": {
      "min": -0.003,
      "max": 0.008
    }
  },
  "bilateral_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  }
}
```

**恢复的阶段检查**

```json
{
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_gap_m": {
    "passed": true,
    "minimum": -0.00025202365496437146,
    "maximum": -0.0001990729771855007,
    "limits": {
      "min": -0.003,
      "max": 0.008
    }
  },
  "bilateral_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  }
}
```

</details>

### 4 · 在框底释放

正常动作是张开夹爪，让骰子由框底承托并稳定。正常仿真动作区间为 `[441, 494)`。

**错误动作** · 未松手便重新抬升。

**恢复动作** · 把持有的物体降回框底后松开。

| 共同起点 | 正常末态 |
| --- | --- |
| ![共享初始状态](images/ep36743_t1_release_start.jpg) | ![正常动作后的状态](images/ep36743_t1_release_nominal.jpg) |

| 错误末态 | 从错误末态恢复后的画面 |
| --- | --- |
| ![错误动作后的状态](images/ep36743_t1_release_lift_before_release_wrong.jpg) | ![恢复后的状态](images/ep36743_t1_release_lift_before_release_repair.jpg) |

| 轨迹 | 本段起点 | 步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 阶段判据 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 共同初态 | 53 / 1.77 s | (0.2, 0.0, -0.2) | (0.3, -0.2, 0.1) | 通过 |
| 错误 | 共同初态 | 53 / 1.77 s | (-0.3, -0.1, 64.2) | (0.2, -0.1, 65.5) | 未通过 · 骰子接触框底、机器人与骰子脱离 |
| 恢复 | 错误末态 | 99 / 3.30 s | (0.1, 0.3, -64.4) | (0.1, -0.1, -65.4) | 通过 |

<details>
<summary>数值轨迹索引和检查条件</summary>

分叉组 `ep36743_t1_release`，反事实样本 `ep36743_t1_release_lift_before_release`。

共享起始积分状态 SHA-256 为 `33c391dfab63e1fc673547bb1d9ebee62ba01621f6f8b18dc62407dde5e3bf9f`。

| 轨迹 | 动作键 | 位置键 | 速度键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_release_nominal_controls` | `ep36743_t1_release_nominal_qpos` | `ep36743_t1_release_nominal_qvel` |
| 错误 | `ep36743_t1_release_lift_before_release_wrong_controls` | `ep36743_t1_release_lift_before_release_wrong_qpos` | `ep36743_t1_release_lift_before_release_wrong_qvel` |
| 恢复 | `ep36743_t1_release_lift_before_release_repair_controls` | `ep36743_t1_release_lift_before_release_repair_qpos` | `ep36743_t1_release_lift_before_release_repair_qvel` |

**正常的阶段检查**

```json
{
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "robot_object_contact": {
    "passed": true,
    "minimum": false,
    "maximum": false,
    "limits": {
      "max": 0
    }
  },
  "linear_speed_m_s": {
    "passed": true,
    "minimum": 1.8476913908429886e-15,
    "maximum": 2.3057654747680117e-14,
    "limits": {
      "max": 0.03
    }
  },
  "angular_speed_rad_s": {
    "passed": true,
    "minimum": 2.698185176951201e-14,
    "maximum": 5.401538915664951e-13,
    "limits": {
      "max": 0.15
    }
  }
}
```

**错误的阶段检查**

```json
{
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_contact": {
    "passed": false,
    "minimum": false,
    "maximum": false,
    "limits": {
      "min": 1
    }
  },
  "robot_object_contact": {
    "passed": false,
    "minimum": true,
    "maximum": true,
    "limits": {
      "max": 0
    }
  },
  "linear_speed_m_s": {
    "passed": true,
    "minimum": 0.00563266908172078,
    "maximum": 0.0074611027791118825,
    "limits": {
      "max": 0.03
    }
  },
  "angular_speed_rad_s": {
    "passed": true,
    "minimum": 0.052812022434096516,
    "maximum": 0.061046834428402606,
    "limits": {
      "max": 0.15
    }
  }
}
```

**恢复的阶段检查**

```json
{
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "robot_object_contact": {
    "passed": true,
    "minimum": false,
    "maximum": false,
    "limits": {
      "max": 0
    }
  },
  "linear_speed_m_s": {
    "passed": true,
    "minimum": 1.8018655065445382e-15,
    "maximum": 1.7876730011007103e-14,
    "limits": {
      "max": 0.03
    }
  },
  "angular_speed_rad_s": {
    "passed": true,
    "minimum": 1.3543224388707854e-14,
    "maximum": 2.70557217201032e-13,
    "limits": {
      "max": 0.15
    }
  }
}
```

</details>

### 5 · 撤离并回位

正常动作是撤离容器并回到初始关节位置。正常仿真动作区间为 `[494, 617)`。

**错误动作** · 撤离后向框边折返。

**恢复动作** · 重走撤离路径并回位。

| 共同起点 | 正常末态 |
| --- | --- |
| ![共享初始状态](images/ep36743_t1_return_start.jpg) | ![正常动作后的状态](images/ep36743_t1_return_nominal.jpg) |

| 错误末态 | 从错误末态恢复后的画面 |
| --- | --- |
| ![错误动作后的状态](images/ep36743_t1_return_reverse_after_withdrawal_wrong.jpg) | ![恢复后的状态](images/ep36743_t1_return_reverse_after_withdrawal_repair.jpg) |

| 轨迹 | 本段起点 | 步数 / 时长 | 骰子位移 XYZ（mm） | 夹爪位移 XYZ（mm） | 阶段判据 |
| --- | --- | --- | --- | --- | --- |
| 正常 | 共同初态 | 123 / 4.10 s | (0.0, 0.0, 0.0) | (-157.2, -121.4, 169.6) | 通过 |
| 错误 | 共同初态 | 123 / 4.10 s | (0.0, 0.0, 0.0) | (-0.1, -0.4, 36.5) | 未通过 · 机械臂回位 |
| 恢复 | 错误末态 | 107 / 3.57 s | (0.0, 0.0, 0.0) | (-157.1, -121.0, 133.1) | 通过 |

<details>
<summary>数值轨迹索引和检查条件</summary>

分叉组 `ep36743_t1_return`，反事实样本 `ep36743_t1_return_reverse_after_withdrawal`。

共享起始积分状态 SHA-256 为 `876b0052b943f8bcef3b0251fa13c3e983124cf834e8bbcf581aa77025f0f307`。

| 轨迹 | 动作键 | 位置键 | 速度键 |
| --- | --- | --- | --- |
| 正常 | `ep36743_t1_return_nominal_controls` | `ep36743_t1_return_nominal_qpos` | `ep36743_t1_return_nominal_qvel` |
| 错误 | `ep36743_t1_return_reverse_after_withdrawal_wrong_controls` | `ep36743_t1_return_reverse_after_withdrawal_wrong_qpos` | `ep36743_t1_return_reverse_after_withdrawal_wrong_qvel` |
| 恢复 | `ep36743_t1_return_reverse_after_withdrawal_repair_controls` | `ep36743_t1_return_reverse_after_withdrawal_repair_qpos` | `ep36743_t1_return_reverse_after_withdrawal_repair_qvel` |

**正常的阶段检查**

```json
{
  "home_error_rad": {
    "passed": true,
    "minimum": 0.00050107154943696,
    "maximum": 0.001030979888786615,
    "limits": {
      "max": 0.025
    }
  },
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "robot_object_contact": {
    "passed": true,
    "minimum": false,
    "maximum": false,
    "limits": {
      "max": 0
    }
  },
  "linear_speed_m_s": {
    "passed": true,
    "minimum": 1.6453528030348006e-15,
    "maximum": 1.6663067649016898e-15,
    "limits": {
      "max": 0.03
    }
  },
  "angular_speed_rad_s": {
    "passed": true,
    "minimum": 9.001469742285847e-16,
    "maximum": 1.0893175139742881e-15,
    "limits": {
      "max": 0.15
    }
  }
}
```

**错误的阶段检查**

```json
{
  "home_error_rad": {
    "passed": false,
    "minimum": 1.8777297993464543,
    "maximum": 1.8777918911511804,
    "limits": {
      "max": 0.025
    }
  },
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "robot_object_contact": {
    "passed": true,
    "minimum": false,
    "maximum": false,
    "limits": {
      "max": 0
    }
  },
  "linear_speed_m_s": {
    "passed": true,
    "minimum": 1.6453528030348006e-15,
    "maximum": 1.6663067649016898e-15,
    "limits": {
      "max": 0.03
    }
  },
  "angular_speed_rad_s": {
    "passed": true,
    "minimum": 9.001469742285847e-16,
    "maximum": 1.0893175139742881e-15,
    "limits": {
      "max": 0.15
    }
  }
}
```

**恢复的阶段检查**

```json
{
  "home_error_rad": {
    "passed": true,
    "minimum": 0.0005010715494369045,
    "maximum": 0.0010309798887865873,
    "limits": {
      "max": 0.025
    }
  },
  "inside_bin": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "floor_contact": {
    "passed": true,
    "minimum": true,
    "maximum": true,
    "limits": {
      "min": 1
    }
  },
  "robot_object_contact": {
    "passed": true,
    "minimum": false,
    "maximum": false,
    "limits": {
      "max": 0
    }
  },
  "linear_speed_m_s": {
    "passed": true,
    "minimum": 1.6408106616476494e-15,
    "maximum": 1.663938139805902e-15,
    "limits": {
      "max": 0.03
    }
  },
  "angular_speed_rad_s": {
    "passed": true,
    "minimum": 8.299986094563765e-16,
    "maximum": 1.1615402141343925e-15,
    "limits": {
      "max": 0.15
    }
  }
}
```

</details>

## 完整五阶段对照

左列正常完成。中列和右列在同一次夹空后分别直接执行剩余动作和先恢复再执行。中列骰子留在桌面，右列骰子稳定在框底。

![完整五阶段对照，正常、夹空后继续、夹空后恢复再继续](full_object_comparison/full_object_comparison.gif)

| 搬入并下降 · 直接继续 | 搬入并下降 · 恢复后继续 |
| --- | --- |
| ![直接继续的末态](full_object_comparison/without_recovery_insert.jpg) | ![恢复并继续的末态](full_object_comparison/after_recovery_insert.jpg) |
| 未通过 · 物体水平投影在框内、骰子底部距框底高度、双侧接触 | 通过 |

| 在框底释放 · 直接继续 | 在框底释放 · 恢复后继续 |
| --- | --- |
| ![直接继续的末态](full_object_comparison/without_recovery_release.jpg) | ![恢复并继续的末态](full_object_comparison/after_recovery_release.jpg) |
| 未通过 · 物体水平投影在框内、骰子接触框底 | 通过 |

| 撤离并回位 · 直接继续 | 撤离并回位 · 恢复后继续 |
| --- | --- |
| ![直接继续的末态](full_object_comparison/without_recovery_return.jpg) | ![恢复并继续的末态](full_object_comparison/after_recovery_return.jpg) |
| 未通过 · 物体水平投影在框内、骰子接触框底 | 通过 |

[两路续跑的实测数据](full_object_comparison/comparison.json) · [续跑数值轨迹](full_object_comparison/continuations.npz)
