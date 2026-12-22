# world_model/lerobot/metaworld_mt50

[返回全部来源和格式目录](../README.md)

格式：`LeRobot · Parquet 内嵌 PNG + 数值状态/动作`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/lerobot/metaworld_mt50/data/chunk-000/file-000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=30",
  "bytes": 99730976,
  "mtime_ns": 1782444047310245926
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.data_row.observation.image.bytes

![实际媒体](../assets/eeb71581068877bbaac4ca4c08439c3884f3e586cb8c8c6c96339876e3ebc242.png)

## 原生 Schema

```text
observation.state: list<element: float>
  child 0, element: float
action: list<element: float>
  child 0, element: float
next.reward: float
next.success: bool
observation.environment_state: list<element: float>
  child 0, element: float
observation.image: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
task_id: int16
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
-- schema metadata --
huggingface: '{"info": {"features": {"observation.state": {"feature": {"d' + 709
pandas: '{"index_columns": [], "column_indexes": [], "columns": [{"name":' + 1568
```

## 实际字段与值

```json
{
  "data_row": {
    "observation.state": [
      0.11709453910589218,
      0.603463888168335,
      0.06575827300548553,
      0.47126302123069763
    ],
    "action": [
      0.0,
      0.0,
      1.7605681419372559,
      0.6000000238418579
    ],
    "next.reward": 1.883119821548462,
    "next.success": false,
    "observation.environment_state": {
      "source_count": 39,
      "preview": [
        0.11709453910589218,
        0.603463888168335,
        0.06575827300548553,
        0.47126302123069763,
        0.13129423558712006,
        0.6032698154449463,
        0.020747648552060127,
        0.69014972448349,
        0.0009558256715536118,
        0.0033677842002362013,
        0.7236581444740295,
        0.0
      ],
      "truncated": true
    },
    "observation.image": {
      "bytes": {
        "asset_ref": "assets/eeb71581068877bbaac4ca4c08439c3884f3e586cb8c8c6c96339876e3ebc242.png",
        "sha256": "eeb71581068877bbaac4ca4c08439c3884f3e586cb8c8c6c96339876e3ebc242",
        "size_wh": [
          480,
          480
        ],
        "label": "row.data_row.observation.image.bytes"
      },
      "path": "frame_000030.png"
    },
    "task_id": 0,
    "timestamp": 0.375,
    "frame_index": 30,
    "episode_index": 0,
    "index": 30,
    "task_index": 0
  },
  "task_metadata": {
    "task_index": 0,
    "__index_level_0__": "Pick up a nut and place it onto a peg"
  },
  "fps": 80,
  "robot_type": "metaworld",
  "features": {
    "observation.state": {
      "dtype": "float32",
      "shape": [
        4
      ],
      "names": {
        "axes": null
      },
      "fps": 80
    },
    "action": {
      "dtype": "float32",
      "shape": [
        4
      ],
      "names": {
        "axes": [
          "x",
          "y",
          "z",
          "gripper"
        ]
      },
      "fps": 80
    },
    "next.reward": {
      "dtype": "float32",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    },
    "next.success": {
      "dtype": "bool",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    },
    "observation.environment_state": {
      "dtype": "float32",
      "shape": [
        39
      ],
      "names": [
        "keypoints"
      ],
      "fps": 80
    },
    "observation.image": {
      "dtype": "image",
      "shape": [
        3,
        480,
        480
      ],
      "names": [
        "channels",
        "height",
        "width"
      ],
      "fps": 80
    },
    "task_id": {
      "dtype": "int16",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    },
    "timestamp": {
      "dtype": "float32",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    },
    "frame_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    },
    "episode_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    },
    "index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    },
    "task_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null,
      "fps": 80
    }
  }
}
```

[本条结构化检查记录](../records/metaworld.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
