# SPAR-CoSFT-Sim/robodojo

[返回全部来源和格式目录](../README.md)

格式：`Parquet · JSON 字符串多轮对话 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-CoSFT-Sim/data/robodojo/train-00039-of-00157.parquet",
  "locator": "row=0",
  "bytes": 511688791,
  "mtime_ns": 1797911519901920733
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/5f3c0d9f3e31949b5e25bf3810207858179f64c9e5a1160cc22a78caee3a6320.jpg)

### row.images[1].bytes

![实际媒体](../assets/b6d17a4aad6030452085e57b7a7a66996c2e032eff98855198df2cc28a815f69.jpg)

### row.images[2].bytes

![实际媒体](../assets/fd1ba662b3ce2426960b64c031ad8620b0e0d4e1717a064420b0ff6c917f5d7e.jpg)

### row.images[3].bytes

![实际媒体](../assets/9356ed35dff77b6394942a20726f4c1152991d06303bfc495bc945a366beb562.jpg)

### row.images[4].bytes

![实际媒体](../assets/a784c72da9cb8e6ba9c504b880822064a49b8ac0e16c7d0c648b15389f751b46.jpg)

### row.images[5].bytes

![实际媒体](../assets/24159ddbad9b40ecdb420c7456293bb4c3260109fcec4500673895c60668ee8f.jpg)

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
  "id": "robodojo/cover_blocks/episode_000367_88bb688b54bf",
  "suite": "robodojo",
  "task": "Cover the blocks from left to right, remember their colors, then uncover them in the order: red, green, and blue.",
  "embodiment": "arx_x5_bimanual",
  "turn_n": 77,
  "image_n": 231,
  "frame_n": 0,
  "replay_success": true,
  "has_think": true,
  "masked_turns": [],
  "messages": {
    "source_count": 155,
    "preview": [
      {
        "role": "system",
        "content": "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action.\n\n## OBSERVATION\n\nThe robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:\n\n{\"<part>\": {\"<quantity>\": <value>, ...}, ...}\n\nLengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to.\n\n## ACTION\n\nThe action changes the listed quantities by these amounts:\n\n{\"<part>\": {\"<quantity>\": <change>, ...}, ...}\n\nWrite the change of every quantity; 0 leaves a quantity as it is.\n\n## EXECUTION\n\nThe action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation.\n\n## RESPONSE FORMAT\n\nEnd your response with exactly one fenced json block containing the action, and nothing after it:\n\n```json\n<action>\n```\n\n## ENVIRONMENT\n\nRobot and frame:\n- left_arm and right_arm share one frame. The origin is midway between the two arms' bases, at the height they are mounted at; +x points forward, +y to the robot's left, +z up.\n- left_arm works on the +y side, right_arm on the -y side.\n\nGripper orientation:\n- Both grippers start pointing forward (roll -1.57, pitch 0, yaw 1.57).\n- To grasp from above, first turn the gripper to point down: from the start, a roll change of +1.57 points it straight down.\n- Pointing down, yaw turns the gripper about the vertical: at yaw 1.57 its fingers sit on its left and right and pinch along y; at yaw 0 they sit in front and behind and pinch along x.\n\nCameras:\n- head: fixed above the robot, looking forward and down. Up in the image is +x (farther from the robot), left is +y.\n- left_wrist, right_wrist: one on each gripper, looking along its fingers, which show at the left and right edges of the image. With the gripper pointing straight down at yaw 1.57, up in the image is +x and left is +y.\n\nEnding:\n- The episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet.\n- Unless the task is to end up holding something, it is done only once both arms are back near the values they started with.\n\nAnswer format:\n- Every action lists all four parts with every quantity; write 0 for whatever should not change. For example, this action only lowers the right gripper by 5 and closes it:\n```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": -5, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": -1}}\n```\n\n## TASK\n\nCover the blocks from left to right, remember their colors, then uncover them in the order: red, green, and blue.\n"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 25.3, \"y\": 30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 8.8}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 0,
            "path": "robodojo/ep_000839/0000_000_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 1,
            "path": "robodojo/ep_000839/0001_000_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 2,
            "path": "robodojo/ep_000839/0002_000_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": -2.4, \"y\": -6.9, \"z\": -3.3, \"roll\": 0.96, \"pitch\": -0.04, \"yaw\": -0.32}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Goal: Cover the blocks from left to right, remember their colors, then uncover them in the order: red, green, and blue. Stage: approach target. Next: left arm large move back/right/down (-2.4,-6.9,-3.3) and adjust roll/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 22.9, \"y\": 23.1, \"z\": 12.4, \"roll\": -0.61, \"pitch\": -0.04, \"yaw\": 1.25}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 8.8}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 3,
            "path": "robodojo/ep_000839/0003_001_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 4,
            "path": "robodojo/ep_000839/0004_001_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 5,
            "path": "robodojo/ep_000839/0005_001_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": -1.8, \"y\": -3.7, \"z\": -1.5, \"roll\": 0.63, \"pitch\": 0.06, \"yaw\": -0.21}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: approach target (2/77). left arm large move back/right/down (-1.8,-3.7,-1.5) and adjust roll/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 21.1, \"y\": 19.4, \"z\": 10.9, \"roll\": 0.01, \"pitch\": 0.02, \"yaw\": 1.04}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 8.8}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 6,
            "path": "robodojo/ep_000839/0006_002_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 7,
            "path": "robodojo/ep_000839/0007_002_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 8,
            "path": "robodojo/ep_000839/0008_002_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": -0.2, \"y\": -0.1, \"z\": -6.8, \"roll\": 0.01, \"pitch\": 0, \"yaw\": -0.01}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: approach target (3/77). left arm large move down (-0.2,-0.1,-6.8), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 20.9, \"y\": 19.3, \"z\": 4.3, \"roll\": 0.02, \"pitch\": 0.02, \"yaw\": 1.03}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 8.8}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 9,
            "path": "robodojo/ep_000839/0009_003_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 10,
            "path": "robodojo/ep_000839/0010_003_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 11,
            "path": "robodojo/ep_000839/0011_003_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": -8.8}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: grasp (step 4/77). Target aligned; left arm hold pose, close gripper (-8.8)."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 20.9, \"y\": 19.3, \"z\": 4.1, \"roll\": 0.02, \"pitch\": 0.02, \"yaw\": 1.03}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 6.1}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 12,
            "path": "robodojo/ep_000839/0012_004_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 13,
            "path": "robodojo/ep_000839/0013_004_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 14,
            "path": "robodojo/ep_000839/0014_004_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0.5, \"y\": 0, \"z\": 7.2, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: transport and align (5/77). left arm large move forward/up (+0.5,+0.0,+7.2), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 21.4, \"y\": 19.3, \"z\": 11.1, \"roll\": 0.02, \"pitch\": 0.02, \"yaw\": 1.03}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 6.1}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 15,
            "path": "robodojo/ep_000839/0015_005_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 16,
            "path": "robodojo/ep_000839/0016_005_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 17,
            "path": "robodojo/ep_000839/0017_005_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 7.7, \"y\": -0.2, \"z\": 0.7, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: transport and align (6/77). left arm large move forward/up (+7.7,-0.2,+0.7), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 28.9, \"y\": 19.1, \"z\": 11.7, \"roll\": 0.02, \"pitch\": 0.02, \"yaw\": 1.03}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 6.1}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 18,
            "path": "robodojo/ep_000839/0018_006_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 19,
            "path": "robodojo/ep_000839/0019_006_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 20,
            "path": "robodojo/ep_000839/0020_006_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 2, \"y\": 0.2, \"z\": -0.5, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: transport and align (7/77). left arm moderate move forward/down (+2.0,+0.2,-0.5), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 30.8, \"y\": 19.3, \"z\": 11.3, \"roll\": 0.02, \"pitch\": 0.02, \"yaw\": 1.03}, \"right_arm\": {\"x\": 25.3, \"y\": -30.0, \"z\": 15.7, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.57}, \"left_gripper\": {\"width\": 6.1}, \"right_gripper\": {\"width\": 8.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 21,
            "path": "robodojo/ep_000839/0021_007_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 22,
            "path": "robodojo/ep_000839/0022_007_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 23,
            "path": "robodojo/ep_000839/0023_007_right_wrist.jpg"
          }
        ]
      }
    ],
    "truncated": true
  },
  "images": {
    "source_count": 231,
    "preview": [
      {
        "bytes": {
          "asset_ref": "assets/5f3c0d9f3e31949b5e25bf3810207858179f64c9e5a1160cc22a78caee3a6320.jpg",
          "sha256": "5f3c0d9f3e31949b5e25bf3810207858179f64c9e5a1160cc22a78caee3a6320",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[0].bytes"
        },
        "path": "robodojo/ep_000839/0000_000_head.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/b6d17a4aad6030452085e57b7a7a66996c2e032eff98855198df2cc28a815f69.jpg",
          "sha256": "b6d17a4aad6030452085e57b7a7a66996c2e032eff98855198df2cc28a815f69",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[1].bytes"
        },
        "path": "robodojo/ep_000839/0001_000_left_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/fd1ba662b3ce2426960b64c031ad8620b0e0d4e1717a064420b0ff6c917f5d7e.jpg",
          "sha256": "fd1ba662b3ce2426960b64c031ad8620b0e0d4e1717a064420b0ff6c917f5d7e",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[2].bytes"
        },
        "path": "robodojo/ep_000839/0002_000_right_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/9356ed35dff77b6394942a20726f4c1152991d06303bfc495bc945a366beb562.jpg",
          "sha256": "9356ed35dff77b6394942a20726f4c1152991d06303bfc495bc945a366beb562",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[3].bytes"
        },
        "path": "robodojo/ep_000839/0003_001_head.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/a784c72da9cb8e6ba9c504b880822064a49b8ac0e16c7d0c648b15389f751b46.jpg",
          "sha256": "a784c72da9cb8e6ba9c504b880822064a49b8ac0e16c7d0c648b15389f751b46",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[4].bytes"
        },
        "path": "robodojo/ep_000839/0004_001_left_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/24159ddbad9b40ecdb420c7456293bb4c3260109fcec4500673895c60668ee8f.jpg",
          "sha256": "24159ddbad9b40ecdb420c7456293bb4c3260109fcec4500673895c60668ee8f",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[5].bytes"
        },
        "path": "robodojo/ep_000839/0005_001_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 95976,
          "sha256": "0998f10f736cf9bfc1907261a5e4539e28e4300e759e11d08500cafcfa79bd43",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0006_002_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 73337,
          "sha256": "d803a16299344799b7f7b167db01fede717e47ad8e3ce6e369752bd4ce1e50f8",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0007_002_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 77634,
          "sha256": "133919a36e2e63953f174cc79356911d85f341e8ea971399d1f4a8025c8d171c",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0008_002_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 95770,
          "sha256": "16a120afc329d35334dbaf3def69578ab82e367a6d49cf4052319fe510b9104a",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0009_003_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 59388,
          "sha256": "496b73a469d535ec24b4c1bc7847816cbc465364b7d462ac4b29f7903c281aa3",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0010_003_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 77646,
          "sha256": "57d9345ecd13a1d25dbf0bcff80a49a63d402bfe5f5e1745ee19b84437263a82",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0011_003_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 95350,
          "sha256": "5116893fff2673a8af4f7f5dd7d3212e81c6fcfc02c73b2ff59d4083d2138534",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0012_004_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 56440,
          "sha256": "b8981aaa0ddc1ad8932671be4c0d966309c7f16ba437a5832ecac7b087192138",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0013_004_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 77731,
          "sha256": "76fd5daf68d5c34439fbc3be7664dab567e85106e6c0887df91a1b38da26a5fe",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0014_004_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 96185,
          "sha256": "edffbe19b12a314a6d679f2c95279fa53ad3a7c5c956b36ca5645125b5ab0378",
          "not_exported": true
        },
        "path": "robodojo/ep_000839/0015_005_head.jpg"
      }
    ],
    "truncated": true
  }
}
```

[本条结构化检查记录](../records/cosft_robodojo.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
