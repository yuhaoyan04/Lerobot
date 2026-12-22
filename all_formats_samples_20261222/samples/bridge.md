# nvidia/BridgeData2_LeRobot_v3

[返回全部来源和格式目录](../README.md)

格式：`LeRobot v3 · WidowX XYZ/RPY + MP4`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/BridgeData2_LeRobot_v3/data/chunk-000/file-000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=7",
  "bytes": 88306415,
  "mtime_ns": 1795763392756660335
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### observation.images.image_0

![实际媒体](../assets/f5cc7b2ebe8df8e9a7af4e143004446c4933231ef4d2852be453ed8a663ee510.png)

### observation.images.image_1

![实际媒体](../assets/dfd5632418943b6894c1baf86704620e50e543702c98be18a3e999f02b216a8f.png)

### observation.images.image_2

![实际媒体](../assets/6face9559d2ad96b9ede20ef422d0a6d2fc234d93e81ba85ff558d8ae4f25755.png)

### observation.images.image_3

![实际媒体](../assets/441da7236f6ffdd8fb4cdfa2d9ce7b8d8df8cf2f7a8e82c530714d92266ce613.png)

## 原生 Schema

```text
observation.state: list<element: float>
  child 0, element: float
action: list<element: float>
  child 0, element: float
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
-- schema metadata --
pandas: '{"index_columns": [{"kind": "range", "name": null, "start": 0, "' + 1126
```

## 实际字段与值

```json
{
  "data_row": {
    "observation.state": [
      0.27265676856040955,
      -0.06886272132396698,
      0.09144163876771927,
      0.3002067506313324,
      -0.4023517072200775,
      -0.6562381386756897,
      1.003452181816101
    ],
    "action": [
      0.010418291203677654,
      0.0008423793478868902,
      -0.013264824636280537,
      0.008349553681910038,
      0.0008387156412936747,
      0.015019787475466728,
      0.5235649943351746
    ],
    "timestamp": 1.399999976158142,
    "frame_index": 7,
    "episode_index": 1,
    "index": 30,
    "task_index": 0
  },
  "task_metadata": {
    "task_index": 0,
    "task": "flip cup upright"
  },
  "fps": 5,
  "robot_type": null,
  "features": {
    "observation.images.image_0": {
      "dtype": "video",
      "shape": [
        480,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "rgb"
      ],
      "info": {
        "video.height": 480,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 5,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.images.image_1": {
      "dtype": "video",
      "shape": [
        480,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "rgb"
      ],
      "info": {
        "video.height": 480,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 5,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.images.image_2": {
      "dtype": "video",
      "shape": [
        480,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "rgb"
      ],
      "info": {
        "video.height": 480,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 5,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.images.image_3": {
      "dtype": "video",
      "shape": [
        480,
        640,
        3
      ],
      "names": [
        "height",
        "width",
        "rgb"
      ],
      "info": {
        "video.height": 480,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 5,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.state": {
      "dtype": "float32",
      "shape": [
        7
      ],
      "names": [
        "state"
      ]
    },
    "action": {
      "dtype": "float32",
      "shape": [
        7
      ],
      "names": [
        "action"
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

[本条结构化检查记录](../records/bridge.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
