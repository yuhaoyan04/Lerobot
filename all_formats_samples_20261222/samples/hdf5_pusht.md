# world_model/quentinll/pusht

[返回全部来源和格式目录](../README.md)

格式：`HDF5 · 连续轨迹数组 + episode offsets + RGB`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/quentinll/pusht_expert_train.h5",
  "locator": "row=0",
  "bytes": 46300921856,
  "mtime_ns": 1775542943356880348
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.pixels

![实际媒体](../assets/3d1ac4f36790ba83cf94741820c5ce50e9ede36391ed4be1951eabba5b344cb5.png)

## 原生 Schema

```text
{
  "action": {
    "shape": [
      2336736,
      2
    ],
    "dtype": "float32"
  },
  "ep_len": {
    "shape": [
      18685
    ],
    "dtype": "int32"
  },
  "ep_offset": {
    "shape": [
      18685
    ],
    "dtype": "int64"
  },
  "episode_idx": {
    "shape": [
      2336736
    ],
    "dtype": "int64"
  },
  "pixels": {
    "shape": [
      2336736,
      224,
      224,
      3
    ],
    "dtype": "uint8"
  },
  "proprio": {
    "shape": [
      2336736,
      4
    ],
    "dtype": "float32"
  },
  "state": {
    "shape": [
      2336736,
      7
    ],
    "dtype": "float32"
  },
  "step_idx": {
    "shape": [
      2336736
    ],
    "dtype": "int64"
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
    "dtype": "float32",
    "values": [
      0.14000000059604645,
      -0.25
    ]
  },
  "ep_len": 109,
  "ep_offset": 0,
  "episode_idx": 0,
  "pixels": {
    "asset_ref": "assets/3d1ac4f36790ba83cf94741820c5ce50e9ede36391ed4be1951eabba5b344cb5.png",
    "sha256": "3d1ac4f36790ba83cf94741820c5ce50e9ede36391ed4be1951eabba5b344cb5",
    "size_wh": [
      224,
      224
    ],
    "label": "row.pixels"
  },
  "proprio": {
    "shape": [
      4
    ],
    "dtype": "float32",
    "values": [
      423.0,
      182.0,
      0.0,
      0.0
    ]
  },
  "state": {
    "shape": [
      7
    ],
    "dtype": "float32",
    "values": [
      423.0,
      182.0,
      192.6706085205078,
      335.1567687988281,
      2.947699785232544,
      0.0,
      0.0
    ]
  },
  "step_idx": 0
}
```

[本条结构化检查记录](../records/hdf5_pusht.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
