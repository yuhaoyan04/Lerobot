# world_model/lance-format/LeWorldModel/lewm_tworoom

[返回全部来源和格式目录](../README.md)

格式：`Lance · 单帧 pixels/action/observation`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/lance-format/LeWorldModel/data/lewm_tworoom.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.pixels

![实际媒体](../assets/36a2f5c55add5aad2c1887b495e25ec9224669d4619d070888a75bfa83e23dd6.jpg)

## 原生 Schema

```text
episode_idx: int32
step_idx: int32
pixels: binary
pixels_h: int16
pixels_w: int16
action: fixed_size_list<item: float>[2]
  child 0, item: float
proprio: fixed_size_list<item: float>[2]
  child 0, item: float
```

## 实际字段与值

```json
{
  "episode_idx": 0,
  "step_idx": 0,
  "pixels": {
    "asset_ref": "assets/36a2f5c55add5aad2c1887b495e25ec9224669d4619d070888a75bfa83e23dd6.jpg",
    "sha256": "36a2f5c55add5aad2c1887b495e25ec9224669d4619d070888a75bfa83e23dd6",
    "size_wh": [
      224,
      224
    ],
    "label": "row.pixels"
  },
  "pixels_h": 224,
  "pixels_w": 224,
  "action": [
    -0.4363047480583191,
    -1.0
  ],
  "proprio": [
    169.432373046875,
    65.93359375
  ]
}
```

[本条结构化检查记录](../records/lewm_lance_tworoom.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
