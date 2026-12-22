# lerobot/FineART

[返回全部来源和格式目录](../README.md)

格式：`LeRobot v3 · Parquet 状态/动作 + MP4`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "lerobot/FineART/data/chunk-000/file-000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=30",
  "bytes": 115974783,
  "mtime_ns": 1795836849882068751
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### observation.images.cam_high

![实际媒体](../assets/ff8bdaf5159aaa6a30ad90cc3b5cce5d2dbb34453b7360434b4ab9f7e3905508.png)

### observation.images.cam_low

![实际媒体](../assets/07b0160e935fa46b5e5177a237df5434478a2a31a6fa61e19bd8d10ed3f86d8b.png)

### observation.images.cam_left_wrist

![实际媒体](../assets/425fb4a52c3688cc9f1c484f41a3b36218e21c042155674d8ce25823f905198f.png)

### observation.images.cam_right_wrist

![实际媒体](../assets/6ff5e76cd57c995dbf9ad5ce44997de65502cddc989cc2be305c4cc068077604.png)

## 原生 Schema

```text
observation.state: fixed_size_list<element: float>[14]
  child 0, element: float
action: fixed_size_list<element: float>[14]
  child 0, element: float
language_persistent: list<element: struct<role: string not null, content: string, style: string, timestamp: float not nul (... 54 chars omitted)
  child 0, element: struct<role: string not null, content: string, style: string, timestamp: float not null, camera: str (... 39 chars omitted)
      child 0, role: string not null
      child 1, content: string
      child 2, style: string
      child 3, timestamp: float not null
      child 4, camera: string
      child 5, tool_calls: list<element: string>
          child 0, element: string
language_events: list<element: struct<role: string not null, content: string, style: string, camera: string, tool_cal (... 27 chars omitted)
  child 0, element: struct<role: string not null, content: string, style: string, camera: string, tool_calls: list<eleme (... 12 chars omitted)
      child 0, role: string not null
      child 1, content: string
      child 2, style: string
      child 3, camera: string
      child 4, tool_calls: list<element: string>
          child 0, element: string
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
```

## 实际字段与值

```json
{
  "data_row": {
    "observation.state": {
      "source_count": 14,
      "preview": [
        -0.20656901597976685,
        0.006399746052920818,
        0.007057297509163618,
        0.10013733059167862,
        -0.3691830039024353,
        -0.30384528636932373,
        0.012849108316004276,
        -0.12722209095954895,
        0.009727626107633114,
        0.016212711110711098,
        0.188852459192276,
        0.08911867439746857
      ],
      "truncated": true
    },
    "action": {
      "source_count": 14,
      "preview": [
        -0.20695048570632935,
        0.006621812004595995,
        0.007057297509163618,
        0.10051880776882172,
        -0.36913159489631653,
        -0.30384528636932373,
        0.012852445244789124,
        -0.12722209095954895,
        0.009727626107633114,
        0.01625424064695835,
        0.18868118524551392,
        0.08937295526266098
      ],
      "truncated": true
    },
    "language_persistent": [
      {
        "role": "assistant",
        "content": "Put the transparent glass candle holder on the shelf",
        "style": "subtask",
        "timestamp": 1.899999976158142,
        "camera": null,
        "tool_calls": null
      },
      {
        "role": "assistant",
        "content": "Put the top right pink glass candle holder on the shelf aligned with the other glass candle holder",
        "style": "subtask",
        "timestamp": 12.5,
        "camera": null,
        "tool_calls": null
      },
      {
        "role": "assistant",
        "content": "Put the pink glass candle holder on the shelf aligned with the other glass candle holders",
        "style": "subtask",
        "timestamp": 27.0,
        "camera": null,
        "tool_calls": null
      },
      {
        "role": "assistant",
        "content": "Put the right black candle holder on the shelf",
        "style": "subtask",
        "timestamp": 43.29999923706055,
        "camera": null,
        "tool_calls": null
      },
      {
        "role": "assistant",
        "content": "Put the left black candle holder on the shelf aligned with the other black candle holder",
        "style": "subtask",
        "timestamp": 55.900001525878906,
        "camera": null,
        "tool_calls": null
      },
      {
        "role": "assistant",
        "content": "Put the black candle holder on the shelf aligned with the other black candle holder",
        "style": "subtask",
        "timestamp": 68.4000015258789,
        "camera": null,
        "tool_calls": null
      },
      {
        "role": "assistant",
        "content": "Return to Home Position",
        "style": "subtask",
        "timestamp": 77.80000305175781,
        "camera": null,
        "tool_calls": null
      }
    ],
    "language_events": [],
    "timestamp": 1.0,
    "frame_index": 30,
    "episode_index": 0,
    "index": 30,
    "task_index": 51
  },
  "task_metadata": {
    "task_index": 51,
    "task": "Pick & Place candle stick holders"
  },
  "fps": 30,
  "robot_type": "aloha",
  "features": {
    "observation.state": {
      "dtype": "float32",
      "shape": [
        14
      ],
      "names": {
        "source_count": 14,
        "preview": [
          "left_shoulder_pan",
          "left_shoulder_lift",
          "left_elbow_flex",
          "left_wrist_angle",
          "left_wrist_rotate",
          "left_gripper",
          "left_gripper_finger",
          "right_shoulder_pan",
          "right_shoulder_lift",
          "right_elbow_flex",
          "right_wrist_angle",
          "right_wrist_rotate"
        ],
        "truncated": true
      }
    },
    "action": {
      "dtype": "float32",
      "shape": [
        14
      ],
      "names": {
        "source_count": 14,
        "preview": [
          "left_shoulder_pan",
          "left_shoulder_lift",
          "left_elbow_flex",
          "left_wrist_angle",
          "left_wrist_rotate",
          "left_gripper",
          "left_gripper_finger",
          "right_shoulder_pan",
          "right_shoulder_lift",
          "right_elbow_flex",
          "right_wrist_angle",
          "right_wrist_rotate"
        ],
        "truncated": true
      }
    },
    "language_persistent": {
      "dtype": "language",
      "shape": [
        1
      ],
      "names": null
    },
    "language_events": {
      "dtype": "language",
      "shape": [
        1
      ],
      "names": null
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
    },
    "observation.images.cam_high": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "channels"
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "h264",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 30.0,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.images.cam_low": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "channels"
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "h264",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 30.0,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.images.cam_left_wrist": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "channels"
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "h264",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 30.0,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.images.cam_right_wrist": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "channels"
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "h264",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 30.0,
        "video.channels": 3,
        "has_audio": false
      }
    }
  }
}
```

[本条结构化检查记录](../records/fineart.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
