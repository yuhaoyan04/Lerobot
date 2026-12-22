# world_model/lance-format/LeWorldModel/lewm_cube

[返回全部来源和格式目录](../README.md)

格式：`Lance · 单帧 pixels/action/observation`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/lance-format/LeWorldModel/data/lewm_cube.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.pixels

![实际媒体](../assets/f3f98de711a8250622f8057a9e1276d67e125f7d7a379f9c45251026a1911980.jpg)

## 原生 Schema

```text
episode_idx: int32
step_idx: int32
pixels: binary
pixels_h: int16
pixels_w: int16
action: fixed_size_list<item: float>[5]
  child 0, item: float
observation: fixed_size_list<item: float>[28]
  child 0, item: float
```

## 实际字段与值

```json
{
  "episode_idx": 0,
  "step_idx": 0,
  "pixels": {
    "asset_ref": "assets/f3f98de711a8250622f8057a9e1276d67e125f7d7a379f9c45251026a1911980.jpg",
    "sha256": "f3f98de711a8250622f8057a9e1276d67e125f7d7a379f9c45251026a1911980",
    "size_wh": [
      224,
      224
    ],
    "label": "row.pixels"
  },
  "pixels_h": 224,
  "pixels_w": 224,
  "action": [
    0.05934808403253555,
    -0.061226896941661835,
    -0.14093516767024994,
    -0.07329747825860977,
    -0.01652567647397518
  ],
  "observation": {
    "source_count": 28,
    "preview": [
      -1.8915936946868896,
      -1.7737725973129272,
      1.897772192955017,
      -1.6947959661483765,
      -1.5707963705062866,
      2.3002054691314697,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      -5.730307020712644e-05,
      -0.00011212011304451153,
      2.749917507171631,
      -0.8675259351730347
    ],
    "truncated": true
  }
}
```

[本条结构化检查记录](../records/lewm_lance_cube.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
