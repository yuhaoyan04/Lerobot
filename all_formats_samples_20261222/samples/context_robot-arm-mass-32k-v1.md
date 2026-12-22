# world_model/ContextWorld-robot-arm-mass-32k-v1

[返回全部来源和格式目录](../README.md)

格式：`ContextWorld manifest → Lance · 隐变量/动作块/配对证据`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/ContextWorld-robot-arm-mass-32k-v1/components/reacher-arm-mass/v1/training/data.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.data_row.pixels

![实际媒体](../assets/75c6967b961382b05288bdfc9d6c227abaecfc9262d7693cf15f5497f68b4b40.jpg)

## 原生 Schema

```text
episode_idx: int32
step_idx: int32
pixels: binary
action: fixed_size_list<item: float>[2]
  child 0, item: float
proprio: fixed_size_list<item: float>[4]
  child 0, item: float
observation: fixed_size_list<item: float>[6]
  child 0, item: float
finger_pos: fixed_size_list<item: float>[2]
  child 0, item: float
hidden_arm_density: fixed_size_list<item: float>[1]
  child 0, item: float
pair_id: string
hidden_mode: string
split: string
catalog_index: fixed_size_list<item: float>[1]
  child 0, item: float
```

## 实际字段与值

```json
{
  "manifest_payload": {
    "bytes": 182621125,
    "component": "robot_arm_mass",
    "path": "components/reacher-arm-mass/v1/training/data.lance/data/1111111101011000101000101e1acd4f44acdecfd8da4b03fe.lance",
    "role": "dataset_payload",
    "sha256": "17fd5fb0342bcb0cf553b3cb2c68b66e580d09c31afae7a5cf6ae98bcf97b46f",
    "source_logical_path": "robot_arm_mass_training_expansion_v1/train.lance/data/1111111101011000101000101e1acd4f44acdecfd8da4b03fe.lance",
    "split": "training"
  },
  "data_row": {
    "episode_idx": 0,
    "step_idx": 0,
    "pixels": {
      "asset_ref": "assets/75c6967b961382b05288bdfc9d6c227abaecfc9262d7693cf15f5497f68b4b40.jpg",
      "sha256": "75c6967b961382b05288bdfc9d6c227abaecfc9262d7693cf15f5497f68b4b40",
      "size_wh": [
        224,
        224
      ],
      "label": "row.data_row.pixels"
    },
    "action": [
      0.026584990322589874,
      -0.6212825775146484
    ],
    "proprio": [
      -1.4007413387298584,
      -1.5081195831298828,
      0.0,
      0.0
    ],
    "observation": [
      -1.4007413387298584,
      -1.5081195831298828,
      0.16055315732955933,
      0.10416216403245926,
      0.0,
      0.0
    ],
    "finger_pos": [
      -0.09645640850067139,
      -0.14594542980194092
    ],
    "hidden_arm_density": [
      500.0
    ],
    "pair_id": "reacher-arm-mass-train-000000",
    "hidden_mode": "lighter",
    "split": "train",
    "catalog_index": [
      0.0
    ]
  }
}
```

[本条结构化检查记录](../records/context_robot-arm-mass-32k-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
