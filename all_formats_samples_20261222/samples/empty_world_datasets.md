# world_model/datasets

[返回全部来源和格式目录](../README.md)

格式：`空数据目录/占位目录`；读取状态：`empty_directory`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/datasets",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "directory": "world_model/datasets",
  "children": [
    "quentinll--ogbench--cube_single_expert.h5",
    "quentinll--pusht_expert_train.h5",
    "quentinll--tworoom.h5",
    "quentinll--reacher.h5"
  ],
  "status": "no_payload_found"
}
```

[本条结构化检查记录](../records/empty_world_datasets.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
