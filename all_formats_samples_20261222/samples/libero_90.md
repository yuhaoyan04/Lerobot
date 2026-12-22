# world_model/libero_no_noops/libero_90_no_noops_lerobot

[返回全部来源和格式目录](../README.md)

格式：`LeRobot v2 · 每集 Parquet + 每集 MP4`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/libero_no_noops/libero_90_no_noops_lerobot/data/chunk-000/episode_000000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=30",
  "bytes": 33740,
  "mtime_ns": 1786950862782244782
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### observation.images.image

![实际媒体](../assets/f0ba16d95aedff8f82f85b10d15066d53e2f331d48bd0fdf3fc78da9df12631e.png)

### observation.images.wrist_image

![实际媒体](../assets/778c52bde3643e877ee415087ce8c88c02c50be4823452fdbb1b9f406f5dabc9.png)

## 原生 Schema

```text
observation.state: list<element: float>
  child 0, element: float
observation.states.ee_state: list<element: float>
  child 0, element: float
observation.states.joint_state: list<element: float>
  child 0, element: float
observation.states.gripper_state: list<element: float>
  child 0, element: float
action: list<element: float>
  child 0, element: float
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
-- schema metadata --
pandas: '{"index_columns": [{"kind": "range", "name": null, "start": 0, "' + 1600
```

## 实际字段与值

```json
{
  "data_row": {
    "observation.state": [
      -0.20232558250427246,
      -0.02607843652367592,
      1.1107984781265259,
      3.0877068042755127,
      -0.31471407413482666,
      0.036414407193660736,
      0.039667628705501556,
      -0.039708901196718216
    ],
    "observation.states.ee_state": [
      -0.20232558250427246,
      -0.02607843652367592,
      1.1107984781265259,
      3.0877068042755127,
      -0.31471407413482666,
      0.036414407193660736
    ],
    "observation.states.joint_state": [
      -0.008455748669803143,
      0.1782236546278,
      -0.03212170675396919,
      -2.227506399154663,
      -0.050869327038526535,
      2.426090717315674,
      0.9873393177986145
    ],
    "observation.states.gripper_state": [
      0.039667628705501556,
      -0.039708901196718216
    ],
    "action": [
      0.04285714402794838,
      -0.12589286267757416,
      -0.4821428656578064,
      0.0,
      0.0,
      -0.04714285582304001,
      1.0
    ],
    "timestamp": 1.5,
    "frame_index": 30,
    "episode_index": 0,
    "index": 30,
    "task_index": 0
  },
  "task_metadata": null,
  "fps": 20,
  "robot_type": "franka",
  "features": {
    "observation.images.image": {
      "dtype": "video",
      "shape": [
        256,
        256,
        3
      ],
      "names": [
        "height",
        "width",
        "rgb"
      ],
      "info": {
        "video.height": 256,
        "video.width": 256,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 20,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.images.wrist_image": {
      "dtype": "video",
      "shape": [
        256,
        256,
        3
      ],
      "names": [
        "height",
        "width",
        "rgb"
      ],
      "info": {
        "video.height": 256,
        "video.width": 256,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 20,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.state": {
      "dtype": "float32",
      "shape": [
        8
      ],
      "names": {
        "motors": [
          "x",
          "y",
          "z",
          "roll",
          "pitch",
          "yaw",
          "gripper",
          "gripper"
        ]
      }
    },
    "observation.states.ee_state": {
      "dtype": "float32",
      "shape": [
        6
      ],
      "names": {
        "motors": [
          "x",
          "y",
          "z",
          "roll",
          "pitch",
          "yaw"
        ]
      }
    },
    "observation.states.joint_state": {
      "dtype": "float32",
      "shape": [
        7
      ],
      "names": {
        "motors": [
          "joint_0",
          "joint_1",
          "joint_2",
          "joint_3",
          "joint_4",
          "joint_5",
          "joint_6"
        ]
      }
    },
    "observation.states.gripper_state": {
      "dtype": "float32",
      "shape": [
        2
      ],
      "names": {
        "motors": [
          "gripper",
          "gripper"
        ]
      }
    },
    "action": {
      "dtype": "float32",
      "shape": [
        7
      ],
      "names": {
        "motors": [
          "x",
          "y",
          "z",
          "roll",
          "pitch",
          "yaw",
          "gripper"
        ]
      }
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

[本条结构化检查记录](../records/libero_90.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
