# world_model/lance-format/LeWorldModel/lewm_pusht

[返回全部来源和格式目录](../README.md)

格式：`Lance · 单帧 pixels/action/observation`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/lance-format/LeWorldModel/data/lewm_pusht.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.pixels

![实际媒体](../assets/a0a94ee44532c32b34822ce85a915fbe25b560c02f7d42544e34de96f4233f5c.jpg)

## 原生 Schema

```text
episode_idx: int32
step_idx: int32
pixels: binary
pixels_h: int16
pixels_w: int16
action: fixed_size_list<item: float>[2]
  child 0, item: float
proprio: fixed_size_list<item: float>[4]
  child 0, item: float
state: fixed_size_list<item: float>[7]
  child 0, item: float
```

## 实际字段与值

```json
{
  "episode_idx": 0,
  "step_idx": 0,
  "pixels": {
    "asset_ref": "assets/a0a94ee44532c32b34822ce85a915fbe25b560c02f7d42544e34de96f4233f5c.jpg",
    "sha256": "a0a94ee44532c32b34822ce85a915fbe25b560c02f7d42544e34de96f4233f5c",
    "size_wh": [
      224,
      224
    ],
    "label": "row.pixels"
  },
  "pixels_h": 224,
  "pixels_w": 224,
  "action": [
    0.14000000059604645,
    -0.25
  ],
  "proprio": [
    423.0,
    182.0,
    0.0,
    0.0
  ],
  "state": [
    423.0,
    182.0,
    192.6706085205078,
    335.1567687988281,
    2.947699785232544,
    0.0,
    0.0
  ]
}
```

[本条结构化检查记录](../records/lewm_lance_pusht.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
