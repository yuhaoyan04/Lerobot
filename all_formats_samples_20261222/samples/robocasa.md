# OpenMOSS-Team/robocasa365-lerobot-v3.0

[返回全部来源和格式目录](../README.md)

格式：`LeRobot v3 · 仿真机器人轨迹 + MP4`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "OpenMOSS-Team/robocasa365-lerobot-v3.0/pretrain-atomic/data/chunk-000/file-000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=30",
  "bytes": 39941691,
  "mtime_ns": 1796091405157912966
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### observation.images.robot0_eye_in_hand

![实际媒体](../assets/ce97f9037cbe567b412c8e5beeca836fadaefc699d3e18f6e93865958bf16476.png)

### observation.images.robot0_agentview_left

![实际媒体](../assets/d7509fffddc8e0920c4d166be0a4b7e30f690a3b54dc44cca8264c4f518814bc.png)

### observation.images.robot0_agentview_right

![实际媒体](../assets/ba5eb670e74767308b7dbd3cf344915a54dac5f058e59f72f3c26900a4eb7f12.png)

## 原生 Schema

```text
annotation.human.task_description: int64
annotation.human.task_name: int64
observation.state: list<element: double>
  child 0, element: double
action: list<element: double>
  child 0, element: double
next.reward: float
next.done: bool
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
-- schema metadata --
pandas: '{"index_columns": [], "column_indexes": [], "columns": [{"name":' + 1484
```

## 实际字段与值

```json
{
  "data_row": {
    "annotation.human.task_description": 0,
    "annotation.human.task_name": 2,
    "observation.state": {
      "source_count": 16,
      "preview": [
        0.8227036893265957,
        -2.4985687107902104,
        0.7000031776006114,
        0.0,
        0.0,
        -1.0,
        4.976952368451748e-06,
        0.1836326551061117,
        -0.023497262553305198,
        0.6764717042900108,
        0.9552481174468994,
        0.049387574195861816
      ],
      "truncated": true
    },
    "action": [
      0.0,
      0.0,
      0.0,
      0.0,
      -1.0,
      -0.0,
      -0.021428571428571432,
      -0.08571428571428573,
      -0.0,
      -0.0,
      -0.0,
      -1.0
    ],
    "next.reward": 0.0,
    "next.done": false,
    "timestamp": 1.5,
    "frame_index": 30,
    "episode_index": 0,
    "index": 30,
    "task_index": 0
  },
  "task_metadata": {
    "task_index": 0,
    "task": "Increase the toaster oven temperature."
  },
  "fps": 20,
  "robot_type": "PandaOmron",
  "features": {
    "observation.images.robot0_eye_in_hand": {
      "dtype": "video",
      "shape": [
        256,
        256,
        3
      ],
      "names": [
        "height",
        "width",
        "channel"
      ],
      "video_info": {
        "video.fps": 20.0,
        "video.codec": "h264",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "has_audio": false
      }
    },
    "observation.images.robot0_agentview_left": {
      "dtype": "video",
      "shape": [
        256,
        256,
        3
      ],
      "names": [
        "height",
        "width",
        "channel"
      ],
      "video_info": {
        "video.fps": 20.0,
        "video.codec": "h264",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "has_audio": false
      }
    },
    "observation.images.robot0_agentview_right": {
      "dtype": "video",
      "shape": [
        256,
        256,
        3
      ],
      "names": [
        "height",
        "width",
        "channel"
      ],
      "video_info": {
        "video.fps": 20.0,
        "video.codec": "h264",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "has_audio": false
      }
    },
    "annotation.human.task_description": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "fps": 20
    },
    "annotation.human.task_name": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "fps": 20
    },
    "observation.state": {
      "dtype": "float64",
      "shape": [
        16
      ],
      "fps": 20
    },
    "action": {
      "dtype": "float64",
      "shape": [
        12
      ],
      "fps": 20
    },
    "next.reward": {
      "dtype": "float32",
      "shape": [
        1
      ],
      "fps": 20
    },
    "next.done": {
      "dtype": "bool",
      "shape": [
        1
      ],
      "fps": 20
    },
    "timestamp": {
      "dtype": "float32",
      "shape": [
        1
      ],
      "fps": 20
    },
    "frame_index": {
      "dtype": "int64",
      "shape": [
        1
      ]
    },
    "episode_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "fps": 20
    },
    "index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "fps": 20
    },
    "task_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "fps": 20
    }
  }
}
```

[本条结构化检查记录](../records/robocasa.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
