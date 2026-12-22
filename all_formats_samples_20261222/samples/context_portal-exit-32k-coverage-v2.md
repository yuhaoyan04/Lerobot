# world_model/ContextWorld-portal-exit-32k-coverage-v2

[返回全部来源和格式目录](../README.md)

格式：`ContextWorld manifest → Lance · 隐变量/动作块/配对证据`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/ContextWorld-portal-exit-32k-coverage-v2/components/tworoom-portal-exit/v1/training/data.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.data_row.pixels

![实际媒体](../assets/930b8329f5b6c3b090b9ea5dd6dbdf4509b34e8d72293efb075ea5d389b6eea3.jpg)

## 原生 Schema

```text
episode_idx: int32
step_idx: int32
pixels: binary
action: fixed_size_list<item: float>[2]
  child 0, item: float
proprio: fixed_size_list<item: float>[2]
  child 0, item: float
state: fixed_size_list<item: float>[10]
  child 0, item: float
goal_state: fixed_size_list<item: float>[2]
  child 0, item: float
hidden_portal_exit: fixed_size_list<item: float>[1]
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
    "bytes": 99104566,
    "component": "portal_exit",
    "path": "components/tworoom-portal-exit/v1/training/data.lance/data/1111110101011100111111015262624086a7997b24f85962fd.lance",
    "role": "dataset_payload",
    "sha256": "7057ec05a98882069d137b45d46a0c0a3adbd79f5b07851560acb3b021df6bf2",
    "source_logical_path": "portal_exit_training_expansion_v1/train.lance/data/1111110101011100111111015262624086a7997b24f85962fd.lance",
    "split": "training"
  },
  "data_row": {
    "episode_idx": 0,
    "step_idx": 0,
    "pixels": {
      "asset_ref": "assets/930b8329f5b6c3b090b9ea5dd6dbdf4509b34e8d72293efb075ea5d389b6eea3.jpg",
      "sha256": "930b8329f5b6c3b090b9ea5dd6dbdf4509b34e8d72293efb075ea5d389b6eea3",
      "size_wh": [
        224,
        224
      ],
      "label": "row.data_row.pixels"
    },
    "action": [
      1.0,
      0.0
    ],
    "proprio": [
      95.0,
      21.0
    ],
    "state": [
      95.0,
      21.0,
      190.0,
      112.0,
      112.0,
      26.0,
      0.0,
      0.0,
      0.0,
      0.0
    ],
    "goal_state": [
      190.0,
      112.0
    ],
    "hidden_portal_exit": [
      0.0
    ],
    "pair_id": "portal-train-00000",
    "hidden_mode": "near_border",
    "split": "train",
    "catalog_index": [
      0.0
    ]
  }
}
```

[本条结构化检查记录](../records/context_portal-exit-32k-coverage-v2.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
