# SPAR-CoSFT-Sim/libero

[返回全部来源和格式目录](../README.md)

格式：`Parquet · JSON 字符串多轮对话 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-CoSFT-Sim/data/libero/train-00017-of-00030.parquet",
  "locator": "row=0",
  "bytes": 473812152,
  "mtime_ns": 1797908911271038380
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/fcbf5a1f6f81415ff93e8ec2b7e34611e67babd227c78a73072ed1a42ca5e548.jpg)

### row.images[1].bytes

![实际媒体](../assets/4558f2475a9eb8b24dccb9090a2ff2b94677f43b10d1411cecc2ac2880bdb306.jpg)

### row.images[2].bytes

![实际媒体](../assets/bc96c0c022b0632d058d66d63f72e1a15962d83ec4f26b1db5d26804bea6783e.jpg)

### row.images[3].bytes

![实际媒体](../assets/68392f595efce9daf5e7fbf05fe6bd045d0bb7d7b2e7566269c675d8bb7bf351.jpg)

### row.images[4].bytes

![实际媒体](../assets/3328be264b3945d527acfb14aa2f15de36ac8e4eb90ada84c105466508c4998e.jpg)

### row.images[5].bytes

![实际媒体](../assets/3f29befa718b8ada4c1291c4f675b55ff3b1c262fa800aaff5ef4496a8eead23.jpg)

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
  "id": "libero/libero_goal/open_the_middle_drawer_of_the_cabinet/demo_36",
  "suite": "libero",
  "task": "open_the_middle_drawer_of_the_cabinet",
  "embodiment": "franka_panda",
  "turn_n": 11,
  "image_n": 22,
  "frame_n": 126,
  "replay_success": true,
  "has_think": true,
  "masked_turns": [],
  "messages": {
    "source_count": 23,
    "preview": [
      {
        "role": "system",
        "content": "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action.\n\n## OBSERVATION\n\nThe robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:\n\n{\"<part>\": {\"<quantity>\": <value>, ...}, ...}\n\nLengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to.\n\n## ACTION\n\nThe action changes the listed quantities by these amounts:\n\n{\"<part>\": {\"<quantity>\": <change>, ...}, ...}\n\nWrite the change of every quantity; 0 leaves a quantity as it is.\n\n## EXECUTION\n\nThe action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation.\n\n## RESPONSE FORMAT\n\nEnd your response with exactly one fenced json block containing the action, and nothing after it:\n\n```json\n<action>\n```\n\n## ENVIRONMENT\n\n- agentview: a fixed camera; the robot's base is at the top of its image, +x points toward the bottom of the image and +y toward its left.\n- wrist: a camera on the gripper; with the gripper pointing straight down at yaw 0, +x points toward the top of its image and +y toward its right.\n- the episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet.\n\n## TASK\n\nopen the middle drawer of the cabinet\n"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 46.1, \"y\": -0.3, \"z\": 25.6, \"roll\": -3.14, \"pitch\": 0.09, \"yaw\": 0.02}, \"gripper\": {\"width\": 6.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 0,
            "path": "libero/ep_003773/0000_000_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 1,
            "path": "libero/ep_003773/0001_000_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 7.7, \"y\": -1, \"z\": -0.6, \"roll\": -0.03, \"pitch\": 0.1, \"yaw\": 0.16}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Goal: open_the_middle_drawer_of_the_cabinet. Stage: initial approach. Next: arm large move forward/right/down (+7.7,-1.0,-0.6) and adjust yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 53.9, \"y\": -1.2, \"z\": 25.0, \"roll\": 3.12, \"pitch\": 0.2, \"yaw\": 0.18}, \"gripper\": {\"width\": 7.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 2,
            "path": "libero/ep_003773/0002_001_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 3,
            "path": "libero/ep_003773/0003_001_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 4, \"y\": -0.8, \"z\": -0.7, \"roll\": -0.07, \"pitch\": 0.08, \"yaw\": 0.22}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing continuous manipulation at step 2/11: arm large move forward/right/down (+4.0,-0.8,-0.7) and adjust yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 58.1, \"y\": -2.0, \"z\": 24.3, \"roll\": 3.05, \"pitch\": 0.3, \"yaw\": 0.4}, \"gripper\": {\"width\": 7.9}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 4,
            "path": "libero/ep_003773/0004_002_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 5,
            "path": "libero/ep_003773/0005_002_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 3.4, \"y\": -1.1, \"z\": -6.1, \"roll\": -0.05, \"pitch\": 0.34, \"yaw\": 0.68}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing continuous manipulation at step 3/11: arm large move forward/right/down (+3.4,-1.1,-6.1) and adjust pitch/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 61.2, \"y\": -3.1, \"z\": 18.2, \"roll\": 2.99, \"pitch\": 0.63, \"yaw\": 1.08}, \"gripper\": {\"width\": 7.9}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 6,
            "path": "libero/ep_003773/0006_003_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 7,
            "path": "libero/ep_003773/0007_003_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 3.7, \"y\": -1.3, \"z\": -2.2, \"roll\": 0.34, \"pitch\": 0.2, \"yaw\": 0.52}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing continuous manipulation at step 4/11: arm large move forward/right/down (+3.7,-1.3,-2.2) and adjust roll/pitch/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 65.2, \"y\": -4.4, \"z\": 16.0, \"roll\": -2.94, \"pitch\": 0.83, \"yaw\": 1.6}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 8,
            "path": "libero/ep_003773/0008_004_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 9,
            "path": "libero/ep_003773/0009_004_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 3, \"y\": -3, \"z\": 0, \"roll\": 0.07, \"pitch\": 0.09, \"yaw\": 0.24}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing continuous manipulation at step 5/11: arm large move forward/right (+3.0,-3.0,+0.0) and adjust yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 68.1, \"y\": -7.3, \"z\": 16.0, \"roll\": -2.87, \"pitch\": 0.92, \"yaw\": 1.83}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 10,
            "path": "libero/ep_003773/0010_005_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 11,
            "path": "libero/ep_003773/0011_005_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 0.3, \"y\": -7.2, \"z\": -2.4, \"roll\": -0.18, \"pitch\": 0.04, \"yaw\": -0.1}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing continuous manipulation at step 6/11: arm large move right/down (+0.3,-7.2,-2.4) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 68.4, \"y\": -14.5, \"z\": 13.6, \"roll\": -3.06, \"pitch\": 0.96, \"yaw\": 1.73}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 12,
            "path": "libero/ep_003773/0012_006_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 13,
            "path": "libero/ep_003773/0013_006_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -0.1, \"y\": -0.7, \"z\": -0.3, \"roll\": -0.02, \"pitch\": 0, \"yaw\": -0.02}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing continuous manipulation at step 7/11: arm fine move right (-0.1,-0.7,-0.3), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 68.4, \"y\": -14.9, \"z\": 13.4, \"roll\": -3.07, \"pitch\": 0.96, \"yaw\": 1.72}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[agentview]"
          },
          {
            "type": "image",
            "image_index": 14,
            "path": "libero/ep_003773/0014_007_agentview.jpg"
          },
          {
            "type": "text",
            "text": "[wrist]"
          },
          {
            "type": "image",
            "image_index": 15,
            "path": "libero/ep_003773/0015_007_wrist.jpg"
          }
        ]
      }
    ],
    "truncated": true
  },
  "images": {
    "source_count": 22,
    "preview": [
      {
        "bytes": {
          "asset_ref": "assets/fcbf5a1f6f81415ff93e8ec2b7e34611e67babd227c78a73072ed1a42ca5e548.jpg",
          "sha256": "fcbf5a1f6f81415ff93e8ec2b7e34611e67babd227c78a73072ed1a42ca5e548",
          "size_wh": [
            512,
            512
          ],
          "label": "row.images[0].bytes"
        },
        "path": "libero/ep_003773/0000_000_agentview.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/4558f2475a9eb8b24dccb9090a2ff2b94677f43b10d1411cecc2ac2880bdb306.jpg",
          "sha256": "4558f2475a9eb8b24dccb9090a2ff2b94677f43b10d1411cecc2ac2880bdb306",
          "size_wh": [
            512,
            512
          ],
          "label": "row.images[1].bytes"
        },
        "path": "libero/ep_003773/0001_000_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/bc96c0c022b0632d058d66d63f72e1a15962d83ec4f26b1db5d26804bea6783e.jpg",
          "sha256": "bc96c0c022b0632d058d66d63f72e1a15962d83ec4f26b1db5d26804bea6783e",
          "size_wh": [
            512,
            512
          ],
          "label": "row.images[2].bytes"
        },
        "path": "libero/ep_003773/0002_001_agentview.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/68392f595efce9daf5e7fbf05fe6bd045d0bb7d7b2e7566269c675d8bb7bf351.jpg",
          "sha256": "68392f595efce9daf5e7fbf05fe6bd045d0bb7d7b2e7566269c675d8bb7bf351",
          "size_wh": [
            512,
            512
          ],
          "label": "row.images[3].bytes"
        },
        "path": "libero/ep_003773/0003_001_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/3328be264b3945d527acfb14aa2f15de36ac8e4eb90ada84c105466508c4998e.jpg",
          "sha256": "3328be264b3945d527acfb14aa2f15de36ac8e4eb90ada84c105466508c4998e",
          "size_wh": [
            512,
            512
          ],
          "label": "row.images[4].bytes"
        },
        "path": "libero/ep_003773/0004_002_agentview.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/3f29befa718b8ada4c1291c4f675b55ff3b1c262fa800aaff5ef4496a8eead23.jpg",
          "sha256": "3f29befa718b8ada4c1291c4f675b55ff3b1c262fa800aaff5ef4496a8eead23",
          "size_wh": [
            512,
            512
          ],
          "label": "row.images[5].bytes"
        },
        "path": "libero/ep_003773/0005_002_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 59698,
          "sha256": "4fcf6a9adc53d1c2f71b8bd8fb984c9491a4484ee34ac28b6c24609384382a61",
          "not_exported": true
        },
        "path": "libero/ep_003773/0006_003_agentview.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 62787,
          "sha256": "04b986cc136dd3f31c8a011ebe66e476c422426d3870adba32659ff915cc3f68",
          "not_exported": true
        },
        "path": "libero/ep_003773/0007_003_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 58955,
          "sha256": "1764fb73ccac60bf3b6344531b9f26f1686d13344602f6d641f134e24d817070",
          "not_exported": true
        },
        "path": "libero/ep_003773/0008_004_agentview.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 66760,
          "sha256": "a422eccce9c0e4b4c817a5b9144843935ccb217d42e7e0815c2318cd696bc6ad",
          "not_exported": true
        },
        "path": "libero/ep_003773/0009_004_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 57817,
          "sha256": "3f5bfb3be7030759445af38418496c85f64fd884f42a6f6e63ad36b175eb59fc",
          "not_exported": true
        },
        "path": "libero/ep_003773/0010_005_agentview.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 52310,
          "sha256": "e317baa844098904acb642dc6db6c9c40526681fc2acbb56e698d0a6923143be",
          "not_exported": true
        },
        "path": "libero/ep_003773/0011_005_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 57950,
          "sha256": "33b8cbbf0d694d1fcfdd270307571240563fc4c0218098fa1bf47ee788d9f955",
          "not_exported": true
        },
        "path": "libero/ep_003773/0012_006_agentview.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 32913,
          "sha256": "d5c427ea3f0c23f8f36135e9c13dc2e3903b0cf377497f4e0478720cf137fba9",
          "not_exported": true
        },
        "path": "libero/ep_003773/0013_006_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 57970,
          "sha256": "bff9fd46ff0af0df4e39d2b6cdd212787541a626407c52179ce772068498eb21",
          "not_exported": true
        },
        "path": "libero/ep_003773/0014_007_agentview.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 31910,
          "sha256": "197d64506bf3e7a8664825723ba352a53110266d657d7b8952e6d986078855bb",
          "not_exported": true
        },
        "path": "libero/ep_003773/0015_007_wrist.jpg"
      }
    ],
    "truncated": true
  }
}
```

[本条结构化检查记录](../records/cosft_libero.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
