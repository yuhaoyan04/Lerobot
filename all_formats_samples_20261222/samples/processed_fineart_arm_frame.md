# processed/llm_wm/fineart_arm_frame

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/fineart_arm_frame/train/train.jsonl",
  "locator": "line=1",
  "bytes": 3639279272,
  "mtime_ns": 1797298271863600351
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### ../../fineart_file_groups_7/runs/group-6/events/images/ep28020/f000255_cam_low.jpg

![实际媒体](../assets/b31ee1232144048854df852b2a7ff4cd2effdc60c376d92afc74085a3b3ee024.jpg)

### ../../fineart_file_groups_7/runs/group-6/events/images/ep28020/f000255_cam_left_wrist.jpg

![实际媒体](../assets/18f2ab8874cfca859f3ea4a7ac593cc41f01ed47c736a46b4eef98e9b65979c6.jpg)

### ../../fineart_file_groups_7/runs/group-6/events/images/ep28020/f000255_cam_right_wrist.jpg

![实际媒体](../assets/dada70e9d4eb03905395332f49967ef5900a5bdd068956a6ae4cb6066e8e2fe7.jpg)

## 实际字段与值

```json
{
  "messages": [
    {
      "role": "system",
      "content": "Use the images and state to complete the task. Reply with the next steps to execute.\n\nROBOT: Two Trossen arms, left and right, each with six joints and a parallel gripper.\n\nCOORDINATE FRAME: Use fixed right-handed world axes in cm. The right arm base is at (0, 0, 0) facing +y and the left at (0, 91.5, 0) facing -y. +z is up.\n\nWORKSPACE: The two arms face each other across a table.\n\nIMAGES (attached every turn, in this order):\n- low_camera: low external camera\n- left_camera: left wrist camera\n- right_camera: right wrist camera\n\nGRIPPER: Positions refer to the midpoint between the fingertips. Approach is the unit vector along the fingers. Finger axis is the opening direction of the left jaw. Opening is one carriage's displacement divided by its 44 mm travel.\nOpening ranges from 0 (closed) to 1 (open). 'Measured opening' is sensor feedback; 'commanded opening' is the requested setting. Use the images to check the grasp, not opening alone.\n\nACTIONS: \"steps\" is an ordered list. Each step has a command list for each arm:\n{\"left\": [...], \"right\": [...]}. The two arms act simultaneously.\nEach arm's list defines one combined motion:\n- rotate, point and home set the pose first, in the order written.\n- Moves then add up along each axis from that pose. For example, [\"move z +5\", \"move z -14\"] gives one move of -9 cm, not two separate moves.\n- The motion planner chooses the path to the target; it may not be straight.\n- The gripper opens or closes during the motion. To close after arriving, put \"gripper close\" in the next step.\nUse [\"wait\"] for an inactive arm.\n\nCommands (one string each; omit the arm name):\n  move x|y|z <cm>              move along a task axis without changing orientation.\n  rotate roll|pitch|yaw <deg>  rotate about task x|y|z respectively, through its reference point.\n  point down|forward|down45   point the fingers down (-z), forward (+x), or halfway between; set the finger axis to +y.\n  gripper open|close|<0..1>   set the opening: 0 is closed, 1 is open.\n  home                       return to the arm's initial position and orientation.\n  wait                       take no action.\nExample: [{\"left\": [\"move x +5\"], \"right\": [\"move x +5\"]},\n          {\"left\": [\"gripper close\"], \"right\": [\"gripper close\"]}]\nTo request a stop, include the string \"done\" in \"steps\".\n\nCONVERSATION: earlier messages, when present, show the previous turn (without images). Use it to track changes and past attempts. Choose the next actions from the current observation.\n\nRESPONSE FORMAT: reply with ONE JSON object and nothing else:\n{\n  \"progress\": \"<the current subtask, without a prefix>\",\n  \"steps\": [{\"left\": [\"<command>\", ...], \"right\": [\"<command>\", ...]}, ...]\n}\nIf a step is FAILED or INVALID, the remaining steps in this turn are SKIPPED. Check the next observation before continuing.\nUse \"done\" to request a stop when no further action is needed. It does not confirm success. If another observation follows, reassess the task before continuing."
    },
    {
      "role": "user",
      "content": "<image><image><image>TASK: Sort microfiber towel by color & place in baskets\n\nTURN 1.\n\nCURRENT STATE:\nLEFT grasp point = (0.0, 48.3, 0.0) cm, approach = (0.33, -0.59, -0.74), finger axis = (0.94, 0.23, 0.24), measured opening = 0.03, commanded opening = unavailable\nRIGHT grasp point = (-10.7, 35.9, 12.8) cm, approach = (-0.03, 0.92, -0.4), finger axis = (-0.98, 0.04, 0.17), measured opening = 0.00, commanded opening = unavailable\n\nIMAGES: low_camera, left_camera, right_camera.\n\nReply with the JSON object."
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Put the top blue towel into the yellow bin\",\"steps\":[{\"left\":[\"rotate roll -4.9\",\"rotate pitch -1.8\",\"move x -0.90\",\"move y -0.61\",\"move z +5.81\"],\"right\":[\"rotate roll +2.1\",\"move x -0.29\",\"move y +1.12\"]},{\"left\":[\"rotate roll -5.6\",\"rotate yaw -1.7\",\"move x -1.19\",\"move z +4.42\"],\"right\":[\"rotate roll +5.0\",\"rotate pitch -3.8\",\"rotate yaw -4.3\",\"move x +1.01\",\"move y +1.38\",\"move z +0.82\"]},{\"left\":[\"rotate roll -6.8\",\"rotate yaw -2.2\",\"move x -1.40\",\"move z +4.81\"],\"right\":[\"rotate roll +6.7\",\"rotate pitch -5.2\",\"rotate yaw -3.3\",\"move x +0.64\",\"move y +1.70\",\"move z +2.39\",\"gripper 0.129\"]},{\"left\":[\"rotate roll -3.1\",\"rotate pitch +0.2\",\"rotate yaw -1.3\",\"move x -0.96\",\"move y +0.09\",\"move z +2.04\"],\"right\":[\"rotate roll +1.3\",\"rotate pitch -7.3\",\"rotate yaw -3.8\",\"move x +0.38\",\"move y +1.93\",\"move z +1.81\",\"gripper 0.297\"]},{\"left\":[\"rotate roll -0.2\",\"rotate pitch +0.1\",\"rotate yaw -0.4\",\"move x -0.34\",\"move y +0.07\",\"move z +0.15\",\"gripper 0.022\"],\"right\":[\"rotate roll -1.2\",\"rotate pitch -12.0\",\"rotate yaw +0.2\",\"move x -1.65\",\"move y +2.85\",\"move z +1.99\",\"gripper 0.496\"]},{\"left\":[\"rotate roll -1.4\",\"move x -0.68\",\"move y -0.23\",\"move z +0.48\"],\"right\":[\"rotate roll -1.9\",\"rotate pitch -3.7\",\"rotate yaw -7.1\",\"move x +1.19\",\"move y +1.21\",\"move z -0.46\",\"gripper 0.592\"]},{\"left\":[\"rotate roll -6.8\",\"rotate pitch -1.5\",\"rotate yaw -7.3\",\"move x -3.49\",\"move y -1.16\",\"move z +3.04\"],\"right\":[\"rotate roll -2.9\",\"rotate pitch +0.6\",\"rotate yaw -5.2\",\"move x +1.29\",\"move y +0.82\",\"move z -2.87\",\"gripper 0.648\"]}]}"
    }
  ],
  "images": [
    "../../fineart_file_groups_7/runs/group-6/events/images/ep28020/f000255_cam_low.jpg",
    "../../fineart_file_groups_7/runs/group-6/events/images/ep28020/f000255_cam_left_wrist.jpg",
    "../../fineart_file_groups_7/runs/group-6/events/images/ep28020/f000255_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_fineart_arm_frame.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
