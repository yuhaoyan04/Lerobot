# CaPtain-SFT-Data/first_row_missing_media

[返回全部来源和格式目录](../README.md)

格式：`JSONL 视觉 QA · 原始失效图片引用示例`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "CaPtain-SFT-Data/data/sft.jsonl",
  "locator": "line=1",
  "bytes": 2334281837,
  "mtime_ns": 1797237909703522316
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 读取问题

```json
{
  "notes": [
    {
      "unresolved_source_image_refs": [
        "images/qa_sim/03/libero_spatial_5_seed-22__obs_001_head.png",
        "images/qa_sim/03/libero_90_56_seed-1__obs_001_head.png",
        "images/qa_sim/05/libero_spatial_0_seed-1__obs_001_head.png",
        "images/qa_sim/05/libero_spatial_2_seed-7.infra-092157__obs_001_head.png",
        "images/qa_sim/01/libero_10_9_seed-1031__obs_001_head.png",
        "images/qa_sim/04/libero_10_6_seed-1004__obs_001_head.png"
      ],
      "status": "media_missing_in_local_source"
    }
  ],
  "error": null
}
```

## 实际字段与值

```json
{
  "id": "qapack:auxqa:3309",
  "images": {
    "source_count": 40,
    "preview": [
      "images/qa_sim/03/libero_spatial_5_seed-22__obs_001_head.png",
      "images/qa_sim/03/libero_90_56_seed-1__obs_001_head.png",
      "images/qa_sim/05/libero_spatial_0_seed-1__obs_001_head.png",
      "images/qa_sim/05/libero_spatial_2_seed-7.infra-092157__obs_001_head.png",
      "images/qa_sim/01/libero_10_9_seed-1031__obs_001_head.png",
      "images/qa_sim/04/libero_10_6_seed-1004__obs_001_head.png",
      "images/qa_sim/04/libero_90_51_seed-1003__obs_001_head.png",
      "images/qa_sim/01/libero_90_64_seed-1__obs_016_wrist.png",
      "images/qa_sim/04/libero_spatial_3_seed-1001__obs_001_head.png",
      "images/qa_sim/02/libero_90_17_seed-1003__obs_001_head.png",
      "images/qa_sim/02/libero_90_60_seed-1001__obs_006_wrist.png",
      "images/qa_sim/03/libero_90_58_seed-7__obs_006_head.png",
      "images/qa_sim/04/libero_90_53_seed-1006__obs_001_head.png",
      "images/qa_sim/05/libero_10_1_seed-18__obs_001_head.png",
      "images/qa_sim/05/libero_object_9_seed-22__obs_005_wrist.png",
      "images/qa_sim/01/libero_90_62_seed-1__obs_001_head.png"
    ],
    "truncated": true
  },
  "messages": {
    "source_count": 80,
    "preview": [
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/03/libero_spatial_5_seed-22__obs_001_head.png"
          },
          {
            "type": "text",
            "text": "Is there a plate in this image? Answer yes or no."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "yes"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/03/libero_90_56_seed-1__obs_001_head.png"
          },
          {
            "type": "text",
            "text": "Does this scene contain a wooden tray? Answer yes or no."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "yes"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/05/libero_spatial_0_seed-1__obs_001_head.png"
          },
          {
            "type": "text",
            "text": "Mark the black bowl with a single point. Reply with [x, y] in normalized image coordinates (0-1)."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "[0.739, 0.597]"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/05/libero_spatial_2_seed-7.infra-092157__obs_001_head.png"
          },
          {
            "type": "text",
            "text": "In this image, is the black bowl to the left or to the right of the plate? Answer left or right."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "left"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/01/libero_10_9_seed-1031__obs_001_head.png"
          },
          {
            "type": "text",
            "text": "Does this scene contain a chocolate pudding box? Answer yes or no."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "no"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/04/libero_10_6_seed-1004__obs_001_head.png"
          },
          {
            "type": "text",
            "text": "Is the chocolate pudding box on the living room table right now? Answer yes or no."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "no"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/04/libero_90_51_seed-1003__obs_001_head.png"
          },
          {
            "type": "text",
            "text": "Locate the basket in the head camera image and answer with its normalized [x, y] position."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "[0.857, 0.457]"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "image",
            "image": "images/qa_sim/01/libero_90_64_seed-1__obs_016_wrist.png"
          },
          {
            "type": "text",
            "text": "Is the gripper holding the black bowl? Answer yes or no."
          }
        ]
      },
      {
        "role": "assistant",
        "content": "yes"
      }
    ],
    "truncated": true
  },
  "meta": {
    "episode": "qapack-3309",
    "source": "qapack",
    "subset": "visual_qa",
    "total_tokens": 11681,
    "n_items": 40,
    "item_sources": {
      "auxqa": 40
    },
    "qtypes": {
      "present": 6,
      "point": 11,
      "leftright": 4,
      "state": 2,
      "holding": 11,
      "list": 2,
      "identify": 3,
      "closer": 1
    }
  }
}
```

[本条结构化检查记录](../records/captain_broken_refs.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
