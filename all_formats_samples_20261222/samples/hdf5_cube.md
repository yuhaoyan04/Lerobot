# world_model/quentinll/cube

[返回全部来源和格式目录](../README.md)

格式：`HDF5 · 连续轨迹数组 + episode offsets + RGB`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/quentinll/ogbench/cube_single_expert.h5",
  "locator": "row=0",
  "bytes": 101942558720,
  "mtime_ns": 1771470736000000000
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.pixels

![实际媒体](../assets/38c952b38c8e52eaddd4781e0f165a8d71a771d1257804cf34572b653173c42b.png)

## 原生 Schema

```text
{
  "action": {
    "shape": [
      2010000,
      5
    ],
    "dtype": "float32"
  },
  "control": {
    "shape": [
      2010000,
      7
    ],
    "dtype": "float64"
  },
  "ep_idx": {
    "shape": [
      2010000
    ],
    "dtype": "int32"
  },
  "ep_len": {
    "shape": [
      10000
    ],
    "dtype": "int32"
  },
  "ep_offset": {
    "shape": [
      10000
    ],
    "dtype": "int64"
  },
  "id": {
    "shape": [
      2010000
    ],
    "dtype": "int64"
  },
  "observation": {
    "shape": [
      2010000,
      28
    ],
    "dtype": "float64"
  },
  "pixels": {
    "shape": [
      2010000,
      224,
      224,
      3
    ],
    "dtype": "uint8"
  },
  "prev_qpos": {
    "shape": [
      2010000,
      21
    ],
    "dtype": "float64"
  },
  "prev_qvel": {
    "shape": [
      2010000,
      20
    ],
    "dtype": "float64"
  },
  "privileged_block_0_pos": {
    "shape": [
      2010000,
      3
    ],
    "dtype": "float64"
  },
  "privileged_block_0_quat": {
    "shape": [
      2010000,
      4
    ],
    "dtype": "float64"
  },
  "privileged_block_0_yaw": {
    "shape": [
      2010000,
      1
    ],
    "dtype": "float64"
  },
  "privileged_target_block": {
    "shape": [
      2010000
    ],
    "dtype": "int64"
  },
  "privileged_target_block_pos": {
    "shape": [
      2010000,
      3
    ],
    "dtype": "float64"
  },
  "privileged_target_block_yaw": {
    "shape": [
      2010000,
      1
    ],
    "dtype": "float64"
  },
  "privileged_target_task": {
    "shape": [
      2010000
    ],
    "dtype": "object"
  },
  "proprio_effector_pos": {
    "shape": [
      2010000,
      3
    ],
    "dtype": "float64"
  },
  "proprio_effector_yaw": {
    "shape": [
      2010000,
      1
    ],
    "dtype": "float64"
  },
  "proprio_gripper_contact": {
    "shape": [
      2010000,
      1
    ],
    "dtype": "float64"
  },
  "proprio_gripper_opening": {
    "shape": [
      2010000,
      1
    ],
    "dtype": "float64"
  },
  "proprio_gripper_vel": {
    "shape": [
      2010000,
      1
    ],
    "dtype": "float64"
  },
  "proprio_joint_pos": {
    "shape": [
      2010000,
      6
    ],
    "dtype": "float64"
  },
  "proprio_joint_vel": {
    "shape": [
      2010000,
      6
    ],
    "dtype": "float64"
  },
  "qpos": {
    "shape": [
      2010000,
      21
    ],
    "dtype": "float64"
  },
  "qvel": {
    "shape": [
      2010000,
      20
    ],
    "dtype": "float64"
  },
  "render_time": {
    "shape": [
      2010000
    ],
    "dtype": "float64"
  },
  "reward": {
    "shape": [
      2010000
    ],
    "dtype": "float64"
  },
  "step_idx": {
    "shape": [
      2010000
    ],
    "dtype": "int64"
  },
  "success": {
    "shape": [
      2010000
    ],
    "dtype": "bool"
  },
  "target": {
    "shape": [
      2010000,
      28
    ],
    "dtype": "float64"
  },
  "terminated": {
    "shape": [
      2010000
    ],
    "dtype": "bool"
  },
  "time": {
    "shape": [
      2010000,
      1
    ],
    "dtype": "float64"
  },
  "truncated": {
    "shape": [
      2010000
    ],
    "dtype": "bool"
  }
}
```

## 实际字段与值

