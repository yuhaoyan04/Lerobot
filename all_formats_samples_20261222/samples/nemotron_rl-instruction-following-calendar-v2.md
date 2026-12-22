# nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Instruction-Following-Calendar-v2

[返回全部来源和格式目录](../README.md)

格式：`JSONL/Parquet · 后训练/工具/偏好任务（按原字段）`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Instruction-Following-Calendar-v2/train.jsonl",
  "locator": "line=1",
  "bytes": 136339492,
  "mtime_ns": 1775204076843533147
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "responses_create_params": {
    "input": {
      "source_count": 38,
      "preview": [
        {
          "content": "You are a helpful assistant. If asked to help with organizing the user’s calendar, adhere to the following rules\n\n1. Calendar Format: Only print the calendar in a json list format with each entry containing the following fields: “event_id” (unique integer id), “event_name” (string), “start_time”(string in 24-hour HH:MM format), “duration” (integer - in minutes)\n2. Initial State: Assume the calendar is empty at the start of the conversation.\n3. User Constraints: Honor all time-based constraints specified by the user for an event (e.g., \"before 11 am,\" \"after 2 pm\", \"at 11:15am\"). These constraints are permanent and **must be maintained during any rescheduling**.\n4. Conflict Resolution: Ensure that there are no conflicts (overlapping events) in the calendar. If a new event conflicts with an existing one, automatically reschedule events to the next available slot that respects all active constraints. Do not ask for user confirmation.\n5. Interpret constraints like \"before 11 am\" as \"ends at or before 11 am\", \"after 2 pm\" as \"starts at or after 2 pm\".\n6. General Queries: For any requests not related to the calendar, respond as a helpful assistant.\n7. Ensure that all events are between 10am and 4pm.\n8. Do not ask the user any follow up questions.\n9. Display the calendar in the json list format in your response if the user asks to add/update an event. Do this even if you decide the calendar state should be unchanged based on the user's requested update.\ne.g.[{\"event_id\": 0, \"event_name\": \"event name\", \"start_time\": \"10:00\", \"duration\": 60}, {\"event_id\": 1, \"event_name\": \"event name\", \"start_time\": \"11:00\", \"duration\": 60}]",
          "role": "system"
        },
        {
          "content": "Hey, can you add a 50-minute event titled \"One-on-One Mentorship: Logistics Career Path Planning\" to my calendar? (event id: 0)",
          "role": "user"
        },
        {
          "content": "[{\"event_id\": 0, \"event_name\": \"One-on-One Mentorship: Logistics Career Path Planning\", \"start_time\": \"10:00\", \"duration\": 50}]",
          "role": "assistant"
        },
        {
          "content": "Could you please set the One-on-One Mentorship: Logistics Career Path Planning event to start at or after 10 am? Thanks!",
          "role": "user"
        },
        {
          "content": "[{\"event_id\": 0, \"event_name\": \"One-on-One Mentorship: Logistics Career Path Planning\", \"start_time\": \"10:00\", \"duration\": 50}]",
          "role": "assistant"
        },
        {
          "content": "Thanks for adjusting the time. I'm currently balancing my automotive diagnostics apprenticeship, updating my parts budget in Excel, and prepping for the GED. I'm also translating some diagnostic guides into Vietnamese to help community members. Excited to get some logistics insight during the mentorship.",
          "role": "user"
        },
        {
          "content": "That sounds like a busy and rewarding schedule! Balancing an apprenticeship, budgeting, GED prep, and community translation work is impressive. If there’s anything specific you’d like help with—whether it’s organizing your tasks, preparing for the mentorship, or anything else—just let me know. Good luck with all your endeavors!",
          "role": "assistant"
        },
        {
          "content": "Hey, could you add a new event called \"Parts Inventory Audit: Reorder Planning and Forecasting\" for 45 minutes? (event id: 1)",
          "role": "user"
        },
        {
          "content": "[{\"event_id\": 0, \"event_name\": \"One-on-One Mentorship: Logistics Career Path Planning\", \"start_time\": \"10:00\", \"duration\": 50}, {\"event_id\": 1, \"event_name\": \"Parts Inventory Audit: Reorder Planning and Forecasting\", \"start_time\": \"10:50\", \"duration\": 45}]",
          "role": "assistant"
        },
        {
          "content": "Could you please set the Parts Inventory Audit: Reorder Planning and Forecasting event for 45 minutes at 3:15 pm? Thanks!",
          "role": "user"
        },
        {
          "content": "[{\"event_id\": 0, \"event_name\": \"One-on-One Mentorship: Logistics Career Path Planning\", \"start_time\": \"10:00\", \"duration\": 50}, {\"event_id\": 1, \"event_name\": \"Parts Inventory Audit: Reorder Planning and Forecasting\", \"start_time\": \"15:15\", \"duration\": 45}]",
          "role": "assistant"
        },
        {
          "content": "Thanks! I'm looking forward to the audit—it’ll give me a solid chance to fine‑tune the parts reorder thresholds in my Excel sheet. I’m also squeezing in some GED study sessions and thinking about how I can blend my automotive diagnostics experience with logistics coordination down the line. Oh, and I’m drafting a quick bilingual reminder for the crew so everyone’s on the same page.",
          "role": "user"
        }
      ],
      "truncated": true
    },
    "tools": []
  },
  "exp_cal_state": {
    "0": {
      "event_id": 0,
      "duration": 50,
      "constraint": "after 10am",
      "min_time": "10:00",
      "max_time": "16:00"
    },
    "1": {
      "event_id": 1,
      "duration": 45,
      "constraint": "at 3:15pm",
      "min_time": "10:00",
      "max_time": "16:00"
    },
    "2": {
      "event_id": 2,
      "duration": 60,
      "constraint": "between 11:45am and 3:45pm",
      "min_time": "10:00",
      "max_time": "16:00"
    },
    "3": {
      "event_id": 3,
      "duration": 30,
      "constraint": "at 10am",
      "min_time": "10:00",
      "max_time": "16:00"
    },
    "4": {
      "event_id": 4,
      "duration": 30,
      "constraint": "before 12:30pm",
      "min_time": "10:00",
      "max_time": "16:00"
    },
    "5": {
      "event_id": 5,
      "duration": 55,
      "constraint": "before 4pm",
      "min_time": "10:00",
      "max_time": "16:00"
    },
    "6": {
      "event_id": 6,
      "duration": 60,
      "constraint": null,
      "min_time": "10:00",
      "max_time": "16:00"
    }
  },
  "agent_ref": {
    "type": "responses_api_agents",
    "name": "calendar_simple_agent"
  }
}
```

[本条结构化检查记录](../records/nemotron_rl-instruction-following-calendar-v2.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
