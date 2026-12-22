# world_model/quentinll/reacher

[返回全部来源和格式目录](../README.md)

格式：`HDF5 · 连续轨迹数组 + episode offsets + RGB`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/quentinll/reacher.h5",
  "locator": "row=0",
  "bytes": 98905882624,
  "mtime_ns": 1773358764000000000
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.pixels

![实际媒体](../assets/e8fce998c5f5a3e6a9ba0c7be8bcff9bf2af10c939488161793adc9f792a8b34.png)

## 原生 Schema

```text
{
  "action": {
    "shape": [
      2010000,
      2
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
  "finger_pos": {
    "shape": [
      2010000,
      2
    ],
    "dtype": "float64"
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
      6
    ],
    "dtype": "float32"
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
  "qpos": {
    "shape": [
      2010000,
      2
    ],
    "dtype": "float64"
  },
  "qvel": {
    "shape": [
      2010000,
      2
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
  "score": {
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
    "dtype": "float64"
  },
  "target_pos": {
    "shape": [
      2010000,
      2
    ],
    "dtype": "float64"
  },
  "terminated": {
    "shape": [
      2010000
    ],
    "dtype": "bool"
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
      2
    ],
    "dtype": "float64",
    "values": [
      0.5205307061225211,
      -0.7630248860549171
    ]
  },
  "ep_idx": 0,
  "ep_len": 201,
  "ep_offset": 0,
  "finger_pos": {
    "shape": [
      2
    ],
    "dtype": "float64",
    "values": [
      0.10810095566915223,
      -0.05108587259512275
    ]
  },
  "id": 4967223527871613259,
  "observation": {
    "shape": [
      6
    ],
    "dtype": "float32",
    "values": [
      -1.4907617568969727,
      2.0985865592956543,
      -0.10005436092615128,
      0.16131086647510529,
      0.0,
      0.0
    ]
  },
  "pixels": {
    "asset_ref": "assets/e8fce998c5f5a3e6a9ba0c7be8bcff9bf2af10c939488161793adc9f792a8b34.png",
    "sha256": "e8fce998c5f5a3e6a9ba0c7be8bcff9bf2af10c939488161793adc9f792a8b34",
    "size_wh": [
      224,
      224
    ],
    "label": "row.pixels"
  },
  "qpos": {
    "shape": [
      2
    ],
    "dtype": "float64",
    "values": [
      -1.4907617041592107,
      2.098586657662563
    ]
  },
  "qvel": {
    "shape": [
      2
    ],
    "dtype": "float64",
    "values": [
      0.0,
      0.0
    ]
  },
  "render_time": 0.08681893348693848,
  "reward": {
    "nonfinite_source_value": "nan"
  },
  "score": 0.0,
  "step_idx": 0,
  "success": {
    "nonfinite_source_value": "nan"
  },
  "target_pos": {
    "shape": [
      2
    ],
    "dtype": "float64",
    "values": [
      0.008046597766300538,
      0.11022499038929386
    ]
  },
  "terminated": false,
  "truncated": false
}
```

[本条结构化检查记录](../records/hdf5_reacher.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
