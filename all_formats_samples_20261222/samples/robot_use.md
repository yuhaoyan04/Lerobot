# Robot-Use-Agent-SFTData

[返回全部来源和格式目录](../README.md)

格式：`JSONL robot_controller 多轮工具记录 + TAR 引用`；读取状态：`quality_blocked`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "Robot-Use-Agent-SFTData/sft.jsonl",
  "locator": "line=1",
  "bytes": 77390062,
  "mtime_ns": 1797236488736721572
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

**质量阻断：该来源记录混入项目讨论/协作日志，不能当作机器人操作监督。此处只展示字段及定位，未公开无关工作对话。**

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "id": "2026-09-01_01a05ddc_00#full",
  "meta": {
    "episode": "2026-09-01_01a05ddc_00",
    "source": "rct_dataset",
    "benchmark": "robodojo",
    "task": "2026-09-01_01a05ddc_00",
    "instruction": "我们先复现 cycle vla？",
    "total_steps": 3,
    "n_images": 4,
    "supervise_turns": [
      2,
      5,
      8
    ],
    "host_final_success": false
  },
  "field_names": [
    "id",
    "images",
    "tools",
    "messages",
    "meta"
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "robot_controller",
        "description": "Execute robot primitive actions, motion commands, or skill policies on the robot.",
        "parameters": {
          "type": "object",
          "properties": {
            "commands": {
              "type": "array",
              "items": {
                "type": "string"
              },
              "description": "Sequence of primitive commands to execute (e.g. 'left move x +20.0', 'right grasp')."
            },
            "skill": {
              "type": "string",
              "description": "Skill name if calling high-level skills (e.g. 'grasp', 'place', 'retreat')."
            },
            "target_point": {
              "type": "array",
              "items": {
                "type": "number"
              },
              "description": "Target coordinate [u, v] in the camera image."
            }
          },
          "required": [
            "commands"
          ]
        }
      }
    }
  ],
  "messages": {
    "not_exported": true,
    "reason": "Unrelated project discussion/collaboration logs in robot-labeled source row; not a verified manipulation dialogue"
  }
}
```

[本条结构化检查记录](../records/robot_use.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
