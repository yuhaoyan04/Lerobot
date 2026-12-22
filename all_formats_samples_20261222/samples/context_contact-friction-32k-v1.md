# world_model/ContextWorld-contact-friction-32k-v1

[返回全部来源和格式目录](../README.md)

格式：`ContextWorld manifest → Lance · 隐变量/动作块/配对证据`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/ContextWorld-contact-friction-32k-v1/components/pusht-contact-friction/v1/training/data.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.data_row.pixels

![实际媒体](../assets/3614593383cb90753e278d10020dfdb850590312ca3410cb346bc2ea0d8bf9b6.jpg)

## 原生 Schema

```text
episode_idx: int32
step_idx: int32
pixels: binary
action: fixed_size_list<item: float>[2]
  child 0, item: float
proprio: fixed_size_list<item: float>[4]
  child 0, item: float
state: fixed_size_list<item: float>[7]
  child 0, item: float
goal_state: fixed_size_list<item: float>[7]
  child 0, item: float
physics_state: fixed_size_list<item: float>[12]
  child 0, item: float
n_contacts: fixed_size_list<item: float>[1]
  child 0, item: float
hidden_contact_friction: fixed_size_list<item: float>[1]
  child 0, item: float
pair_id: string
hidden_mode: string
split: string
synthesis_version: string
catalog_index: fixed_size_list<item: float>[1]
  child 0, item: float
```

## 实际字段与值

```json
{
  "manifest_payload": {
    "bytes": 56405937,
    "component": "contact_friction",
    "path": "components/pusht-contact-friction/v1/training/data.lance/data/111111010110100100000101316b6a4369908ebcc7a8149dba.lance",
    "role": "dataset_payload",
    "sha256": "b76c264cb5807d65f1d1fd183af80127640bad6625d765d3094cd4e7dd4a9178",
    "source_logical_path": "contact_friction_training_expansion_v1/train.lance/data/111111010110100100000101316b6a4369908ebcc7a8149dba.lance",
    "split": "training"
  },
  "data_row": {
    "episode_idx": 0,
    "step_idx": 0,
    "pixels": {
      "asset_ref": "assets/3614593383cb90753e278d10020dfdb850590312ca3410cb346bc2ea0d8bf9b6.jpg",
      "sha256": "3614593383cb90753e278d10020dfdb850590312ca3410cb346bc2ea0d8bf9b6",
      "size_wh": [
        224,
        224
      ],
      "label": "row.data_row.pixels"
    },
    "action": [
      -0.543927788734436,
      -0.3468477427959442
    ],
    "proprio": [
      313.6081848144531,
      207.91690063476562,
      0.0,
      0.0
    ],
    "state": [
      313.6081848144531,
      207.91690063476562,
      282.4453430175781,
      265.2668762207031,
      2.3634982109069824,
      0.0,
      0.0
    ],
    "goal_state": [
      313.6081848144531,
      207.91690063476562,
      266.9981384277344,
      183.33645629882812,
      0.29435640573501587,
      0.0,
      0.0
    ],
    "physics_state": [
      313.6081848144531,
      207.91690063476562,
      0.0,
      0.0,
      0.0,
      0.0,
      282.4453430175781,
      265.2668762207031,
      0.0,
      0.0,
      2.3634982109069824,
      0.0
    ],
    "n_contacts": [
      10.0
    ],
    "hidden_contact_friction": [
      0.05000000074505806
    ],
    "pair_id": "pcf-train-strat-p000000-a03",
    "hidden_mode": "low_friction",
    "split": "train",
    "synthesis_version": "contact_friction_h3_strict_continuous_v2",
    "catalog_index": [
      3.0
    ]
  }
}
```

[本条结构化检查记录](../records/context_contact-friction-32k-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
