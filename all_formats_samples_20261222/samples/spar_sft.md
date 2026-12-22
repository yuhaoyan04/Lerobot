# SPAR-SFT-RoboDesk

[返回全部来源和格式目录](../README.md)

格式：`JSONL 多轮控制 · supervise 字段 + BIN 图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-SFT-RoboDesk/dialogues/chunk_0000_agibotworld-beta__dualarm3cam_agibot/dialogues.jsonl",
  "locator": "line=1",
  "bytes": 104727794,
  "mtime_ns": 1797929944011534346
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### part-0000_frames.bin:0+29756

![实际媒体](../assets/9af947e7d9277016731a47b6245d9384aa39b74374ce5e9395144b6cecc919d3.jpg)

### part-0000_frames.bin:29756+31876

![实际媒体](../assets/c0c8976c9bae3ad7ba4ca19c732d1af4f72346b3135a8e3cf64df3bac70f6f42.jpg)

### part-0000_frames.bin:61632+32874

![实际媒体](../assets/6a6ce99dc0aefdf9a54b558a6ec4715fef879fe8e920fe7cf08c38f79d0786c6.jpg)

## 实际字段与值

```json
{
  "shard": "chunk_0000_agibotworld-beta__dualarm3cam_agibot",
  "row": 0,
  "doc": 0,
  "source": "agibotworld-beta",
  "embodiment": "dualarm3cam_agibot",
  "task_type": "subtask_multiturn",
  "messages": {
    "source_count": 19,
    "preview": [
      {
        "role": "system",
        "content": "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action.\n\n## OBSERVATION\n\nThe robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:\n\n{\"<part>\": {\"<quantity>\": <value>, ...}, ...}\n\nLengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to.\n\n## ACTION\n\nThe action changes the listed quantities by these amounts:\n\n{\"<part>\": {\"<quantity>\": <change>, ...}, ...}\n\nWrite the change of every quantity; 0 leaves a quantity as it is.\n\n## EXECUTION\n\nThe action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation.\n\n## RESPONSE FORMAT\n\nEnd your response with exactly one fenced json block containing the action, and nothing after it:\n\n```json\n<action>\n```\n\n## ENVIRONMENT\n\nRobot and frame:\n- Dual-arm robot sharing one base frame (lengths in cm, angles in rad). left_arm and right_arm share the same frame, with +z pointing upward.\n- Gripper width is in cm (0 closed, 8.0 open); a positive width change opens the gripper and a negative width change closes it.\n\nCameras:\n- head: fixed overhead/head camera; +x points away from the camera (toward the top of the image), +y points toward the left of the image, and +z points upward from the workspace.\n- left_wrist: wrist camera mounted on the gripper looking toward the fingers and workspace.\n- right_wrist: wrist camera mounted on the gripper looking toward the fingers and workspace.\n\nEnding:\n- Continue issuing actions until the task is complete.\n\n\n## TASK\n\nFold the light blue shorts placed on the dark blue tablecloth."
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 31.8, \"y\": 30, \"z\": -13.9, \"roll\": -2.96, \"pitch\": 1.45, \"yaw\": 1.93}, \"right_arm\": {\"x\": 31.8, \"y\": -30.2, \"z\": -13.9, \"roll\": 2.97, \"pitch\": 1.45, \"yaw\": -1.92}, \"left_gripper\": {\"width\": 8}, \"right_gripper\": {\"width\": 8}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      },
      {
        "role": "assistant",
        "content": "<think>\nFive pairs of shorts are placed on the bed with the data side facing up and the waistband to the right, randomly spread out at least 20cm below the head's line of sight. Subtask: Grasp the lower pant leg and waistband of blue sports shorts with both hands and fold them over the upper pant leg and waistband.. Action plan: move left_arm (+x 2.1cm, -y 4.4cm, -z 7.3cm, reorient wrist); move right_arm (-y 3.2cm, -z 3.4cm, reorient wrist).\n</think>\n\n```json\n{\"left_arm\": {\"x\": 2.1, \"y\": -4.4, \"z\": -7.3, \"roll\": 1.06, \"pitch\": -0.36, \"yaw\": 1.07}, \"right_arm\": {\"x\": 0.9, \"y\": -3.2, \"z\": -3.4, \"roll\": -0.83, \"pitch\": -0.25, \"yaw\": -0.98}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "supervised_from": 8,
        "supervise_end": true
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 33.9, \"y\": 25.6, \"z\": -21.2, \"roll\": -1.9, \"pitch\": 1.09, \"yaw\": 3}, \"right_arm\": {\"x\": 32.7, \"y\": -33.4, \"z\": -17.3, \"roll\": 2.14, \"pitch\": 1.2, \"yaw\": -2.89}, \"left_gripper\": {\"width\": 8}, \"right_gripper\": {\"width\": 8}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      },
      {
        "role": "assistant",
        "content": "<think>\nAction plan: move left_arm (+x 6.3cm, -y 6.7cm, -z 6.7cm, reorient wrist); move right_arm (-y 8.1cm, -z 3.9cm, reorient wrist).\n</think>\n\n```json\n{\"left_arm\": {\"x\": 6.3, \"y\": -6.7, \"z\": -6.7, \"roll\": 0, \"pitch\": -0.55, \"yaw\": 0.13}, \"right_arm\": {\"x\": -0.8, \"y\": -8.1, \"z\": -3.9, \"roll\": -0.06, \"pitch\": -0.61, \"yaw\": -0.42}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "supervised_from": 8,
        "supervise_end": true
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 40.2, \"y\": 18.9, \"z\": -27.9, \"roll\": -1.9, \"pitch\": 0.54, \"yaw\": 3.13}, \"right_arm\": {\"x\": 31.9, \"y\": -41.5, \"z\": -21.2, \"roll\": 2.08, \"pitch\": 0.6, \"yaw\": 2.97}, \"left_gripper\": {\"width\": 8}, \"right_gripper\": {\"width\": 8}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      },
      {
        "role": "assistant",
        "content": "<think>\nAction plan: move left_arm (+x 3.1cm, -y 2.8cm, -z 2.7cm, reorient wrist); move right_arm (-y 6.3cm, -z 5.1cm, reorient wrist).\n</think>\n\n```json\n{\"left_arm\": {\"x\": 3.1, \"y\": -2.8, \"z\": -2.7, \"roll\": -0.04, \"pitch\": -0.39, \"yaw\": 0.14}, \"right_arm\": {\"x\": -0.1, \"y\": -6.3, \"z\": -5.1, \"roll\": 0.09, \"pitch\": -0.41, \"yaw\": -0.4}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "supervised_from": 8,
        "supervise_end": true
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 43.4, \"y\": 16.1, \"z\": -30.6, \"roll\": -1.94, \"pitch\": 0.15, \"yaw\": -3.01}, \"right_arm\": {\"x\": 31.8, \"y\": -47.9, \"z\": -26.3, \"roll\": 2.16, \"pitch\": 0.18, \"yaw\": 2.57}, \"left_gripper\": {\"width\": 8}, \"right_gripper\": {\"width\": 8}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      },
      {
        "role": "assistant",
        "content": "<think>\nAction plan: move left_arm (+x 4.1cm, -y 5.2cm, reorient wrist); move right_arm (+x 2.3cm, +y 1.6cm, -z 1.9cm).\n</think>\n\n```json\n{\"left_arm\": {\"x\": 4.1, \"y\": -5.2, \"z\": -0.5, \"roll\": -0.1, \"pitch\": -0.09, \"yaw\": 0.16}, \"right_arm\": {\"x\": 2.3, \"y\": 1.6, \"z\": -1.9, \"roll\": -0.01, \"pitch\": -0.12, \"yaw\": -0.01}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "supervised_from": 8,
        "supervise_end": true
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 47.5, \"y\": 10.9, \"z\": -31.1, \"roll\": -2.04, \"pitch\": 0.06, \"yaw\": -2.85}, \"right_arm\": {\"x\": 34.1, \"y\": -46.2, \"z\": -28.2, \"roll\": 2.15, \"pitch\": 0.06, \"yaw\": 2.56}, \"left_gripper\": {\"width\": 8}, \"right_gripper\": {\"width\": 8}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      },
      {
        "role": "assistant",
        "content": "<think>\nAction plan: move right_arm (+x 2.4cm, +y 2.0cm).\n</think>\n\n```json\n{\"left_arm\": {\"x\": 0.1, \"y\": -1, \"z\": 0.3, \"roll\": 0.01, \"pitch\": -0.02, \"yaw\": -0.02}, \"right_arm\": {\"x\": 2.4, \"y\": 2, \"z\": -0.4, \"roll\": -0.05, \"pitch\": 0.02, \"yaw\": 0.02}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": 0}}\n```",
        "supervised_from": 8,
        "supervise_end": true
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 47.6, \"y\": 9.9, \"z\": -30.8, \"roll\": -2.03, \"pitch\": 0.05, \"yaw\": -2.87}, \"right_arm\": {\"x\": 36.4, \"y\": -44.2, \"z\": -28.6, \"roll\": 2.11, \"pitch\": 0.08, \"yaw\": 2.58}, \"left_gripper\": {\"width\": 7.9}, \"right_gripper\": {\"width\": 7.9}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      },
      {
        "role": "assistant",
        "content": "<think>\nAction plan: close right_gripper.\n</think>\n\n```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": 0}, \"right_gripper\": {\"width\": -7.9}}\n```",
        "supervised_from": 8,
        "supervise_end": true
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 47.6, \"y\": 9.9, \"z\": -30.8, \"roll\": -2.03, \"pitch\": 0.05, \"yaw\": -2.87}, \"right_arm\": {\"x\": 36.4, \"y\": -44.2, \"z\": -28.6, \"roll\": 2.11, \"pitch\": 0.08, \"yaw\": 2.58}, \"left_gripper\": {\"width\": 7.9}, \"right_gripper\": {\"width\": 6.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      },
      {
        "role": "assistant",
        "content": "<think>\nAction plan: close left_gripper.\n</think>\n\n```json\n{\"left_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"right_arm\": {\"x\": 0, \"y\": 0, \"z\": 0, \"roll\": 0, \"pitch\": 0, \"yaw\": 0}, \"left_gripper\": {\"width\": -7.9}, \"right_gripper\": {\"width\": 0}}\n```",
        "supervised_from": 8,
        "supervise_end": true
      },
      {
        "role": "user",
        "content": "{\"left_arm\": {\"x\": 47.6, \"y\": 9.9, \"z\": -30.9, \"roll\": -2.03, \"pitch\": 0.05, \"yaw\": -2.87}, \"right_arm\": {\"x\": 36.4, \"y\": -44.2, \"z\": -28.6, \"roll\": 2.11, \"pitch\": 0.08, \"yaw\": 2.58}, \"left_gripper\": {\"width\": 6.8}, \"right_gripper\": {\"width\": 6.8}}\n\nThe current camera frames follow. End your response with one json block containing the next action.[head]<image>[left_wrist]<image>[right_wrist]<image>"
      }
    ],
    "truncated": true
  },
  "images": {
    "source_count": 27,
    "preview": [
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 0,
        "length": 29756,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 29756,
        "length": 31876,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 61632,
        "length": 32874,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 94506,
        "length": 28910,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 123416,
        "length": 27944,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 151360,
        "length": 27584,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 178944,
        "length": 27267,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 206211,
        "length": 28136,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 234347,
        "length": 26862,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 261209,
        "length": 26834,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 288043,
        "length": 28257,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 316300,
        "length": 26486,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 342786,
        "length": 26991,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 369777,
        "length": 28822,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 398599,
        "length": 26904,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      },
      {
        "bin_path": "part-0000_frames.bin",
        "offset": 425503,
        "length": 27105,
        "height": 320,
        "width": 448,
        "vit_token_num": 560,
        "image_token_num": 142,
        "is_video": false,
        "image_split": -1
      }
    ],
    "truncated": true
  }
}
```

[本条结构化检查记录](../records/spar_sft.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
