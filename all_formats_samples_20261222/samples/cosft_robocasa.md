# SPAR-CoSFT-Sim/robocasa

[返回全部来源和格式目录](../README.md)

格式：`Parquet · JSON 字符串多轮对话 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-CoSFT-Sim/data/robocasa/train-00015-of-00027.parquet",
  "locator": "row=0",
  "bytes": 476084202,
  "mtime_ns": 1797909769366255375
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/f64b56abdfe8811567c7157285e8b3cb54c44dbb4812974bfb436340e59795c9.jpg)

### row.images[1].bytes

![实际媒体](../assets/7e7a7a0c471851b000e0c5291843f20603623c2b8a13a452cf0f29abd09a98f0.jpg)

### row.images[2].bytes

![实际媒体](../assets/8a843be0f0fb4f695726e3079c7c4bd7da4e77926bd9cfd5df7b27393fb17ce1.jpg)

### row.images[3].bytes

![实际媒体](../assets/af7526997f2a25936f9f0b7fee0575b216ae2e22889edab51a4dcd98bcf73a0a.jpg)

### row.images[4].bytes

![实际媒体](../assets/a6fcb2c0ae6b59a01b360c5728aa911e89bafd9fb4d0b56539f8bdb672690a66.jpg)

### row.images[5].bytes

![实际媒体](../assets/31ca8e9801c136f575fac3ec55569e87f98683950e9f90aef918fe75945f95a6.jpg)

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
  "id": "robocasa/CoffeeSetupMug/ep_002352",
  "suite": "robocasa",
  "task": "pick the mug from the counter and place it under the coffee machine dispenser",
  "embodiment": "franka_panda_omron",
  "turn_n": 26,
  "image_n": 78,
  "frame_n": 364,
  "replay_success": true,
  "has_think": true,
  "masked_turns": [],
  "messages": {
    "source_count": 53,
    "preview": [
      {
        "role": "system",
        "content": "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action.\n\n## OBSERVATION\n\nThe robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:\n\n{\"<part>\": {\"<quantity>\": <value>, ...}, ...}\n\nLengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to.\n\n## ACTION\n\nThe action changes the listed quantities by these amounts:\n\n{\"<part>\": {\"<quantity>\": <change>, ...}, ...}\n\nWrite the change of every quantity; 0 leaves a quantity as it is.\n\n## EXECUTION\n\nThe action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation.\n\n## RESPONSE FORMAT\n\nEnd your response with exactly one fenced json block containing the action, and nothing after it:\n\n```json\n<action>\n```\n\n## ENVIRONMENT\n\n- Robot and frame: Franka Panda 6-DoF single arm mounted on a kitchen counter workstation in the robot base frame (+x forward toward the counter and appliances, +y left, +z up); gripper width ranges from 0 (closed) to 8.0 cm (open).\n- left_view: a fixed third-person camera on the robot's left (+y) side looking forward and down across the arm and kitchen workspace.\n- right_view: a fixed third-person camera on the robot's right (-y) side looking forward and down across the arm and kitchen workspace.\n- wrist_view: a camera mounted on the wrist looking forward along the two parallel fingers.\n- the episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet.\n\n\n## TASK\n\npick the mug from the counter and place it under the coffee machine dispenser\n"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 25.6, \"y\": 1.3, \"z\": 60.4, \"roll\": -3.1, \"pitch\": -0.3, \"yaw\": 0.08}, \"gripper\": {\"width\": 4.1}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 0,
            "path": "robocasa/ep_005180/0000_000_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 1,
            "path": "robocasa/ep_005180/0001_000_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 2,
            "path": "robocasa/ep_005180/0002_000_wrist_view.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 0.4, \"y\": -2.6, \"z\": -0.7, \"roll\": -0.01, \"pitch\": 0.03, \"yaw\": 0.05}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Goal: pick the mug from the counter and place it under the coffee machine dispenser. Stage: approach target. Next: arm moderate move forward/right/down (+0.4,-2.6,-0.7), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 25.9, \"y\": -1.2, \"z\": 59.8, \"roll\": -3.11, \"pitch\": -0.27, \"yaw\": 0.13}, \"gripper\": {\"width\": 7.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 3,
            "path": "robocasa/ep_005180/0003_001_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 4,
            "path": "robocasa/ep_005180/0004_001_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 5,
            "path": "robocasa/ep_005180/0005_001_wrist_view.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -2.4, \"y\": 2.4, \"z\": 0.1, \"roll\": 0, \"pitch\": 0.03, \"yaw\": 0.07}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Progress 2/26 (approach target): arm moderate move back/left (-2.4,+2.4,+0.1), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 23.5, \"y\": 1.1, \"z\": 59.8, \"roll\": -3.11, \"pitch\": -0.24, \"yaw\": 0.2}, \"gripper\": {\"width\": 7.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 6,
            "path": "robocasa/ep_005180/0006_002_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 7,
            "path": "robocasa/ep_005180/0007_002_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 8,
            "path": "robocasa/ep_005180/0008_002_wrist_view.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -6.5, \"y\": -1.4, \"z\": -2.2, \"roll\": -0.02, \"pitch\": 0.03, \"yaw\": 0.11}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Progress 3/26 (approach target): arm large move back/right/down (-6.5,-1.4,-2.2), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 17.0, \"y\": -0.2, \"z\": 57.6, \"roll\": -3.13, \"pitch\": -0.22, \"yaw\": 0.31}, \"gripper\": {\"width\": 7.9}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 9,
            "path": "robocasa/ep_005180/0009_003_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 10,
            "path": "robocasa/ep_005180/0010_003_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 11,
            "path": "robocasa/ep_005180/0011_003_wrist_view.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -3.7, \"y\": -4.3, \"z\": -3.7, \"roll\": -0.05, \"pitch\": -0.04, \"yaw\": 0.19}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Progress 4/26 (approach target): arm large move back/right/down (-3.7,-4.3,-3.7) and adjust yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 13.3, \"y\": -4.5, \"z\": 53.9, \"roll\": 3.1, \"pitch\": -0.26, \"yaw\": 0.5}, \"gripper\": {\"width\": 7.9}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 12,
            "path": "robocasa/ep_005180/0012_004_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 13,
            "path": "robocasa/ep_005180/0013_004_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 14,
            "path": "robocasa/ep_005180/0014_004_wrist_view.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": -0.9, \"y\": -3.4, \"z\": -7.5, \"roll\": -0.05, \"pitch\": -0.3, \"yaw\": 0.41}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Progress 5/26 (approach target): arm large move back/right/down (-0.9,-3.4,-7.5) and adjust pitch/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 12.4, \"y\": -7.9, \"z\": 46.3, \"roll\": 3.06, \"pitch\": -0.56, \"yaw\": 0.91}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 15,
            "path": "robocasa/ep_005180/0015_005_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 16,
            "path": "robocasa/ep_005180/0016_005_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 17,
            "path": "robocasa/ep_005180/0017_005_wrist_view.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 1.1, \"y\": -3.3, \"z\": -7.7, \"roll\": 0.18, \"pitch\": -0.28, \"yaw\": 0.34}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Progress 6/26 (approach target): arm large move forward/right/down (+1.1,-3.3,-7.7) and adjust roll/pitch/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 13.5, \"y\": -11.2, \"z\": 38.7, \"roll\": -3.05, \"pitch\": -0.83, \"yaw\": 1.25}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 18,
            "path": "robocasa/ep_005180/0018_006_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 19,
            "path": "robocasa/ep_005180/0019_006_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 20,
            "path": "robocasa/ep_005180/0020_006_wrist_view.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"arm\": {\"x\": 1.6, \"y\": -0.8, \"z\": -2.4, \"roll\": -0.12, \"pitch\": -0.1, \"yaw\": 0.19}, \"gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Progress 7/26 (approach target): arm moderate move forward/right/down (+1.6,-0.8,-2.4) and adjust roll/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"arm\": {\"x\": 15.1, \"y\": -12.1, \"z\": 36.2, \"roll\": 3.12, \"pitch\": -0.93, \"yaw\": 1.44}, \"gripper\": {\"width\": 8.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[left_view]"
          },
          {
            "type": "image",
            "image_index": 21,
            "path": "robocasa/ep_005180/0021_007_left_view.jpg"
          },
          {
            "type": "text",
            "text": "[right_view]"
          },
          {
            "type": "image",
            "image_index": 22,
            "path": "robocasa/ep_005180/0022_007_right_view.jpg"
          },
          {
            "type": "text",
            "text": "[wrist_view]"
          },
          {
            "type": "image",
            "image_index": 23,
            "path": "robocasa/ep_005180/0023_007_wrist_view.jpg"
          }
        ]
      }
    ],
    "truncated": true
  },
  "images": {
    "source_count": 78,
    "preview": [
      {
        "bytes": {
          "asset_ref": "assets/f64b56abdfe8811567c7157285e8b3cb54c44dbb4812974bfb436340e59795c9.jpg",
          "sha256": "f64b56abdfe8811567c7157285e8b3cb54c44dbb4812974bfb436340e59795c9",
          "size_wh": [
            256,
            256
          ],
          "label": "row.images[0].bytes"
        },
        "path": "robocasa/ep_005180/0000_000_left_view.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/7e7a7a0c471851b000e0c5291843f20603623c2b8a13a452cf0f29abd09a98f0.jpg",
          "sha256": "7e7a7a0c471851b000e0c5291843f20603623c2b8a13a452cf0f29abd09a98f0",
          "size_wh": [
            256,
            256
          ],
          "label": "row.images[1].bytes"
        },
        "path": "robocasa/ep_005180/0001_000_right_view.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/8a843be0f0fb4f695726e3079c7c4bd7da4e77926bd9cfd5df7b27393fb17ce1.jpg",
          "sha256": "8a843be0f0fb4f695726e3079c7c4bd7da4e77926bd9cfd5df7b27393fb17ce1",
          "size_wh": [
            256,
            256
          ],
          "label": "row.images[2].bytes"
        },
        "path": "robocasa/ep_005180/0002_000_wrist_view.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/af7526997f2a25936f9f0b7fee0575b216ae2e22889edab51a4dcd98bcf73a0a.jpg",
          "sha256": "af7526997f2a25936f9f0b7fee0575b216ae2e22889edab51a4dcd98bcf73a0a",
          "size_wh": [
            256,
            256
          ],
          "label": "row.images[3].bytes"
        },
        "path": "robocasa/ep_005180/0003_001_left_view.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/a6fcb2c0ae6b59a01b360c5728aa911e89bafd9fb4d0b56539f8bdb672690a66.jpg",
          "sha256": "a6fcb2c0ae6b59a01b360c5728aa911e89bafd9fb4d0b56539f8bdb672690a66",
          "size_wh": [
            256,
            256
          ],
          "label": "row.images[4].bytes"
        },
        "path": "robocasa/ep_005180/0004_001_right_view.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/31ca8e9801c136f575fac3ec55569e87f98683950e9f90aef918fe75945f95a6.jpg",
          "sha256": "31ca8e9801c136f575fac3ec55569e87f98683950e9f90aef918fe75945f95a6",
          "size_wh": [
            256,
            256
          ],
          "label": "row.images[5].bytes"
        },
        "path": "robocasa/ep_005180/0005_001_wrist_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 19233,
          "sha256": "cf53b5d24fcbfe3f212c808e32ed0ce55aa825b5fe0de5c2e98161da3f081380",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0006_002_left_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 18349,
          "sha256": "c25440e05652c3b4fd7e32fa7a93d630a8304275c7f216bd8167d5f70a199a19",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0007_002_right_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 15659,
          "sha256": "645cf092c43870dc0813a01f9e1b798cad6b5916037070f3d8eeec2a3991f401",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0008_002_wrist_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 19253,
          "sha256": "80e37871a6aab0719db000c243bc04851faff73584785a73a35be6a59546f7a9",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0009_003_left_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 18174,
          "sha256": "ae09a196364d33303dd5ff0cb1769fde619f700d25d2479c2ea2f60516e49392",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0010_003_right_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 17858,
          "sha256": "a525860d03284744303192a0d8009540c63021ec35b3b7738bab46136ba18a59",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0011_003_wrist_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 19361,
          "sha256": "accd8b36efc49476ece48d5d63f2f1460e844f17f96f637ed4b1b3a05e9f95d1",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0012_004_left_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 18162,
          "sha256": "568dbdb0703efc23f5ea8f4ad15b305bf86376211de5b89caf364ce626276b6a",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0013_004_right_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 17750,
          "sha256": "5a0cf525a16a1a69e7916383521a1b8d6154f7ff6775e96f3342f7120e817708",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0014_004_wrist_view.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 19737,
          "sha256": "c0bc595fe4cdb348c2142f5dfd724b4768a8086691d9d9caa7ce7ad817194651",
          "not_exported": true
        },
        "path": "robocasa/ep_005180/0015_005_left_view.jpg"
      }
    ],
    "truncated": true
  }
}
```

[本条结构化检查记录](../records/cosft_robocasa.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
