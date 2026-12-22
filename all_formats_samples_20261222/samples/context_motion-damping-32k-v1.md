# world_model/ContextWorld-motion-damping-32k-v1

[返回全部来源和格式目录](../README.md)

格式：`ContextWorld manifest → Lance · 隐变量/动作块/配对证据`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/ContextWorld-motion-damping-32k-v1/components/pusht-motion-damping/v1/training/data.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.data_row.pixels

![实际媒体](../assets/ae0bbcdfaec75402cb6fbc24abdad8e6fadc9ee9daee7a8349997596a6a1db81.jpg)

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
hidden_motion_damping: fixed_size_list<item: float>[1]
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
    "bytes": 25831085,
    "component": "motion_damping",
    "path": "components/pusht-motion-damping/v1/training/data.lance/data/1111110011010000010011017b3b2645b2b29acc293e5e15d0.lance",
    "role": "dataset_payload",
    "sha256": "03ee574f8ea8379873878c1421b09423fcb146b8ef2b0f6c54c007290c014a4a",
    "source_logical_path": "motion_damping_training_expansion_v1/train.lance/data/1111110011010000010011017b3b2645b2b29acc293e5e15d0.lance",
    "split": "training"
  },
  "data_row": {
    "episode_idx": 0,
    "step_idx": 0,
    "pixels": {
      "asset_ref": "assets/ae0bbcdfaec75402cb6fbc24abdad8e6fadc9ee9daee7a8349997596a6a1db81.jpg",
      "sha256": "ae0bbcdfaec75402cb6fbc24abdad8e6fadc9ee9daee7a8349997596a6a1db81",
      "size_wh": [
        224,
        224
      ],
      "label": "row.data_row.pixels"
    },
    "action": [
      0.0,
      0.0
    ],
    "proprio": [
      248.2229461669922,
      73.8615493774414,
      0.0,
      0.0
    ],
    "state": [
      248.2229461669922,
      73.8615493774414,
      278.8236999511719,
      164.82958984375,
      6.066092491149902,
      0.0,
      0.0
    ],
    "goal_state": [
      248.2229461669922,
      73.8615493774414,
      374.75201416015625,
      335.5789489746094,
      0.27694058418273926,
      0.0,
      0.0
    ],
    "physics_state": [
      248.2229461669922,
      73.8615493774414,
      0.0,
      0.0,
      0.0,
      0.0,
      278.8236999511719,
      164.82958984375,
      -89.24588775634766,
      16.39588737487793,
      6.066092491149902,
      0.0
    ],
    "n_contacts": [
      0.0
    ],
    "hidden_motion_damping": [
      0.20000000298023224
    ],
    "pair_id": "pmd-train-000000-forward",
    "hidden_mode": "faster_decay",
    "split": "train",
    "synthesis_version": "motion_damping_h3_strict_causal_v3",
    "catalog_index": [
      0.0
    ]
  }
}
```

[本条结构化检查记录](../records/context_motion-damping-32k-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
