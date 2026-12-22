# vqa_benchmarks/erqa

[返回全部来源和格式目录](../README.md)

格式：`Parquet · 视觉选择题 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "vqa_benchmarks/erqa/test.parquet",
  "locator": "row=0",
  "bytes": 77790243,
  "mtime_ns": 1796894380039998652
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/12a971e9ea7745f953bac54e7ac0f84e08b59c69f23e28d44b378f2a376767f5.jpg)

## 原生 Schema

```text
question_id: string
question: string
question_type: string
answer: string
visual_indices: list<element: int32>
  child 0, element: int32
images: list<element: struct<bytes: binary, path: string>>
  child 0, element: struct<bytes: binary, path: string>
      child 0, bytes: binary
      child 1, path: string
-- schema metadata --
huggingface: '{"info": {"features": {"question_id": {"dtype": "string", "' + 329
```

## 实际字段与值

```json
{
  "question_id": "ERQA_1",
  "question": "If the yellow robot gripper follows the yellow trajectory, what will happen? Choices: A. Robot puts the soda on the wooden steps. B. Robot moves the soda in front of the wooden steps. C. Robot moves the soda to the very top of the wooden steps. D. Robot picks up the soda can and moves it up. Please answer directly with only the letter of the correct option and nothing else.",
  "question_type": "Trajectory Reasoning",
  "answer": "A",
  "visual_indices": [
    0
  ],
  "images": [
    {
      "bytes": {
        "asset_ref": "assets/12a971e9ea7745f953bac54e7ac0f84e08b59c69f23e28d44b378f2a376767f5.jpg",
        "sha256": "12a971e9ea7745f953bac54e7ac0f84e08b59c69f23e28d44b378f2a376767f5",
        "size_wh": [
          320,
          256
        ],
        "label": "row.images[0].bytes"
      },
      "path": null
    }
  ]
}
```

[本条结构化检查记录](../records/vqa_erqa.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
