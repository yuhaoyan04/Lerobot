# vqa_benchmarks/mmmu

[返回全部来源和格式目录](../README.md)

格式：`Parquet · 视觉选择题 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "vqa_benchmarks/mmmu/validation.parquet",
  "locator": "row=0",
  "bytes": 340853195,
  "mtime_ns": 1796894426022478020
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.image_1.bytes

![实际媒体](../assets/ed5d4d1416700c55309d59fa3a0de04a858ebfd636a40f9d0e342acf034c574e.png)

## 原生 Schema

```text
id: string
question: string
options: string
explanation: string
image_1: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
image_2: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
image_3: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
image_4: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
image_5: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
image_6: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
image_7: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
img_type: string
answer: string
topic_difficulty: string
question_type: string
subfield: string
-- schema metadata --
huggingface: '{"info": {"features": {"id": {"dtype": "string", "_type": "' + 648
```

## 实际字段与值

```json
{
  "id": "validation_Accounting_1",
  "question": "<image 1> Baxter Company has a relevant range of production between 15,000 and 30,000 units. The following cost data represents average variable costs per unit for 25,000 units of production. If 30,000 units are produced, what are the per unit manufacturing overhead costs incurred?",
  "options": "['$6', '$7', '$8', '$9']",
  "explanation": "",
  "image_1": {
    "bytes": {
      "asset_ref": "assets/ed5d4d1416700c55309d59fa3a0de04a858ebfd636a40f9d0e342acf034c574e.png",
      "sha256": "ed5d4d1416700c55309d59fa3a0de04a858ebfd636a40f9d0e342acf034c574e",
      "size_wh": [
        733,
        237
      ],
      "label": "row.image_1.bytes"
    },
    "path": "validation_Accounting_1_1.png"
  },
  "image_2": null,
  "image_3": null,
  "image_4": null,
  "image_5": null,
  "image_6": null,
  "image_7": null,
  "img_type": "['Tables']",
  "answer": "B",
  "topic_difficulty": "Medium",
  "question_type": "multiple-choice",
  "subfield": "Managerial Accounting"
}
```

[本条结构化检查记录](../records/vqa_mmmu.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
