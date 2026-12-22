# SPAR-CoSFT-Sim/calvin

[返回全部来源和格式目录](../README.md)

格式：`Parquet · JSON 字符串多轮对话 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-CoSFT-Sim/data/calvin/train-00001-of-00002.parquet",
  "locator": "row=0",
  "bytes": 202035105,
  "mtime_ns": 1797908279796200545
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/a961d21652cd4e268ce7248affb3bacff7a72ebb9d0b1dd2490710a254868988.jpg)

### row.images[1].bytes

![实际媒体](../assets/1f98616271081dc76e3edd1337766df721f650d48c7491f8c7eb9b11a21ecc1c.jpg)

### row.images[2].bytes

![实际媒体](../assets/32dcf2f26284ef17bb6a45ae6fb83547942090d74ae161261883f0411cf25c47.jpg)

### row.images[3].bytes

![实际媒体](../assets/14949f785d788f0e0d057b3168a5c39adc0d793193e49908c444b9410c8baaa8.jpg)

### row.images[4].bytes

![实际媒体](../assets/4ffd44c4a47007df3cb2bef709c116844dcc46dffa6bbffe4065fc5bb475a6fa.jpg)

### row.images[5].bytes

![实际媒体](../assets/a42b0d125b5ed4c333bc094223cf3f89e98f7d891ee89a86d17e2eafa7c410b1.jpg)

## 原生 Schema

```text
id: string
suite: string
task: string
embodiment: string
turn_n: int32
image_n: int32
frame_n: int32
replay_success: bool
has_think: bool
masked_turns: list<element: int32>
  child 0, element: int32
messages: string
images: list<element: struct<bytes: binary, path: string>>
  child 0, element: struct<bytes: binary, path: string>
      child 0, bytes: binary
      child 1, path: string
