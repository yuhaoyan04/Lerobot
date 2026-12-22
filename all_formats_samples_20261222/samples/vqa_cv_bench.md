# vqa_benchmarks/cv_bench

[返回全部来源和格式目录](../README.md)

格式：`Parquet · 视觉选择题 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "vqa_benchmarks/cv_bench/test-00000-of-00002.parquet",
  "locator": "row=0",
  "bytes": 184906137,
  "mtime_ns": 1796894405683302929
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.image.bytes

![实际媒体](../assets/416ad33e74cb200a0f5084ae864fe007056b627faae63b4510f4394805b5a922.jpg)

## 原生 Schema

```text
idx: int32
type: string
task: string
image: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
question: string
choices: list<element: string>
  child 0, element: string
answer: string
prompt: string
filename: string
source: string
source_dataset: string
source_filename: string
target_class: string
target_size: int32
bbox: list<element: list<element: float>>
  child 0, element: list<element: float>
      child 0, element: float
-- schema metadata --
huggingface: '{"info": {"features": {"idx": {"dtype": "int32", "_type": "' + 805
```

## 实际字段与值

```json
{
  "idx": 0,
  "type": "2D",
  "task": "Count",
  "image": {
    "bytes": {
      "asset_ref": "assets/416ad33e74cb200a0f5084ae864fe007056b627faae63b4510f4394805b5a922.jpg",
      "sha256": "416ad33e74cb200a0f5084ae864fe007056b627faae63b4510f4394805b5a922",
      "size_wh": [
        256,
        256
      ],
      "label": "row.image.bytes"
    },
    "path": null
  },
  "question": "How many organs are in the image?",
  "choices": [
    "3",
    "2",
    "1",
    "0"
  ],
  "answer": "(C)",
  "prompt": "How many organs are in the image? Select from the following choices.\n(A) 3\n(B) 2\n(C) 1\n(D) 0",
  "filename": "img/2D/count/ade20k_10.png",
  "source": "ADE20K",
  "source_dataset": "ADE20K Validation Set",
  "source_filename": "ADE_val_00000248.jpg",
  "target_class": null,
  "target_size": null,
  "bbox": null
}
```

[本条结构化检查记录](../records/vqa_cv_bench.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
