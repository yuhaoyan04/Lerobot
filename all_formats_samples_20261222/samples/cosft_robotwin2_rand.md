# SPAR-CoSFT-Sim/robotwin2_rand

[返回全部来源和格式目录](../README.md)

格式：`Parquet · JSON 字符串多轮对话 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-CoSFT-Sim/data/robotwin2_rand/train-00017-of-00030.parquet",
  "locator": "row=0",
  "bytes": 476817410,
  "mtime_ns": 1797916545807727235
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/8f3849e526761a1568e474832de363da51e7e9552ddaf562bfddcf0546ed1351.jpg)

### row.images[1].bytes

![实际媒体](../assets/f55d874cfd574a17ce1bb7c1ebd846efeab0c4a3347496bcfcfdba5bd7ffa721.jpg)

### row.images[2].bytes

![实际媒体](../assets/6e4aa96f662f564ac6c6924a76f2ee685cc406ae2107c360edac7c11153ae6ea.jpg)

### row.images[3].bytes

![实际媒体](../assets/19ef58bb706484ba35f29f6daa6a888c82349a1c49f6a642d90a4cddd3701c76.jpg)

### row.images[4].bytes

![实际媒体](../assets/a3333c7f249aab298bbab21f98792d7b1d6b97a03441fd84c266a17bbaeac6ac.jpg)

### row.images[5].bytes

![实际媒体](../assets/24a2570585aa684f993dc173a93d54747c77ad0c907c09f6f672bbcb1151bbc0.jpg)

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
  "id": "robotwin2_rand/place_dual_shoes/episode_000399",
  "suite": "robotwin2_rand",
  "task": "Pick up two the white shoe with curved top, tips left, and set them in the Nike-branded orange shoe-box.",
  "embodiment": "aloha_agilex_arx5",
  "turn_n": 26,
  "image_n": 78,
  "frame_n": 219,
  "replay_success": true,
  "has_think": true,
  "masked_turns": [],
  "messages": {
    "source_count": 53,
    "preview": [
      {
        "role": "system",
        "content": "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action.\n\n## OBSERVATION\n\nThe robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:\n\n{\"<part>\": {\"<quantity>\": <value>, ...}, ...}\n\nLengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to.\n\n## ACTION\n\nThe action changes the listed quantities by these amounts:\n\n{\"<part>\": {\"<quantity>\": <change>, ...}, ...}\n\nWrite the change of every quantity; 0 leaves a quantity as it is.\n\n## EXECUTION\n\nThe action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation.\n\n## RESPONSE FORMAT\n\nEnd your response with exactly one fenced json block containing the action, and nothing after it:\n\n```json\n<action>\n```\n\n## ENVIRONMENT\n\nRobot and frame:\n- left_arm and right_arm share one frame. The origin is midway between the two arms' bases, at the height they are mounted at; +x points forward, +y to the robot's left, +z up.\n- left_arm works on the +y side, right_arm on the -y side.\n\nGripper orientation:\n- Both grippers start pointing forward (roll -1.57, pitch 0, yaw 1.57).\n- To grasp from above, first turn the gripper to point down: from the start, a roll change of +1.57 points it straight down.\n- Pointing down, yaw turns the gripper about the vertical: at yaw 1.57 its fingers sit on its left and right and pinch along y; at yaw 0 they sit in front and behind and pinch along x.\n\nCameras:\n- head: fixed above the robot, looking forward and down. Up in the image is +x (farther from the robot), left is +y.\n- left_wrist, right_wrist: one on each gripper, looking along its fingers, which show at the left and right edges of the image. With the gripper pointing straight down at yaw 1.57, up in the image is +x and left is +y.\n\nEnding:\n- The episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet.\n\nAnswer format:\n- Every action lists all four parts with every quantity; write 0 for whatever should not change. For example, this action only lowers the right gripper by 5 and closes it:\n```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": -5, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": -1}}\n```\n\n\n## TASK\n\nPick up two the white shoe with curved top, tips left, and set them in the Nike-branded orange shoe-box.\n"
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 26.1, \"y\": -30.0, \"z\": 15.9, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.58}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 0,
            "path": "robotwin2_rand/ep_004263/0000_000_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 1,
            "path": "robotwin2_rand/ep_004263/0001_000_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 2,
            "path": "robotwin2_rand/ep_004263/0002_000_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 1, \"y\": -0.3, \"z\": 2.6, \"roll\": 0.17, \"pitch\": 0.17, \"yaw\": 0.02}, \"right_arm\": {\"x\": 0.8, \"y\": 1.1, \"z\": 1.1, \"roll\": 0.2, \"pitch\": -0.1, \"yaw\": 0.02}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Goal: Pick up two the white shoe with curved top, tips left, and set them in the Nike-branded orange shoe-box. Stage: approach target. Next: left arm moderate move forward/up (+1.0,-0.3,+2.6) and adjust roll/pitch, keep gripper open; right arm moderate move forward/left/up (+0.8,+1.1,+1.1) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 27.0, \"y\": 30.3, \"z\": 18.6, \"roll\": -1.4, \"pitch\": 0.17, \"yaw\": 1.61}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 27.0, \"y\": -28.9, \"z\": 17.0, \"roll\": -1.37, \"pitch\": -0.1, \"yaw\": 1.6}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 3,
            "path": "robotwin2_rand/ep_004263/0003_001_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 4,
            "path": "robotwin2_rand/ep_004263/0004_001_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 5,
            "path": "robotwin2_rand/ep_004263/0005_001_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 3.2, \"y\": -0.1, \"z\": -0.6, \"roll\": 0.3, \"pitch\": 0.15, \"yaw\": 0.13}, \"right_arm\": {\"x\": 2.2, \"y\": 1.3, \"z\": -2, \"roll\": 0.32, \"pitch\": -0.09, \"yaw\": -0.04}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 2/26: left arm moderate move forward/down (+3.2,-0.1,-0.6) and adjust roll/pitch/yaw, keep gripper open; right arm moderate move forward/left/down (+2.2,+1.3,-2.0) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 30.2, \"y\": 30.1, \"z\": 18.0, \"roll\": -1.1, \"pitch\": 0.32, \"yaw\": 1.74}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 29.2, \"y\": -27.6, \"z\": 15.0, \"roll\": -1.05, \"pitch\": -0.18, \"yaw\": 1.56}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 6,
            "path": "robotwin2_rand/ep_004263/0006_002_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 7,
            "path": "robotwin2_rand/ep_004263/0007_002_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 8,
            "path": "robotwin2_rand/ep_004263/0008_002_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 4.6, \"y\": -0.4, \"z\": -4.8, \"roll\": 0.42, \"pitch\": 0.04, \"yaw\": 0.26}, \"right_arm\": {\"x\": 2.4, \"y\": 1.7, \"z\": -5.4, \"roll\": 0.42, \"pitch\": -0.03, \"yaw\": -0.11}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 3/26: left arm large move forward/right/down (+4.6,-0.4,-4.8) and adjust roll/yaw, keep gripper open; right arm large move forward/left/down (+2.4,+1.7,-5.4) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 34.8, \"y\": 29.7, \"z\": 13.2, \"roll\": -0.68, \"pitch\": 0.36, \"yaw\": 2.0}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 31.6, \"y\": -25.9, \"z\": 9.6, \"roll\": -0.63, \"pitch\": -0.21, \"yaw\": 1.45}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 9,
            "path": "robotwin2_rand/ep_004263/0009_003_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 10,
            "path": "robotwin2_rand/ep_004263/0010_003_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 11,
            "path": "robotwin2_rand/ep_004263/0011_003_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 3.7, \"y\": -0.6, \"z\": -6.7, \"roll\": 0.34, \"pitch\": -0.11, \"yaw\": 0.26}, \"right_arm\": {\"x\": 1.4, \"y\": 1.8, \"z\": -5.6, \"roll\": 0.35, \"pitch\": 0.05, \"yaw\": -0.12}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 4/26: left arm large move forward/right/down (+3.7,-0.6,-6.7) and adjust roll/yaw, keep gripper open; right arm large move forward/left/down (+1.4,+1.8,-5.6) and adjust roll/yaw, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 38.4, \"y\": 29.2, \"z\": 6.4, \"roll\": -0.34, \"pitch\": 0.25, \"yaw\": 2.26}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 33.0, \"y\": -24.2, \"z\": 3.9, \"roll\": -0.28, \"pitch\": -0.16, \"yaw\": 1.33}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 12,
            "path": "robotwin2_rand/ep_004263/0012_004_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 13,
            "path": "robotwin2_rand/ep_004263/0013_004_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 14,
            "path": "robotwin2_rand/ep_004263/0014_004_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 3.3, \"y\": -0.7, \"z\": -7.8, \"roll\": 0.21, \"pitch\": -0.18, \"yaw\": 0.24}, \"right_arm\": {\"x\": 1.5, \"y\": 2.1, \"z\": -6.1, \"roll\": 0.29, \"pitch\": 0.11, \"yaw\": -0.1}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 5/26: left arm large move forward/right/down (+3.3,-0.7,-7.8) and adjust roll/pitch/yaw, keep gripper open; right arm large move forward/left/down (+1.5,+2.1,-6.1) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 41.7, \"y\": 28.5, \"z\": -1.3, \"roll\": -0.13, \"pitch\": 0.07, \"yaw\": 2.5}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 34.4, \"y\": -22.0, \"z\": -2.1, \"roll\": 0.01, \"pitch\": -0.05, \"yaw\": 1.23}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 15,
            "path": "robotwin2_rand/ep_004263/0015_005_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 16,
            "path": "robotwin2_rand/ep_004263/0016_005_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 17,
            "path": "robotwin2_rand/ep_004263/0017_005_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 1.6, \"y\": 0.1, \"z\": -7.6, \"roll\": 0.04, \"pitch\": -0.06, \"yaw\": 0.07}, \"right_arm\": {\"x\": 0.6, \"y\": 1, \"z\": -7, \"roll\": 0.07, \"pitch\": 0.04, \"yaw\": -0.03}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 6/26: left arm large move forward/down (+1.6,+0.1,-7.6), keep gripper open; right arm large move forward/left/down (+0.6,+1.0,-7.0), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 43.3, \"y\": 28.5, \"z\": -8.9, \"roll\": -0.09, \"pitch\": 0.01, \"yaw\": 2.57}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 35.0, \"y\": -21.0, \"z\": -9.1, \"roll\": 0.08, \"pitch\": -0.01, \"yaw\": 1.2}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 18,
            "path": "robotwin2_rand/ep_004263/0018_006_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 19,
            "path": "robotwin2_rand/ep_004263/0019_006_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 20,
            "path": "robotwin2_rand/ep_004263/0020_006_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": -0.1, \"y\": 0.4, \"z\": -5.3, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": -0.9, \"y\": 0.1, \"z\": -5.1, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Continuing approach target at step 7/26: left arm large move left/down (-0.1,+0.4,-5.3), keep gripper open; right arm large move back/down (-0.9,+0.1,-5.1), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 43.2, \"y\": 28.9, \"z\": -14.2, \"roll\": -0.09, \"pitch\": 0.0, \"yaw\": 2.57}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 34.2, \"y\": -20.9, \"z\": -14.2, \"roll\": 0.09, \"pitch\": 0.0, \"yaw\": 1.2}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 21,
            "path": "robotwin2_rand/ep_004263/0021_007_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 22,
            "path": "robotwin2_rand/ep_004263/0022_007_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 23,
            "path": "robotwin2_rand/ep_004263/0023_007_right_wrist.jpg"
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
          "asset_ref": "assets/8f3849e526761a1568e474832de363da51e7e9552ddaf562bfddcf0546ed1351.jpg",
          "sha256": "8f3849e526761a1568e474832de363da51e7e9552ddaf562bfddcf0546ed1351",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[0].bytes"
        },
        "path": "robotwin2_rand/ep_004263/0000_000_head.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/f55d874cfd574a17ce1bb7c1ebd846efeab0c4a3347496bcfcfdba5bd7ffa721.jpg",
          "sha256": "f55d874cfd574a17ce1bb7c1ebd846efeab0c4a3347496bcfcfdba5bd7ffa721",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[1].bytes"
        },
        "path": "robotwin2_rand/ep_004263/0001_000_left_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/6e4aa96f662f564ac6c6924a76f2ee685cc406ae2107c360edac7c11153ae6ea.jpg",
          "sha256": "6e4aa96f662f564ac6c6924a76f2ee685cc406ae2107c360edac7c11153ae6ea",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[2].bytes"
        },
        "path": "robotwin2_rand/ep_004263/0002_000_right_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/19ef58bb706484ba35f29f6daa6a888c82349a1c49f6a642d90a4cddd3701c76.jpg",
          "sha256": "19ef58bb706484ba35f29f6daa6a888c82349a1c49f6a642d90a4cddd3701c76",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[3].bytes"
        },
        "path": "robotwin2_rand/ep_004263/0003_001_head.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/a3333c7f249aab298bbab21f98792d7b1d6b97a03441fd84c266a17bbaeac6ac.jpg",
          "sha256": "a3333c7f249aab298bbab21f98792d7b1d6b97a03441fd84c266a17bbaeac6ac",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[4].bytes"
        },
        "path": "robotwin2_rand/ep_004263/0004_001_left_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/24a2570585aa684f993dc173a93d54747c77ad0c907c09f6f672bbcb1151bbc0.jpg",
          "sha256": "24a2570585aa684f993dc173a93d54747c77ad0c907c09f6f672bbcb1151bbc0",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[5].bytes"
        },
        "path": "robotwin2_rand/ep_004263/0005_001_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 48757,
          "sha256": "1b00e66b6a19a4f334d266ddd379ae387934f1cd9db3092be573c211db7d3e6c",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0006_002_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 42130,
          "sha256": "1021f3ea32a69ffdb3a5191946f955dbfe9662d21ff107defd681e51e9994de3",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0007_002_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 43687,
          "sha256": "94929552c969fd4ae95a1541fbeea4fbf4ca1532126aa1da16d0c187d2b0e652",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0008_002_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 48116,
          "sha256": "4e176fe83c6167575187748eadadc96cd5e1f900a0c0fce26e10ef85de55db17",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0009_003_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 45479,
          "sha256": "1b7974d0a8a349b60c66b3cf1d46d3e1e9b5a790f162583d527589171c0b6023",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0010_003_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 39921,
          "sha256": "04909c2db243c98534848a5993e656af7d8654f1ee9dd7b435276428d7ec8b64",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0011_003_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 47770,
          "sha256": "b90a462253ee45200f7ced2b414934daadbd987f9385a3cf734acbc32cf905ff",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0012_004_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 39517,
          "sha256": "4f80c4f44d10a9950a342e56fac81c442d8cc0e94a0adcdd1102e6b7d3b7518c",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0013_004_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 36222,
          "sha256": "8f400f5d3d7b5c3fac47f93f9a7c8be69dd69eb5f454b7071f151fb204242d86",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0014_004_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 46583,
          "sha256": "185d445c8a531462ebada05ea8742e2fe915030cf27ec046bc2d0294ee777c4e",
          "not_exported": true
        },
        "path": "robotwin2_rand/ep_004263/0015_005_head.jpg"
      }
    ],
    "truncated": true
  }
}
```

[本条结构化检查记录](../records/cosft_robotwin2_rand.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