-- schema metadata --
huggingface: '{"info": {"features": {"id": {"dtype": "string", "_type": "' + 612
```

## 实际字段与值

```json
{
  "id": "calvin/chunk-000/episode_000489",
  "suite": "calvin",
  "task": "rotate the blue block towards the left",
  "embodiment": "franka_panda",
  "turn_n": 8,
  "image_n": 16,
  "frame_n": 65,
  "replay_success": true,
  "has_think": true,
  "masked_turns": [],
  "messages": {
    "source_count": 17,
    "preview": [
      {
        "role": "system",
        "content": "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action.\n\n## OBSERVATION\n\nThe robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:\n\n{\"<part>\": {\"<quantity>\": <value>, ...}, ...}\n\nLengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to.\n\n## ACTION\n\nThe action changes the listed quantities by these amounts:\n\n{\"<part>\": {\"<quantity>\": <change>, ...}, ...}\n\nWrite the change of every quantity; 0 leaves a quantity as it is.\n\n## EXECUTION\n\nThe action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation.\n\n## RESPONSE FORMAT\n\nEnd your response with exactly one fenced json block containing the action, and nothing after it:\n\n```json\n<action>\n```\n\n## ENVIRONMENT\n\n- Robot and frame: Franka Panda 6-DoF single arm in the tabletop world frame (+x right, +y forward, +z up); gripper width ranges from 0 (closed) to 8.0 cm (open).\n- agentview: a fixed third-person camera observing the tabletop workspace and robot arm.\n- wrist: a camera mounted on the gripper looking forward along the fingers.\n- the episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet.\n\n\n## TASK\n\nrotate the blue block towards the left\n"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 12.1, \"y\": -7.6, \"z\": 53.7, \"roll\": -3.1, \"pitch\": -0.12, \"yaw\": 1.59}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 0,
            "path": "calvin/ep_003454/0000_000_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 1,
            "path": "calvin/ep_003454/0001_000_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -8.3, \"y\": -0.1, \"z\": -1.2, \"roll\": 0.13, \"pitch\": 0.05, \"yaw\": 0.1}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Goal: rotate the blue block towards the left. Stage: approach target. Next: arm large move back/down (-8.3,-0.1,-1.2) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 3.8, \"y\": -7.8, \"z\": 52.5, \"roll\": -2.97, \"pitch\": -0.06, \"yaw\": 1.7}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 2,
            "path": "calvin/ep_003454/0002_001_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 3,
            "path": "calvin/ep_003454/0003_001_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -4.3, \"y\": 0.3, \"z\": -3.4, \"roll\": -0.03, \"pitch\": 0.04, \"yaw\": 0.01}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 2/8: arm large move back/down (-4.3,+0.3,-3.4), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": -0.5, \"y\": -7.5, \"z\": 49.1, \"roll\": -3.01, \"pitch\": -0.02, \"yaw\": 1.7}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 4,
            "path": "calvin/ep_003454/0004_002_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 5,
            "path": "calvin/ep_003454/0005_002_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -0.9, \"y\": -0.1, \"z\": -2.5, \"roll\": -0.05, \"pitch\": 0.04, \"yaw\": 0}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 3/8: arm moderate move back/down (-0.9,-0.1,-2.5), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": -1.4, \"y\": -7.6, \"z\": 46.7, \"roll\": -3.06, \"pitch\": 0.02, \"yaw\": 1.7}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 6,
            "path": "calvin/ep_003454/0006_003_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 7,
            "path": "calvin/ep_003454/0007_003_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 0.3, \"y\": 0.2, \"z\": -0.4, \"roll\": -0.05, \"pitch\": -0.03, \"yaw\": 0.01}, \"gripper\": {\"width\": -8}}\n```",
        "reasoning_content": "Stage: grasp (step 4/8). Target aligned; arm fine move down (+0.3,+0.2,-0.4), close gripper (-8.0)."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": -1.1, \"y\": -7.5, \"z\": 46.2, \"roll\": -3.11, \"pitch\": -0.02, \"yaw\": 1.72}, \"gripper\": {\"width\": 4.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 8,
            "path": "calvin/ep_003454/0008_004_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 9,
            "path": "calvin/ep_003454/0009_004_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 1, \"y\": 0.6, \"z\": 4.9, \"roll\": -0.06, \"pitch\": -0.01, \"yaw\": 0.65}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing transport and align at step 5/8: arm large move forward/left/up (+1.0,+0.6,+4.9) and adjust yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": -0.1, \"y\": -6.9, \"z\": 51.1, \"roll\": 3.11, \"pitch\": -0.03, \"yaw\": 2.37}, \"gripper\": {\"width\": 4.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 10,
            "path": "calvin/ep_003454/0010_005_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 11,
            "path": "calvin/ep_003454/0011_005_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 0.1, \"y\": -2.4, \"z\": -1.8, \"roll\": 0.05, \"pitch\": 0.07, \"yaw\": 0.53}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing transport and align at step 6/8: arm moderate move right/down (+0.1,-2.4,-1.8) and adjust yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 0.0, \"y\": -9.4, \"z\": 49.3, \"roll\": -3.13, \"pitch\": 0.04, \"yaw\": 2.9}, \"gripper\": {\"width\": 4.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 12,
            "path": "calvin/ep_003454/0012_006_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 13,
            "path": "calvin/ep_003454/0013_006_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 0.3, \"y\": 0, \"z\": -2.1, \"roll\": -0.06, \"pitch\": 0.06, \"yaw\": 0.21}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing transport and align at step 7/8: arm moderate move down (+0.3,+0.0,-2.1) and adjust yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 0.3, \"y\": -9.3, \"z\": 47.2, \"roll\": 3.1, \"pitch\": 0.11, \"yaw\": 3.11}, \"gripper\": {\"width\": 4.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 14,
            "path": "calvin/ep_003454/0014_007_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 15,
            "path": "calvin/ep_003454/0015_007_wrist.jpg"
          }
        ]
      }
    ],
    "truncated": true
  },
  "images": [
    {
      "bytes": {
        "asset_ref": "assets/a961d21652cd4e268ce7248affb3bacff7a72ebb9d0b1dd2490710a254868988.jpg",
        "sha256": "a961d21652cd4e268ce7248affb3bacff7a72ebb9d0b1dd2490710a254868988",
        "size_wh": [
          200,
          200
        ],
        "label": "row.images[0].bytes"
      },
      "path": "calvin/ep_003454/0000_000_agentview.jpg"
    },
    {
      "bytes": {
        "asset_ref": "assets/1f98616271081dc76e3edd1337766df721f650d48c7491f8c7eb9b11a21ecc1c.jpg",
        "sha256": "1f98616271081dc76e3edd1337766df721f650d48c7491f8c7eb9b11a21ecc1c",
        "size_wh": [
          84,
          84
        ],
        "label": "row.images[1].bytes"
      },
      "path": "calvin/ep_003454/0001_000_wrist.jpg"
    },
    {
      "bytes": {
        "asset_ref": "assets/32dcf2f26284ef17bb6a45ae6fb83547942090d74ae161261883f0411cf25c47.jpg",
        "sha256": "32dcf2f26284ef17bb6a45ae6fb83547942090d74ae161261883f0411cf25c47",
        "size_wh": [
          200,
          200
        ],
        "label": "row.images[2].bytes"
      },
      "path": "calvin/ep_003454/0002_001_agentview.jpg"
    },
    {
      "bytes": {
        "asset_ref": "assets/14949f785d788f0e0d057b3168a5c39adc0d793193e49908c444b9410c8baaa8.jpg",
        "sha256": "14949f785d788f0e0d057b3168a5c39adc0d793193e49908c444b9410c8baaa8",
        "size_wh": [
          84,
          84
        ],
        "label": "row.images[3].bytes"
      },
      "path": "calvin/ep_003454/0003_001_wrist.jpg"
    },
    {
      "bytes": {
        "asset_ref": "assets/4ffd44c4a47007df3cb2bef709c116844dcc46dffa6bbffe4065fc5bb475a6fa.jpg",
        "sha256": "4ffd44c4a47007df3cb2bef709c116844dcc46dffa6bbffe4065fc5bb475a6fa",
        "size_wh": [
          200,
          200
        ],
        "label": "row.images[4].bytes"
      },
      "path": "calvin/ep_003454/0004_002_agentview.jpg"
    },
    {
      "bytes": {
        "asset_ref": "assets/a42b0d125b5ed4c333bc094223cf3f89e98f7d891ee89a86d17e2eafa7c410b1.jpg",
        "sha256": "a42b0d125b5ed4c333bc094223cf3f89e98f7d891ee89a86d17e2eafa7c410b1",
        "size_wh": [
          84,
          84
        ],
        "label": "row.images[5].bytes"
      },
      "path": "calvin/ep_003454/0005_002_wrist.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 12423,
        "sha256": "f9d62959caa487fe9a5b8caca37c374f3161fe61afd63fedc6af64efcd1eaab2",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0006_003_agentview.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 3479,
        "sha256": "15bfe3b6d73430e610277cb2bf71841b27e3399294234abb4ea31cbc486ace6b",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0007_003_wrist.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 12404,
        "sha256": "491e913481a8cd305601e88dfd4e33cbc0a500abe40c69cf00c055d8275b02a3",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0008_004_agentview.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 3280,
        "sha256": "5536cccd22647979254cb5f3c8400ef189b5456b053e43663a85bba131ea3250",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0009_004_wrist.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 12681,
        "sha256": "38855deac1d547d7842cd97342ffce858e1df06fe0b95bc8abff7432d97d24c5",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0010_005_agentview.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 3561,
        "sha256": "75c7f94e2eeb726d842edde360aa19ca9756dd8dbb0cbf2da3eaa59a04cf0166",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0011_005_wrist.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 12691,
        "sha256": "3dd139f5baab2b73da3000f7a5132a1b1ca7606166f4a1143609a2d91392a291",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0012_006_agentview.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 3308,
        "sha256": "dabd69f01a8549fd61fd089a62928d085667cc61aa3c02365a95bb02a389daa7",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0013_006_wrist.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 12542,
        "sha256": "11dd3e17d88c42612cac1bf82ad4a17aad047ff701c18e4100c5c21065b4e260",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0014_007_agentview.jpg"
    },
    {
      "bytes": {
        "binary_bytes": 2948,
        "sha256": "8695ef3fa8009200d490cc6ccc166eb92f2b86a8f9e0976c15ca09b02da382dc",
        "not_exported": true
      },
      "path": "calvin/ep_003454/0015_007_wrist.jpg"
    }
  ]
}
```

[本条结构化检查记录](../records/cosft_calvin.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
