# HoneyDataV2

[返回全部来源和格式目录](../README.md)

格式：`Parquet · 分组 VQA/多份推理 + 内嵌 WebP`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "HoneyDataV2/Honey-Data-V2/Caption/ST-VQA/train-00000-of-00011.parquet",
  "locator": "row=0",
  "bytes": 271984494,
  "mtime_ns": 1796117199455790721
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/ec4922d50b53165b59593dd1131fc9193e172443be3805405e712ffb0c7d19e9.webp)

## 原生 Schema

```text
id: string
images: list<element: struct<bytes: binary, path: string>>
  child 0, element: struct<bytes: binary, path: string>
      child 0, bytes: binary
      child 1, path: string
n_images: int32
image_sizes: list<element: list<element: int64>>
  child 0, element: list<element: int64>
      child 0, element: int64
image_phashes: list<element: string>
  child 0, element: string
category: string
source_subset: string
categories: list<element: string>
  child 0, element: string
sources: list<element: string>
  child 0, element: string
source_subsets: list<element: string>
  child 0, element: string
data: list<element: struct<id: string, ori_id: string, subset: string, messages: list<element: struct<from (... 287 chars omitted)
  child 0, element: struct<id: string, ori_id: string, subset: string, messages: list<element: struct<from: string, valu (... 272 chars omitted)
      child 0, id: string
      child 1, ori_id: string
      child 2, subset: string
      child 3, messages: list<element: struct<from: string, value: string>>
          child 0, element: struct<from: string, value: string>
              child 0, from: string
              child 1, value: string
      child 4, n_turns: int32
      child 5, cot_level: string
      child 6, original_answers: list<element: string>
          child 0, element: string
      child 7, provenance: struct<question_image_consist: string, answer_rewrite: string, reasoning_rewrite: string, answer_con (... 13 chars omitted)
          child 0, question_image_consist: string
          child 1, answer_rewrite: string
          child 2, reasoning_rewrite: string
          child 3, answer_consist: string
      child 8, source: string
      child 9, source_subset: string
      child 10, category: string
-- schema metadata --
huggingface: '{"info": {"features": {"id": {"dtype": "string", "_type": "' + 1599
```

## 实际字段与值

```json
{
  "id": "156cca4435e4c1150a29d4013f61ef09",
  "images": [
    {
      "bytes": {
        "asset_ref": "assets/ec4922d50b53165b59593dd1131fc9193e172443be3805405e712ffb0c7d19e9.webp",
        "sha256": "ec4922d50b53165b59593dd1131fc9193e172443be3805405e712ffb0c7d19e9",
        "size_wh": [
          968,
          1296
        ],
        "label": "row.images[0].bytes"
      },
      "path": null
    }
  ],
  "n_images": 1,
  "image_sizes": [
    [
      968,
      1296
    ]
  ],
  "image_phashes": [
    "c3d13c66e2338dcc"
  ],
  "category": "Caption",
  "source_subset": "ST-VQA",
  "categories": [
    "Caption"
  ],
  "sources": [
    "Honey-Data-15M-Rollout1",
    "Honey-Data-15M-Rollout2",
    "Honey-Data-15M-Rollout3"
  ],
  "source_subsets": [
    "ST-VQA",
    "st_vqa_cauldron_llava_format"
  ],
  "data": [
    {
      "id": "f9a7a0deac3a87f397ef5728a44b621a",
      "ori_id": "cauldron/st_vqa/images/st_vqa_00004876.png",
      "subset": "ST-VQA",
      "messages": [
        {
          "from": "human",
          "value": "<image>\nWhat brand is the crock pot?"
        },
        {
          "from": "gpt",
          "value": "<think>\n\n</think>\n\nBased on the text clearly visible in the image, the brand of the crock pot is **Rival**.\n\nThe image shows the words \"RIVAL\" printed at the top, followed by \"CROCK-POT®\" in large, bold letters, and then \"SLOW COOKER\" underneath.\n\nWhile \"Crock-Pot\" is the well-known product name and is often used generically for slow cookers, the actual manufacturer/brand name shown on this specific appliance is **Rival**.\n\nThe Rival Company acquired the Crock-Pot brand in the 1970s and produced these slow cookers for many years. So, this is a **Rival Crock-Pot slow cooker**."
        }
      ],
      "n_turns": 1,
      "cot_level": "short",
      "original_answers": [
        "Rival."
      ],
      "provenance": {
        "question_image_consist": null,
        "answer_rewrite": "Qwen3-VL-235B-A22B-Instruct",
        "reasoning_rewrite": null,
        "answer_consist": "Qwen3-235B-A22B-Instruct-2507-FP8"
      },
      "source": "Honey-Data-15M-Rollout1",
      "source_subset": "ST-VQA",
      "category": "Caption"
    },
    {
      "id": "90cdb06dc5b3dc214d6e1c533c79c64a",
      "ori_id": "cauldron/st_vqa/images/st_vqa_00004876.png",
      "subset": "st_vqa_cauldron_llava_format",
      "messages": [
        {
          "from": "human",
          "value": "<image>\nWhat brand is the crock pot?"
        },
        {
          "from": "gpt",
          "value": "<think>\n\n</think>\n\nBased on the text clearly visible on the appliance in the image:\n\nThe brand is **Rival**.\n\nThe appliance is specifically a **Rival Crock-Pot Slow Cooker**.\n\nIt's important to note that while \"Crock-Pot\" is a very well-known brand name for slow cookers, it is actually a trademarked brand name owned by the company **Rival** (and later by other companies like Jarden and Conair). In this case, the manufacturer listed on the unit itself is \"Rival\", with \"Crock-Pot\" being the product line name.\n\nSo, the brand of this specific crock pot is **Rival**."
        }
      ],
      "n_turns": 1,
      "cot_level": "short",
      "original_answers": [
        "Rival."
      ],
      "provenance": {
        "question_image_consist": null,
        "answer_rewrite": "Qwen3-VL-235B-A22B-Instruct-FP8",
        "reasoning_rewrite": null,
        "answer_consist": "Qwen3-235B-A22B-Instruct-2507-FP8"
      },
      "source": "Honey-Data-15M-Rollout2",
      "source_subset": "st_vqa_cauldron_llava_format",
      "category": "Caption"
    },
    {
      "id": "2776d29a1baa7f8fbaab82fa7d8e6c01",
      "ori_id": "cauldron/st_vqa/images/st_vqa_00004876.png",
      "subset": "st_vqa_cauldron_llava_format",
      "messages": [
        {
          "from": "human",
          "value": "<image>\nWhat brand is the crock pot?"
        },
        {
          "from": "gpt",
          "value": "<think>\n\n</think>\n\nThe brand of the crock pot is **Rival**. This is visible at the top of the appliance, printed above the \"CROCK-POT\" logo."
        }
      ],
      "n_turns": 1,
      "cot_level": "short",
      "original_answers": [
        "Rival."
      ],
      "provenance": {
        "question_image_consist": null,
        "answer_rewrite": "Kimi-K2.5",
        "reasoning_rewrite": null,
        "answer_consist": null
      },
      "source": "Honey-Data-15M-Rollout3",
      "source_subset": "st_vqa_cauldron_llava_format",
      "category": "Caption"
    }
  ]
}
```

[本条结构化检查记录](../records/honey.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
