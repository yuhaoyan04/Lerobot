# world_model/ContextWorld-action-strength-32k-v1

[返回全部来源和格式目录](../README.md)

格式：`ContextWorld manifest → Lance · 隐变量/动作块/配对证据`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/ContextWorld-action-strength-32k-v1/components/pusht-action-strength/v1/training/data.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.data_row.pixels

![实际媒体](../assets/623f409eaef1feac5ca1c7c8e88c3b923193f8c14d6998fd9a5c7997c54ca829.jpg)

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
hidden_action_scale: fixed_size_list<item: float>[1]
  child 0, item: float
pair_id: string
hidden_mode: string
source_row_index: fixed_size_list<item: float>[1]
  child 0, item: float
source_episode_index: fixed_size_list<item: float>[1]
  child 0, item: float
source_step_index: fixed_size_list<item: float>[1]
  child 0, item: float
split: string
synthesis_version: string
```

## 实际字段与值

```json
{
  "manifest_payload": {
    "bytes": 15920633,
    "component": "action_strength",
    "path": "components/pusht-action-strength/v1/training/data.lance/data/111111110101000111001011c8dc10473eb7fbb5bfd06712ec.lance",
    "role": "dataset_payload",
    "sha256": "c38c444f218a4e7696ab2e1b8c31f7b086a917bedd58a34003087c882789c59c",
    "source_logical_path": "action_strength_training_expansion_v1/train.lance/data/111111110101000111001011c8dc10473eb7fbb5bfd06712ec.lance",
    "split": "training"
  },
  "data_row": {
    "episode_idx": 0,
    "step_idx": 0,
    "pixels": {
      "asset_ref": "assets/623f409eaef1feac5ca1c7c8e88c3b923193f8c14d6998fd9a5c7997c54ca829.jpg",
      "sha256": "623f409eaef1feac5ca1c7c8e88c3b923193f8c14d6998fd9a5c7997c54ca829",
      "size_wh": [
        224,
        224
      ],
      "label": "row.data_row.pixels"
    },
    "action": [
      0.04042522609233856,
      -0.04700159281492233
    ],
    "proprio": [
      435.9000244140625,
      404.0139465332031,
      0.0,
      0.0
    ],
    "state": [
      435.9000244140625,
      404.0139465332031,
      300.0052185058594,
      414.580078125,
      4.699499130249023,
      0.0,
      0.0
    ],
    "goal_state": [
      202.1175994873047,
      262.01654052734375,
      233.72178649902344,
      198.155029296875,
      0.02693948522210121,
      0.0,
      0.0
    ],
    "physics_state": [
      435.9000244140625,
      404.0139465332031,
      0.0,
      0.0,
      0.0,
      0.0,
      300.0052185058594,
      414.580078125,
      0.0,
      0.0,
      4.699499130249023,
      0.0
    ],
    "n_contacts": [
      0.0
    ],
    "hidden_action_scale": [
      60.0
    ],
    "pair_id": "phrm-train-00000",
    "hidden_mode": "low_gain",
    "source_row_index": [
      911258.0
    ],
    "source_episode_index": [
      7354.0
    ],
    "source_step_index": [
      38.0
    ],
    "split": "train",
    "synthesis_version": "replay_matched_strict_v3"
  }
}
```

[本条结构化检查记录](../records/context_action-strength-32k-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
