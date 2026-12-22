# SPAR-CoSFT-Sim/robotwin2_clean

[返回全部来源和格式目录](../README.md)

格式：`Parquet · JSON 字符串多轮对话 + 内嵌图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-CoSFT-Sim/data/robotwin2_clean/train-00003-of-00006.parquet",
  "locator": "row=0",
  "bytes": 473918244,
  "mtime_ns": 1797915809379414875
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.images[0].bytes

![实际媒体](../assets/c2cb1fb0e8a68a10c582d851c969ad80c58e39f079a95acbe9680f171aea9d40.jpg)

### row.images[1].bytes

![实际媒体](../assets/54519d9b885a6ee2e8d97fa46e4e0b78587918dc318128a329f9ac7c908fc511.jpg)

### row.images[2].bytes

![实际媒体](../assets/a697060c17aa297361edf35add3d89ce7ba7c80a9ae430a8f4d1a9728766eb9c.jpg)

### row.images[3].bytes

![实际媒体](../assets/2c6c73d9c4395a04fe310f028b0d5a9d663f329d8113702bbbd66312f49ba663.jpg)

### row.images[4].bytes

![实际媒体](../assets/8b7ebd55eccac4e6bf0052c65409b3de9edf171f76b719bc269718b9c33f0fd0.jpg)

### row.images[5].bytes

![实际媒体](../assets/23e88eba9db98c81a1d61c6c3f79ba6f10c7d5e8b915e7d102133f65ef1de6dc.jpg)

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
  "id": "robotwin2_clean/place_container_plate/episode_000038",
  "suite": "robotwin2_clean",
  "task": "Move the container with the medium-sized cup to the medium plate for food.",
  "embodiment": "aloha_agilex_arx5",
  "turn_n": 13,
  "image_n": 39,
  "frame_n": 153,
  "replay_success": true,
  "has_think": true,
  "masked_turns": [],
  "messages": {
    "source_count": 27,
    "preview": [
      {
        "role": "system",
        "content": "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action.\n\n## OBSERVATION\n\nThe robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:\n\n{\"<part>\": {\"<quantity>\": <value>, ...}, ...}\n\nLengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to.\n\n## ACTION\n\nThe action changes the listed quantities by these amounts:\n\n{\"<part>\": {\"<quantity>\": <change>, ...}, ...}\n\nWrite the change of every quantity; 0 leaves a quantity as it is.\n\n## EXECUTION\n\nThe action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation.\n\n## RESPONSE FORMAT\n\nEnd your response with exactly one fenced json block containing the action, and nothing after it:\n\n```json\n<action>\n```\n\n## ENVIRONMENT\n\nRobot and frame:\n- left_arm and right_arm share one frame. The origin is midway between the two arms' bases, at the height they are mounted at; +x points forward, +y to the robot's left, +z up.\n- left_arm works on the +y side, right_arm on the -y side.\n\nGripper orientation:\n- Both grippers start pointing forward (roll -1.57, pitch 0, yaw 1.57).\n- To grasp from above, first turn the gripper to point down: from the start, a roll change of +1.57 points it straight down.\n- Pointing down, yaw turns the gripper about the vertical: at yaw 1.57 its fingers sit on its left and right and pinch along y; at yaw 0 they sit in front and behind and pinch along x.\n\nCameras:\n- head: fixed above the robot, looking forward and down. Up in the image is +x (farther from the robot), left is +y.\n- left_wrist, right_wrist: one on each gripper, looking along its fingers, which show at the left and right edges of the image. With the gripper pointing straight down at yaw 1.57, up in the image is +x and left is +y.\n\nEnding:\n- The episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet.\n\nAnswer format:\n- Every action lists all four parts with every quantity; write 0 for whatever should not change. For example, this action only lowers the right gripper by 5 and closes it:\n```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": -5, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": -1}}\n```\n\n\n## TASK\n\nMove the container with the medium-sized cup to the medium plate for food.\n"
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
            "path": "robotwin2_clean/ep_001315/0000_000_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 1,
            "path": "robotwin2_clean/ep_001315/0001_000_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 2,
            "path": "robotwin2_clean/ep_001315/0002_000_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 1, \"y\": 1.3, \"z\": 1.6, \"roll\": 0.39, \"pitch\": -0.05, \"yaw\": 0.03}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Goal: Move the container with the medium-sized cup to the medium plate for food. Stage: approach target. Next: right arm moderate move forward/left/up (+1.0,+1.3,+1.6) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 27.1, \"y\": -28.7, \"z\": 17.6, \"roll\": -1.18, \"pitch\": -0.05, \"yaw\": 1.61}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 3,
            "path": "robotwin2_clean/ep_001315/0003_001_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 4,
            "path": "robotwin2_clean/ep_001315/0004_001_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 5,
            "path": "robotwin2_clean/ep_001315/0005_001_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 3.8, \"y\": 2.6, \"z\": -4.2, \"roll\": 0.75, \"pitch\": -0.01, \"yaw\": -0.02}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: approach target (2/13). right arm large move forward/left/down (+3.8,+2.6,-4.2) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 30.9, \"y\": -26.1, \"z\": 13.4, \"roll\": -0.43, \"pitch\": -0.05, \"yaw\": 1.59}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 6,
            "path": "robotwin2_clean/ep_001315/0006_002_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 7,
            "path": "robotwin2_clean/ep_001315/0007_002_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 8,
            "path": "robotwin2_clean/ep_001315/0008_002_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 3.1, \"y\": 2.4, \"z\": -3.5, \"roll\": 0.43, \"pitch\": 0.05, \"yaw\": -0.01}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: approach target (3/13). right arm large move forward/left/down (+3.1,+2.4,-3.5) and adjust roll, keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 34.0, \"y\": -23.7, \"z\": 9.9, \"roll\": 0.0, \"pitch\": 0.0, \"yaw\": 1.58}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 9,
            "path": "robotwin2_clean/ep_001315/0009_003_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 10,
            "path": "robotwin2_clean/ep_001315/0010_003_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 11,
            "path": "robotwin2_clean/ep_001315/0011_003_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0.5, \"y\": 0.2, \"z\": -7.6, \"roll\": -0.01, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: approach target (4/13). right arm large move forward/down (+0.5,+0.2,-7.6), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 34.5, \"y\": -23.4, \"z\": 2.3, \"roll\": -0.01, \"pitch\": 0.0, \"yaw\": 1.58}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 12,
            "path": "robotwin2_clean/ep_001315/0012_004_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 13,
            "path": "robotwin2_clean/ep_001315/0013_004_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 14,
            "path": "robotwin2_clean/ep_001315/0014_004_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": -0.5, \"y\": -0.1, \"z\": -1.9, \"roll\": 0.01, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: approach target (5/13). right arm moderate move back/down (-0.5,-0.1,-1.9), keep gripper open."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 34.0, \"y\": -23.5, \"z\": 0.4, \"roll\": 0.0, \"pitch\": 0.0, \"yaw\": 1.58}, \"right_gripper\": {\"width\": 9.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 15,
            "path": "robotwin2_clean/ep_001315/0015_005_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 16,
            "path": "robotwin2_clean/ep_001315/0016_005_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 17,
            "path": "robotwin2_clean/ep_001315/0017_005_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": -9}}\n```",
        "reasoning_content": "Stage: grasp (step 6/13). Target aligned; right arm hold pose, close gripper (-9.0)."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 34.0, \"y\": -23.5, \"z\": 0.4, \"roll\": 0.0, \"pitch\": 0.0, \"yaw\": 1.58}, \"right_gripper\": {\"width\": 0.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 18,
            "path": "robotwin2_clean/ep_001315/0018_006_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 19,
            "path": "robotwin2_clean/ep_001315/0019_006_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 20,
            "path": "robotwin2_clean/ep_001315/0020_006_right_wrist.jpg"
          }
        ]
      },
      {
        "role": "assistant",
        "content": "```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0.1, \"y\": 0.1, \"z\": 6.4, \"roll\": 0.02, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "reasoning_content": "Stage: transport and align (7/13). right arm large move up (+0.1,+0.1,+6.4), keep gripper closed."
      },
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "{\"left_arm\": {\"x\": 26.0, \"y\": 30.6, \"z\": 16.0, \"roll\": -1.57, \"pitch\": 0.0, \"yaw\": 1.59}, \"left_gripper\": {\"width\": 9.0}, \"right_arm\": {\"x\": 34.1, \"y\": -23.4, \"z\": 6.7, \"roll\": 0.02, \"pitch\": 0.0, \"yaw\": 1.58}, \"right_gripper\": {\"width\": 0.0}}\n\nThe current camera frames follow. End your response with one json block containing the next action."
          },
          {
            "type": "text",
            "text": "[head]"
          },
          {
            "type": "image",
            "image_index": 21,
            "path": "robotwin2_clean/ep_001315/0021_007_head.jpg"
          },
          {
            "type": "text",
            "text": "[left_wrist]"
          },
          {
            "type": "image",
            "image_index": 22,
            "path": "robotwin2_clean/ep_001315/0022_007_left_wrist.jpg"
          },
          {
            "type": "text",
            "text": "[right_wrist]"
          },
          {
            "type": "image",
            "image_index": 23,
            "path": "robotwin2_clean/ep_001315/0023_007_right_wrist.jpg"
          }
        ]
      }
    ],
    "truncated": true
  },
  "images": {
    "source_count": 39,
    "preview": [
      {
        "bytes": {
          "asset_ref": "assets/c2cb1fb0e8a68a10c582d851c969ad80c58e39f079a95acbe9680f171aea9d40.jpg",
          "sha256": "c2cb1fb0e8a68a10c582d851c969ad80c58e39f079a95acbe9680f171aea9d40",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[0].bytes"
        },
        "path": "robotwin2_clean/ep_001315/0000_000_head.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/54519d9b885a6ee2e8d97fa46e4e0b78587918dc318128a329f9ac7c908fc511.jpg",
          "sha256": "54519d9b885a6ee2e8d97fa46e4e0b78587918dc318128a329f9ac7c908fc511",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[1].bytes"
        },
        "path": "robotwin2_clean/ep_001315/0001_000_left_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/a697060c17aa297361edf35add3d89ce7ba7c80a9ae430a8f4d1a9728766eb9c.jpg",
          "sha256": "a697060c17aa297361edf35add3d89ce7ba7c80a9ae430a8f4d1a9728766eb9c",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[2].bytes"
        },
        "path": "robotwin2_clean/ep_001315/0002_000_right_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/2c6c73d9c4395a04fe310f028b0d5a9d663f329d8113702bbbd66312f49ba663.jpg",
          "sha256": "2c6c73d9c4395a04fe310f028b0d5a9d663f329d8113702bbbd66312f49ba663",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[3].bytes"
        },
        "path": "robotwin2_clean/ep_001315/0003_001_head.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/8b7ebd55eccac4e6bf0052c65409b3de9edf171f76b719bc269718b9c33f0fd0.jpg",
          "sha256": "8b7ebd55eccac4e6bf0052c65409b3de9edf171f76b719bc269718b9c33f0fd0",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[4].bytes"
        },
        "path": "robotwin2_clean/ep_001315/0004_001_left_wrist.jpg"
      },
      {
        "bytes": {
          "asset_ref": "assets/23e88eba9db98c81a1d61c6c3f79ba6f10c7d5e8b915e7d102133f65ef1de6dc.jpg",
          "sha256": "23e88eba9db98c81a1d61c6c3f79ba6f10c7d5e8b915e7d102133f65ef1de6dc",
          "size_wh": [
            640,
            480
          ],
          "label": "row.images[5].bytes"
        },
        "path": "robotwin2_clean/ep_001315/0005_001_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 15537,
          "sha256": "e8d979b40008fe737e3460e5f73fde592000e09f7529f42458ae4f2cadc72ff2",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0006_002_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 9390,
          "sha256": "2af6449b2be70f5a31effb740c78b7e32bc3194bdf69ba796c3c3ccfc7238300",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0007_002_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 19215,
          "sha256": "682abec8b435df9568e9e14a07bbd9a199ef7bd4e5e9ab902af1610a17d3be79",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0008_002_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 17467,
          "sha256": "5026b0d2648900facdbacbe826d8406f8b4769f59c33598e17e8373264b9e7db",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0009_003_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 9510,
          "sha256": "41de5234ed5650d1855982ffe3e564622176729577d93e2bf162cab1ba630912",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0010_003_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 20220,
          "sha256": "f5511cdfd06a2c1f1591b56a4c095af23eed18909d861e2f9475d36fa1f67a71",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0011_003_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 17703,
          "sha256": "b832a20f18f5fa7cd145f708382ad571fed5268e0439428769b6e8a39aa84eb6",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0012_004_head.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 9573,
          "sha256": "89345803462252fb8a0e60d29384998725025acd535d33b870b1633ccc69cbce",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0013_004_left_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 18588,
          "sha256": "e970421d1f65f8465aa5ad57b10bf385ec4ff1bd650cae59a01fbff33ad6ec13",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0014_004_right_wrist.jpg"
      },
      {
        "bytes": {
          "binary_bytes": 17690,
          "sha256": "67f6e70ac0b02d65585b9a0b294ed1e53765568ac92d0a9f72935d1c15dc0834",
          "not_exported": true
        },
        "path": "robotwin2_clean/ep_001315/0015_005_head.jpg"
      }
    ],
    "truncated": true
  }
}
```

[本条结构化检查记录](../records/cosft_robotwin2_clean.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
