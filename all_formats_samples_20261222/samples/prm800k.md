# openai/prm800k-main

[返回全部来源和格式目录](../README.md)

格式：`JSONL · 过程步骤/候选/rating`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "openai/prm800k-main/prm800k/data/phase1_test.jsonl",
  "locator": "line=1",
  "bytes": 829105,
  "mtime_ns": 1685641259000000000
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "labeler": "e90a38f3-3135-4465-87af-3e6322e3d772",
  "timestamp": "2022-07-30T23:23:32.118856",
  "generation": null,
  "is_quality_control_question": false,
  "is_initial_screening_question": false,
  "question": {
    "problem": "Three pencils and a jumbo eraser cost $\\$1.24$. Five pencils and a jumbo eraser cost $\\$1.82$. No prices include tax. In cents, what is the cost of a pencil?",
    "ground_truth_answer": "29"
  },
  "label": {
    "steps": [
      {
        "completions": [
          {
            "text": "Let's call the price of a pencil p and the price of a jumbo eraser e. Then we can write two equations.",
            "rating": 1,
            "flagged": false
          }
        ],
        "human_completion": null,
        "chosen_completion": 0
      },
      {
        "completions": [
          {
            "text": "The first equation is 3p + e = 124, and the second equation is 5p + e = 182.",
            "rating": -1,
            "flagged": false
          },
          {
            "text": "The first equation is 3p+e=124, and the second is 5p+e=182.",
            "rating": -1,
            "flagged": false
          },
          {
            "text": "The first equation is 3p + e = 124.",
            "rating": -1,
            "flagged": false
          },
          {
            "text": "The first equation is $3p+e=124$. The second equation is $5p+e=182$.",
            "rating": -1,
            "flagged": false
          },
          {
            "text": "The first equation is $3p+e=124$.",
            "rating": -1,
            "flagged": false
          }
        ],
        "human_completion": {
          "text": "We have $3p+e=1.24$ and $5p+e=1.82$.",
          "rating": null,
          "source": "human",
          "flagged": false
        },
        "chosen_completion": null
      },
      {
        "completions": [
          {
            "text": "To solve this system, let's subtract the first equation from the second equation. This will eliminate e.",
            "rating": 1,
            "flagged": false
          }
        ],
        "human_completion": null,
        "chosen_completion": 0
      },
      {
        "completions": [
          {
            "text": "$5p+e-3p-e=1.82-1.24$.",
            "rating": 1,
            "flagged": false
          }
        ],
        "human_completion": null,
        "chosen_completion": 0
      },
      {
        "completions": [
          {
            "text": "This simplifies to $2p=0.58$. So $p=0.29$.",
            "rating": 1,
            "flagged": false
          }
        ],
        "human_completion": null,
        "chosen_completion": 0
      },
      {
        "completions": [
          {
            "text": "We could also solve this system by substitution.",
            "rating": 0,
            "flagged": false
          },
          {
            "text": "So a pencil costs $0.29.",
            "rating": 1,
            "flagged": false
          },
          {
            "text": "Right. One pencil costs $\\$0.29$.",
            "rating": 1,
            "flagged": false
          },
          {
            "text": "So the price of a pencil is 29 cents.\n\n# Answer\n\n29",
            "rating": 1,
            "flagged": false
          },
          {
            "text": "That means a pencil costs 29 cents.\n\n# Answer\n\n29",
            "rating": 1,
            "flagged": false
          }
        ],
        "human_completion": null,
        "chosen_completion": 4
      }
    ],
    "total_time": 293250,
    "finish_reason": "solution"
  }
}
```

[本条结构化检查记录](../records/prm800k.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
