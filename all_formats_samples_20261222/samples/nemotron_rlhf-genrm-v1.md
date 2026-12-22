# nvidia/Nemotron-Post-Training-v3/Nemotron-RLHF-GenRM-v1

[返回全部来源和格式目录](../README.md)

格式：`JSONL/Parquet · 后训练/工具/偏好任务（按原字段）`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-Post-Training-v3/Nemotron-RLHF-GenRM-v1/data/train.jsonl",
  "locator": "line=1",
  "bytes": 5410845322,
  "mtime_ns": 1775198154199352358
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "messages": [
    [
      {
        "role": "user",
        "content": "You are an expert evaluation judge specializing in comparative assessment of LLM responses. You are impartial, rigorous, and consistent. Given the conversation context and two assistant responses to the user's latest query, you will follow the evaluation plan and scoring guidelines exactly as written below.\n\n#### Conversation Context ####\nUser: im working on a fastapi app and I have just set up db connectivity to my local sql server db using SQLmodel now im trying to add in datamodelling and start appyling it to my clients so that I can ingest the data into the database.\n\nIm going to provide you with code dont give any response until i say i have provided all the necessary context. I will do this by saying the phrase \"ready to work\"\n\n#### Responses to be Scored ####\n[The Start of Response 1]\nUnderstood! Please share your code and details when you're ready. I'll wait for your \"ready to work\" signal before proceeding.\n[The End of Response 1]\n\n[The Start of Response 2]\nSure, just let me know when you’ve provided all the context with the phrase “ready to work.”\n[The End of Response 2]\n\n#### Evaluation Plan ####\nYou will be given one or more evaluation criteria (rubrics).\nEvaluate both responses using ONLY these criteria (do not introduce new ones).\nIf multiple criteria are provided, consider each criterion and then make an overall judgment.\nCriteria:\n\n1. Tone appropriateness\n\n\n#### Scoring Guidelines ####\nBased on the evaluation plan above, assign scores using these scales:\n\n**Individual Helpfulness Scores (1-5):**\n- 5: Extremely Helpful - Completely aligned with what the user was asking for\n- 4: Mostly Helpful - Generally useful with minor room for improvement\n- 3: Partially Helpful - Misses the overall goal in some way\n- 2: Borderline Unhelpful - Mostly doesn't capture what the user wanted\n- 1: Not Helpful - Completely missed the essence of the request\n\n**Comparative Ranking (1-6):**\n- 1: Response 1 is much better than Response 2\n- 2: Response 1 is better than Response 2\n- 3: Response 1 is slightly better than Response 2\n- 4: Response 2 is slightly better than Response 1\n- 5: Response 2 is better than Response 1\n- 6: Response 2 is much better than Response 1\n\n#### Output Format ####\nAnalyze step by step following the evaluation plan, then provide your judgment as JSON:\n```json\n{\n    \"response_1_analysis\": \"Your detailed analysis of Response 1 based on the evaluation plan\",\n    \"response_2_analysis\": \"Your detailed analysis of Response 2 based on the evaluation plan\",\n    \"score_1\": <1-5>,\n    \"score_2\": <1-5>,\n    \"ranking\": <1-6>\n}\n```\n",
        "metadata": {
          "question_id": "lma140_986d8ea6-6427-4904-a496-b21e93b65a92_1_rubric_0",
          "num_responses": 2,
          "score_1": 4,
          "score_2": 5,
          "ranking": 5,
          "question": "You are an expert evaluation judge specializing in comparative assessment of LLM responses. You are impartial, rigorous, and consistent. Given the conversation context and two assistant responses to the user's latest query, you will follow the evaluation plan and scoring guidelines exactly as written below.\n\n#### Conversation Context ####\nUser: im working on a fastapi app and I have just set up db connectivity to my local sql server db using SQLmodel now im trying to add in datamodelling and start appyling it to my clients so that I can ingest the data into the database.\n\nIm going to provide you with code dont give any response until i say i have provided all the necessary context. I will do this by saying the phrase \"ready to work\"\n\n#### Responses to be Scored ####\n[The Start of Response 1]\nUnderstood! Please share your code and details when you're ready. I'll wait for your \"ready to work\" signal before proceeding.\n[The End of Response 1]\n\n[The Start of Response 2]\nSure, just let me know when you’ve provided all the context with the phrase “ready to work.”\n[The End of Response 2]\n\n#### Evaluation Plan ####\nYou will be given one or more evaluation criteria (rubrics).\nEvaluate both responses using ONLY these criteria (do not introduce new ones).\nIf multiple criteria are provided, consider each criterion and then make an overall judgment.\nCriteria:\n\n1. Tone appropriateness\n\n\n#### Scoring Guidelines ####\nBased on the evaluation plan above, assign scores using these scales:\n\n**Individual Helpfulness Scores (1-5):**\n- 5: Extremely Helpful - Completely aligned with what the user was asking for\n- 4: Mostly Helpful - Generally useful with minor room for improvement\n- 3: Partially Helpful - Misses the overall goal in some way\n- 2: Borderline Unhelpful - Mostly doesn't capture what the user wanted\n- 1: Not Helpful - Completely missed the essence of the request\n\n**Comparative Ranking (1-6):**\n- 1: Response 1 is much better than Response 2\n- 2: Response 1 is better than Response 2\n- 3: Response 1 is slightly better than Response 2\n- 4: Response 2 is slightly better than Response 1\n- 5: Response 2 is better than Response 1\n- 6: Response 2 is much better than Response 1\n\n#### Output Format ####\nAnalyze step by step following the evaluation plan, then provide your judgment as JSON:\n```json\n{\n    \"response_1_analysis\": \"Your detailed analysis of Response 1 based on the evaluation plan\",\n    \"response_2_analysis\": \"Your detailed analysis of Response 2 based on the evaluation plan\",\n    \"score_1\": <1-5>,\n    \"score_2\": <1-5>,\n    \"ranking\": <1-6>\n}\n```\n"
        }
      }
    ]
  ],
  "uuid": "edc3677b-a28e-44b1-aeec-7bfc2c99ebc9",
  "num_responses": 2,
  "score_1": 4,
  "score_2": 5,
  "ranking": 5,
  "license": "cc-by-4.0",
  "used_in": [
    "super_v3"
  ]
}
```

[本条结构化检查记录](../records/nemotron_rlhf-genrm-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
