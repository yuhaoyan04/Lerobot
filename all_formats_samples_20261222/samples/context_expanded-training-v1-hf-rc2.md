# world_model/ContextWorld-expanded-training-v1-hf-rc2

[返回全部来源和格式目录](../README.md)

格式：`ContextWorld manifest → Lance · 隐变量/动作块/配对证据`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/ContextWorld-expanded-training-v1-hf-rc2/components/cube-gripper-carry/v1/training/data.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.data_row.pixels

![实际媒体](../assets/0f61728ce4f5a20b8cdbf338d71da33069c1ef11cf4a3032c121709752d5b2d6.jpg)

## 原生 Schema

```text
episode_idx: int32
model_step_idx: int32
pixels: binary
action_block: fixed_size_list<item: float>[25]
  child 0, item: float
physical_state: fixed_size_list<item: float>[7]
  child 0, item: float
hidden_grasp_enabled: fixed_size_list<item: float>[1]
  child 0, item: float
pair_id: string
hidden_mode: string
split: string
catalog_index: int32
source_row: int64
source_episode: int32
source_step: int32
action_anchor_id: string
action_profile_id: string
scene_template_content_hash: string
pair_content_hash: string
```

## 实际字段与值

```json
{
  "manifest_payload": {
    "bytes": 20240260,
    "component": "cube_gripper_carry",
    "path": "components/cube-gripper-carry/v1/training/data.lance/data/111111111000100110100100ed27554be6806a9e164faab796.lance",
    "role": "dataset_payload",
    "sha256": "6fa97b0b27b7360d7c8766395a2cfc0c34fe719f380b87aee7209293b10ed481",
    "source_bundle": "ContextWorld-cube-gripper-carry-10k-independent-v2",
    "source_path": "components/cube-gripper-carry/v1/training/data.lance/data/111111111000100110100100ed27554be6806a9e164faab796.lance",
    "source_sha256": "6fa97b0b27b7360d7c8766395a2cfc0c34fe719f380b87aee7209293b10ed481",
    "split": "training"
  },
  "data_row": {
    "episode_idx": 0,
    "model_step_idx": 0,
    "pixels": {
      "asset_ref": "assets/0f61728ce4f5a20b8cdbf338d71da33069c1ef11cf4a3032c121709752d5b2d6.jpg",
      "sha256": "0f61728ce4f5a20b8cdbf338d71da33069c1ef11cf4a3032c121709752d5b2d6",
      "size_wh": [
        224,
        224
      ],
      "label": "row.data_row.pixels"
    },
    "action_block": {
      "source_count": 25,
      "preview": [
        0.0,
        0.0,
        0.3367786407470703,
        0.0,
        0.4000000059604645,
        0.0,
        0.0,
        0.0061740875244140625,
        0.0,
        0.4000000059604645,
        0.0,
        0.0
      ],
      "truncated": true
    },
    "physical_state": [
      0.41849079728126526,
      0.12224581837654114,
      0.4187396764755249,
      0.12403400987386703,
      0.019949542358517647,
      0.5608174800872803,
      0.01963026262819767
    ],
    "hidden_grasp_enabled": [
      0.0
    ],
    "pair_id": "cube-carry-v4r1-train-000000",
    "hidden_mode": "cannot_hold",
    "split": "train",
    "catalog_index": 2000000,
    "source_row": 1338889,
    "source_episode": 6661,
    "source_step": 28,
    "action_anchor_id": "endpoint4",
    "action_profile_id": "2dfade59b7b5fecf17ac693d12dd69f106b1fc1b182d0e8c5d34d1d9719381f9",
    "scene_template_content_hash": "e369530b9f94e7778c4cd6018e125ea91fe2f21450e764e02f0ca8e896519e91",
    "pair_content_hash": "88f66d13eb3de694b8980dd333925cc6b401c69aca54e4e0622a6ac1b99dd8a9"
  }
}
```

[本条结构化检查记录](../records/context_expanded-training-v1-hf-rc2.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
