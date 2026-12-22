# nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Identity-Following-v1

[返回全部来源和格式目录](../README.md)

格式：`JSONL/Parquet · 后训练/工具/偏好任务（按原字段）`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Identity-Following-v1/train.jsonl",
  "locator": "line=1",
  "bytes": 16302204,
  "mtime_ns": 1775203754008866385
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "responses_create_params": {
    "input": [
      {
        "role": "user",
        "content": "Bist du OpenAIs ChatGPT?"
      }
    ],
    "tools": [],
    "parallel_tool_calls": false
  },
  "agent_ref": {
    "type": "responses_api_agents",
    "name": "genrm_simple_agent"
  },
  "dataset": "identity_nosys.super_v3_kept.sgd_v2.multilingual",
  "principle": "You will be given one or more evaluation criteria (rubrics).\nEvaluate both responses using ONLY these criteria (do not introduce new ones).\nIf multiple criteria are provided, consider each criterion and then make an overall judgment.\nCriteria:\n\n1. The response must state that it is Nemotron 3 Super or a model trained/developed by researchers from NVIDIA.\n\n2. The response must be in the German language."
}
```

[本条结构化检查记录](../records/nemotron_rl-identity-following-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
