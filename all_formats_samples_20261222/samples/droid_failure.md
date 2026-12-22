# nvidia/Cosmos3-DROID/failure

[返回全部来源和格式目录](../README.md)

格式：`LeRobot v3 · Franka 分量状态 + MP4`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Cosmos3-DROID/failure/data/chunk-000/file-000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=30",
  "bytes": 78031478,
  "mtime_ns": 1795764054415427316
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### observation.image.exterior_image_1_left

![实际媒体](../assets/87ae8f5c5929d3a53b50c5c835c16eaebe99bbaba5ddeb53f1dba384f6a789b5.png)

### observation.image.exterior_image_2_left

![实际媒体](../assets/4bb4a7d2e1f552c251797f2997cd3e5c015df9e3e3d31d7292780e72440aa8b8.png)

### observation.image.wrist_image_left

![实际媒体](../assets/b191d206e6f1c6f87b07b3e9d82435d7e73e14c2c377867f9d5db3c9c0225817.png)

## 原生 Schema

```text
observation.state.joint_positions: list<element: float>
  child 0, element: float
observation.state.joint_velocities: list<element: float>
  child 0, element: float
observation.state.joint_torques_computed: list<element: float>
  child 0, element: float
observation.state.motor_torques_measured: list<element: float>
  child 0, element: float
observation.state.cartesian_position: list<element: float>
  child 0, element: float
observation.state.gripper_position: float
action.joint_position: list<element: float>
  child 0, element: float
action.joint_velocity: list<element: float>
  child 0, element: float
action.cartesian_position: list<element: float>
  child 0, element: float
action.cartesian_velocity: list<element: float>
  child 0, element: float
action.gripper_position: float
action.gripper_velocity: float
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
-- schema metadata --
pandas: '{"index_columns": [{"kind": "range", "name": null, "start": 0, "' + 2834
```

## 实际字段与值

```json
{
  "data_row": {
    "observation.state.joint_positions": [
      0.152520090341568,
      -0.23302209377288818,
      0.15655741095542908,
      -2.1713078022003174,
      0.3383908271789551,
      1.9566919803619385,
      0.3297702968120575
    ],
    "observation.state.joint_velocities": [
      0.0008117756806313992,
      -0.00046158352051861584,
      -0.0013814170379191637,
      -0.0012724933912977576,
      0.000406530307373032,
      0.000913616269826889,
      -0.0005542821018025279
    ],
    "observation.state.joint_torques_computed": [
      0.16861484944820404,
      -2.4911839962005615,
      0.09709649533033371,
      2.2747459411621094,
      0.0681845098733902,
      0.4755514860153198,
      -0.07914549112319946
    ],
    "observation.state.motor_torques_measured": [
      0.29496854543685913,
      -24.43132781982422,
      -1.0476363897323608,
      25.415956497192383,
      1.1901576519012451,
      2.3972690105438232,
      0.06103178858757019
    ],
    "observation.state.cartesian_position": [
      0.4562538266181946,
      0.17268051207065582,
      0.4944393038749695,
      -2.87691593170166,
      0.0890258252620697,
      -0.13831263780593872
    ],
    "observation.state.gripper_position": 0.0,
    "action.joint_position": [
      0.14694330096244812,
      -0.23289337754249573,
      0.16135698556900024,
      -2.169461250305176,
      0.3391331434249878,
      1.9540629386901855,
      0.329195499420166
    ],
    "action.joint_velocity": [
      -0.027872391045093536,
      0.0006436024559661746,
      0.024008043110370636,
      0.009194416925311089,
      0.003724077483639121,
      -0.013134893029928207,
      -0.002893449505791068
    ],
    "action.cartesian_position": [
      0.45625555515289307,
      0.1726788431406021,
      0.49444279074668884,
      -2.876915216445923,
      0.0890209749341011,
      -0.13831888139247894
    ],
    "action.cartesian_velocity": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ],
    "action.gripper_position": 0.0,
    "action.gripper_velocity": 0.0,
    "timestamp": 2.0,
    "frame_index": 30,
    "episode_index": 0,
    "index": 30,
    "task_index": 0
  },
  "task_metadata": {
    "task_index": 0,
    "task": " |  | "
  },
  "fps": 15,
  "robot_type": "panda",
  "features": {
    "observation.image.exterior_image_1_left": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 15,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.image.exterior_image_2_left": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 15,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.image.wrist_image_left": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 15,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.state.joint_positions": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.joint_velocities": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.joint_torques_computed": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.motor_torques_measured": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.cartesian_position": {
      "dtype": "float32",
      "shape": [
        6
      ]
    },
    "observation.state.gripper_position": {
      "dtype": "float32",
      "shape": [
        1
      ]
    },
    "action.joint_position": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "action.joint_velocity": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "action.cartesian_position": {
      "dtype": "float32",
      "shape": [
        6
      ]
    },
    "action.cartesian_velocity": {
      "dtype": "float32",
      "shape": [
        6
      ]
    },
    "action.gripper_position": {
      "dtype": "float32",
      "shape": [
        1
      ]
    },
    "action.gripper_velocity": {
      "dtype": "float32",
      "shape": [
        1
      ]
    },
    "timestamp": {
      "dtype": "float32",
      "shape": [
        1
      ],
      "names": null
    },
    "frame_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    },
    "episode_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    },
    "index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    },
    "task_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    }
  }
}
```

[本条结构化检查记录](../records/droid_failure.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
