# world_model/quentinll/tworoom

[返回全部来源和格式目录](../README.md)

格式：`HDF5 · 连续轨迹数组 + episode offsets + RGB`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/quentinll/tworoom.h5",
  "locator": "row=0",
  "bytes": 12775849984,
  "mtime_ns": 1769980773000000000
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.pixels

![实际媒体](../assets/16e553fbf6b4d6c5f036f3d5f3b0aed0af61215d34f8045b6b154c5748f00e6b.png)

## 原生 Schema

```text
{
  "action": {
    "shape": [
      920809,
      2
    ],
    "dtype": "float32"
  },
  "distance_to_target": {
    "shape": [
      920809
    ],
    "dtype": "float64"
  },
  "ep_idx": {
    "shape": [
      920809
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
      920809
    ],
    "dtype": "int64"
  },
  "observation": {
    "shape": [
      920809,
      10
    ],
    "dtype": "float64"
  },
  "pixels": {
    "shape": [
      920809,
      224,
      224,
      3
    ],
    "dtype": "uint8"
  },
  "pos_agent": {
    "shape": [
      920809,
      2
    ],
    "dtype": "float32"
  },
  "pos_target": {
    "shape": [
      920809,
      2
    ],
    "dtype": "float32"
  },
  "proprio": {
    "shape": [
      920809,
      2
    ],
    "dtype": "float32"
  },
  "render_time": {
    "shape": [
      920809
    ],
    "dtype": "float64"
  },
  "reward": {
    "shape": [
      920809
    ],
    "dtype": "float64"
  },
  "step_idx": {
    "shape": [
      920809
    ],
    "dtype": "int64"
  },
  "terminated": {
    "shape": [
      920809
    ],
    "dtype": "bool"
  },
  "truncated": {
    "shape": [
      920809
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
    "dtype": "float32",
    "values": [
      -0.4363047480583191,
      -1.0
    ]
  },
  "distance_to_target": 95.11149597167969,
  "ep_idx": 0,
  "ep_len": 61,
  "ep_offset": 0,
  "id": 7768157852004237900,
  "observation": {
    "shape": [
      10
    ],
    "dtype": "float64",
    "values": [
      169.432373046875,
      65.93359375,
      96.44229125976562,
      126.91429138183594,
      112.0,
      49.0,
      0.0,
      0.0,
      0.0,
      0.0
    ]
  },
  "pixels": {
    "asset_ref": "assets/16e553fbf6b4d6c5f036f3d5f3b0aed0af61215d34f8045b6b154c5748f00e6b.png",
    "sha256": "16e553fbf6b4d6c5f036f3d5f3b0aed0af61215d34f8045b6b154c5748f00e6b",
    "size_wh": [
      224,
      224
    ],
    "label": "row.pixels"
  },
  "pos_agent": {
    "shape": [
      2
    ],
    "dtype": "float32",
    "values": [
      169.432373046875,
      65.93359375
    ]
  },
  "pos_target": {
    "shape": [
      2
    ],
    "dtype": "float32",
    "values": [
      96.44229125976562,
      126.91429138183594
    ]
  },
  "proprio": {
    "shape": [
      2
    ],
    "dtype": "float32",
    "values": [
      169.432373046875,
      65.93359375
    ]
  },
  "render_time": 0.0013234615325927734,
  "reward": {
    "nonfinite_source_value": "nan"
  },
  "step_idx": 0,
  "terminated": false,
  "truncated": false
}
```

[本条结构化检查记录](../records/hdf5_tworoom.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
