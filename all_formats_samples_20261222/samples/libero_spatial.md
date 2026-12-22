# world_model/libero_no_noops/libero_spatial_no_noops_1.0.0_lerobot

[返回全部来源和格式目录](../README.md)

格式：`LeRobot v2 · 每集 Parquet + 每集 MP4`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/libero_no_noops/libero_spatial_no_noops_1.0.0_lerobot/data/chunk-000/episode_000000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=30",
  "bytes": 12708,
  "mtime_ns": 1786950863775696790
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### observation.images.wrist_image

![实际媒体](../assets/37b5b0c4a44416c565e739d906ae549168bffe10613fd77621777afc9750f1d4.png)

### observation.images.image

![实际媒体](../assets/3a0f64e14c35f6396e419027b6fcc99bbfae45f3f7c0b5648a5dd9ca8f1d8e14.png)

## 原生 Schema

```text
observation.state: fixed_size_list<element: float>[8]
  child 0, element: float
action: fixed_size_list<element: float>[7]
  child 0, element: float
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
-- schema metadata --
huggingface: '{"info": {"features": {"observation.state": {"feature": {"d' + 430
```

## 实际字段与值

```json
{
  "data_row": {
    "observation.state": [
      0.08857395499944687,
      -0.0049248491413891315,
      1.0291210412979126,
      3.1206932067871094,
      0.14769196510314941,
      0.20290179550647736,
      0.0396772101521492,
      -0.039699360728263855
    ],
    "action": [
      0.6080357432365417,
      -0.13124999403953552,
      -0.43660715222358704,
      0.0,
      0.007499999832361937,
      -0.0,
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
          "axis_angle1",
          "axis_angle2",
          "axis_angle3",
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
          "axis_angle1",
          "axis_angle2",
          "axis_angle3",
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

[本条结构化检查记录](../records/libero_spatial.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
