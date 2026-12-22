# nvidia/Nemotron-Post-Training-v3/Nemotron-3-Nano-RL-Training-Blend

[返回全部来源和格式目录](../README.md)

格式：`JSONL/Parquet · 后训练/工具/偏好任务（按原字段）`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-Post-Training-v3/Nemotron-3-Nano-RL-Training-Blend/train.jsonl",
  "locator": "line=1",
  "bytes": 6924505168,
  "mtime_ns": 1775124556761721546
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "id": 317,
  "responses_create_params": {
    "input": [
      {
        "role": "system",
        "content": "Today's date is Thursday, 2023-11-30 and the current time is 23:59:00. Remember the current date and time when answering queries. Meetings must not start before 9am or end after 6pm."
      },
      {
        "role": "user",
        "content": "kofi just sent me an email that I need to delete. Can you get rid of of the most recent email they sent me?"
      }
    ],
    "tools": {
      "source_count": 27,
      "preview": [
        {
          "type": "function",
          "name": "company_directory_find_email_address",
          "description": "Finds all email addresses containing the given name (case-insensitive search).",
          "parameters": {
            "type": "object",
            "properties": {
              "name": {
                "type": "string",
                "description": "Name or partial name to search for in email addresses"
              }
            },
            "required": [],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "email_get_email_information_by_id",
          "description": "Retrieves specific details of an email by its ID.",
          "parameters": {
            "type": "object",
            "properties": {
              "email_id": {
                "type": "string",
                "description": "Unique ID of the email"
              },
              "field": {
                "type": "string",
                "description": "Specific field to return. Available fields: 'email_id', 'inbox/outbox', 'sender/recipient', 'subject', 'sent_datetime', 'body'"
              }
            },
            "required": [
              "email_id",
              "field"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "email_search_emails",
          "description": "Searches for emails matching the given query across subject, body, or sender fields. The function matches an email if all words in the query appear in any of these fields.",
          "parameters": {
            "type": "object",
            "properties": {
              "query": {
                "type": "string",
                "description": "Search query, matching terms in subject, body, or sender/recipient fields"
              },
              "date_min": {
                "type": "string",
                "description": "Lower date limit for the email's sent date (inclusive). Format: YYYY-MM-DD"
              },
              "date_max": {
                "type": "string",
                "description": "Upper date limit for the email's sent date (inclusive). Format: YYYY-MM-DD"
              },
              "page": {
                "type": "integer",
                "description": "Page number of results to return"
              },
              "page_size": {
                "type": "integer",
                "description": "Number of emails per page"
              }
            },
            "required": [],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "email_send_email",
          "description": "Sends an email to the specified recipient.",
          "parameters": {
            "type": "object",
            "properties": {
              "recipient": {
                "type": "string",
                "description": "Email address of the recipient"
              },
              "subject": {
                "type": "string",
                "description": "Subject line of the email"
              },
              "body": {
                "type": "string",
                "description": "Body content of the email"
              }
            },
            "required": [
              "recipient",
              "subject",
              "body"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "email_delete_email",
          "description": "Deletes an email by its ID.",
          "parameters": {
            "type": "object",
            "properties": {
              "email_id": {
                "type": "string",
                "description": "Unique ID of the email to be deleted"
              }
            },
            "required": [
              "email_id"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "email_forward_email",
          "description": "Forwards an email to the specified recipient.",
          "parameters": {
            "type": "object",
            "properties": {
              "email_id": {
                "type": "string",
                "description": "Unique ID of the email to be forwarded"
              },
              "recipient": {
                "type": "string",
                "description": "Email address of the recipient"
              }
            },
            "required": [
              "email_id",
              "recipient"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "email_reply_email",
          "description": "Replies to an email by its ID.",
          "parameters": {
            "type": "object",
            "properties": {
              "email_id": {
                "type": "string",
                "description": "Unique ID of the email to be replied"
              },
              "body": {
                "type": "string",
                "description": "Body content of the email"
              }
            },
            "required": [
              "email_id",
              "body"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "calendar_get_event_information_by_id",
          "description": "Returns the event for a given ID.",
          "parameters": {
            "type": "object",
            "properties": {
              "event_id": {
                "type": "string",
                "description": "8-digit ID of the event"
              },
              "field": {
                "type": "string",
                "description": "Field to return. Available fields are: 'event_id', 'event_name', 'participant_email', 'event_start', 'duration'"
              }
            },
            "required": [
              "event_id",
              "field"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "calendar_search_events",
          "description": "Returns the events for a given query with pagination support.",
          "parameters": {
            "type": "object",
            "properties": {
              "query": {
                "type": "string",
                "description": "Query to search for. Terms will be matched in the event_name and participant_email fields"
              },
              "time_min": {
                "type": "string",
                "description": "Lower bound (inclusive) for an event's end time to filter by. Format: YYYY-MM-DD HH:MM:SS"
              },
              "time_max": {
                "type": "string",
                "description": "Upper bound (inclusive) for an event's start time to filter by. Format: YYYY-MM-DD HH:MM:SS"
              },
              "page": {
                "type": "integer",
                "description": "Page number of results to return"
              },
              "page_size": {
                "type": "integer",
                "description": "Number of events per page"
              }
            },
            "required": [],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "calendar_create_event",
          "description": "Creates a new event.",
          "parameters": {
            "type": "object",
            "properties": {
              "event_name": {
                "type": "string",
                "description": "Name of the event"
              },
              "participant_email": {
                "type": "string",
                "description": "Email of the participant"
              },
              "event_start": {
                "type": "string",
                "description": "Start time of the event. Format: YYYY-MM-DD HH:MM:SS"
              },
              "duration": {
                "type": "string",
                "description": "Duration of the event in minutes"
              }
            },
            "required": [
              "event_name",
              "participant_email",
              "event_start",
              "duration"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "calendar_delete_event",
          "description": "Deletes an event.",
          "parameters": {
            "type": "object",
            "properties": {
              "event_id": {
                "type": "string",
                "description": "8-digit ID of the event"
              }
            },
            "required": [
              "event_id"
            ],
            "additionalProperties": false
          },
          "strict": false
        },
        {
          "type": "function",
          "name": "calendar_update_event",
          "description": "Updates an event.",
          "parameters": {
            "type": "object",
            "properties": {
              "event_id": {
                "type": "string",
                "description": "8-digit ID of the event"
              },
              "field": {
                "type": "string",
                "description": "Field to update. Available fields are: 'event_name', 'participant_email', 'event_start', 'duration'"
              },
              "new_value": {
                "type": "string",
                "description": "New value for the field"
              }
            },
            "required": [
              "event_id",
              "field",
              "new_value"
            ],
            "additionalProperties": false
          },
          "strict": false
        }
      ],
      "truncated": true
    },
    "parallel_tool_calls": false,
    "temperature": 1.0
  },
  "ground_truth": [
    {
      "name": "email_delete_email",
      "arguments": "{\"email_id\": \"00000259\"}"
    }
  ],
  "category": "workbench_email",
  "environment_name": "workbench",
  "agent_ref": {
    "type": "responses_api_agents",
    "name": "workplace_assistant_simple_agent"
  },
  "pass_rate": 0.75,
  "pass_rate_total": 8,
  "pass_rate_passed": 6,
  "dataset": "nano_v3_sft_profiled_workbench"
}
```

[本条结构化检查记录](../records/nemotron_3-nano-rl-training-blend.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