```json
{
  "action": {
    "shape": [
      5
    ],
    "dtype": "float32",
    "values": [
      0.05934808403253555,
      -0.061226896941661835,
      -0.14093516767024994,
      -0.07329747825860977,
      -0.01652567647397518
    ]
  },
  "control": {
    "shape": [
      7
    ],
    "dtype": "float64",
    "values": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ]
  },
  "ep_idx": 0,
  "ep_len": 201,
  "ep_offset": 0,
  "id": 2921465937231898028,
  "observation": {
    "shape": [
      28
    ],
    "dtype": "float64",
    "values": {
      "source_count": 28,
      "preview": [
        -1.8915937517403114,
        -1.7737725397792483,
        1.8977721962710123,
        -1.6947959832866646,
        -1.5707963267948981,
        2.3002054123835864,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "truncated": true
    }
  },
  "pixels": {
    "asset_ref": "assets/38c952b38c8e52eaddd4781e0f165a8d71a771d1257804cf34572b653173c42b.png",
    "sha256": "38c952b38c8e52eaddd4781e0f165a8d71a771d1257804cf34572b653173c42b",
    "size_wh": [
      224,
      224
    ],
    "label": "row.pixels"
  },
  "prev_qpos": {
    "shape": [
      21
    ],
    "dtype": "float64",
    "values": {
      "source_count": 21,
      "preview": [
        -1.8915937517403114,
        -1.7737725397792483,
        1.8977721962710123,
        -1.6947959832866646,
        -1.5707963267948981,
        2.3002054123835864,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "truncated": true
    }
  },
  "prev_qvel": {
    "shape": [
      20
    ],
    "dtype": "float64",
    "values": {
      "source_count": 20,
      "preview": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "truncated": true
    }
  },
  "privileged_block_0_pos": {
    "shape": [
      3
    ],
    "dtype": "float64",
    "values": [
      0.30315380894230454,
      0.05456338335480515,
      0.02
    ]
  },
  "privileged_block_0_quat": {
    "shape": [
      4
    ],
    "dtype": "float64",
    "values": [
      -0.7793558372791768,
      0.0,
      0.0,
      0.626581581997806
    ]
  },
  "privileged_block_0_yaw": {
    "shape": [
      1
    ],
    "dtype": "float64",
    "values": [
      -1.3543184534064745
    ]
  },
  "privileged_target_block": 0,
  "privileged_target_block_pos": {
    "shape": [
      3
    ],
    "dtype": "float64",
    "values": [
      0.4571747991997863,
      0.004341513095592553,
      0.02
    ]
  },
  "privileged_target_block_yaw": {
    "shape": [
      1
    ],
    "dtype": "float64",
    "values": [
      -3.0017252477770695
    ]
  },
  "privileged_target_task": {
    "binary_bytes": 4,
    "sha256": "4f3c4172a4fe308cebc840da665171f534849b1fca101eaf635d68fb453393db",
    "not_exported": true
  },
  "proprio_effector_pos": {
    "shape": [
      3
    ],
    "dtype": "float64",
    "values": [
      0.4249942696930575,
      -1.1212011300800411e-05,
      0.27499176022208793
    ]
  },
  "proprio_effector_yaw": {
    "shape": [
      1
    ],
    "dtype": "float64",
    "values": [
      -2.6210028373290006
    ]
  },
  "proprio_gripper_contact": {
    "shape": [
      1
    ],
    "dtype": "float64",
    "values": [
      0.0
    ]
  },
  "proprio_gripper_opening": {
    "shape": [
      1
    ],
    "dtype": "float64",
    "values": [
      0.0
    ]
  },
  "proprio_gripper_vel": {
    "shape": [
      1
    ],
    "dtype": "float64",
    "values": [
      0.0
    ]
  },
  "proprio_joint_pos": {
    "shape": [
      6
    ],
    "dtype": "float64",
    "values": [
      -1.8915937517403114,
      -1.7737725397792483,
      1.8977721962710123,
      -1.6947959832866646,
      -1.5707963267948981,
      2.3002054123835864
    ]
  },
  "proprio_joint_vel": {
    "shape": [
      6
    ],
    "dtype": "float64",
    "values": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ]
  },
  "qpos": {
    "shape": [
      21
    ],
    "dtype": "float64",
    "values": {
      "source_count": 21,
      "preview": [
        -1.8915937517403114,
        -1.7737725397792483,
        1.8977721962710123,
        -1.6947959832866646,
        -1.5707963267948981,
        2.3002054123835864,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "truncated": true
    }
  },
  "qvel": {
    "shape": [
      20
    ],
    "dtype": "float64",
    "values": {
      "source_count": 20,
      "preview": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "truncated": true
    }
  },
  "render_time": 0.2662060260772705,
  "reward": {
    "nonfinite_source_value": "nan"
  },
  "step_idx": 0,
  "success": false,
  "target": {
    "shape": [
      28
    ],
    "dtype": "float64",
    "values": {
      "source_count": 28,
      "preview": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ],
      "truncated": true
    }
  },
  "terminated": false,
  "time": {
    "shape": [
      1
    ],
    "dtype": "float64",
    "values": [
      0.0
    ]
  },
  "truncated": false
}
```

[本条结构化检查记录](../records/hdf5_cube.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
