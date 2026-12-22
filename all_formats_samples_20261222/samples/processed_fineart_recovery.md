# processed/llm_wm/fineart_recovery

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/fineart_recovery/train/train.jsonl",
  "locator": "line=1",
  "bytes": 3637511230,
  "mtime_ns": 1797225278920588785
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### ../../fineart_file_groups_7/runs/group-5/events/images/ep29026/f002043_cam_left_wrist.jpg

![实际媒体](../assets/ae433282719d2f22feba8900dc328dc6d22b6a553561310c56f8dc796fff10f3.jpg)

### ../../fineart_file_groups_7/runs/group-5/events/images/ep29026/f002043_cam_right_wrist.jpg

![实际媒体](../assets/f6a62f5b06f15bb66c696dc207118611c2a62415759d6a4f5cfa0330cdc15f12.jpg)

## 实际字段与值

```json
{
  "messages": [
    {
      "role": "system",
      "content": "Use the images and state to complete the task. Reply with the next steps to execute.\n\nROBOT: Two Trossen arms, left and right, each with six joints and a parallel gripper.\n\nCOORDINATE FRAME: Use fixed right-handed world axes in cm. The right arm base is at (50, -45.75, 75) facing +y and the left at (50, 45.75, 75) facing -y. +z is up.\n\nWORKSPACE: The two arms face each other across a table.\n\nIMAGES (attached every turn, in this order):\n- left_camera: left wrist camera\n- right_camera: right wrist camera\n\nGRIPPER: Positions refer to the midpoint between the fingertips. Approach is the unit vector along the fingers. Finger axis is the opening direction of the left jaw. Opening is one carriage's displacement divided by its 44 mm travel.\nOpening ranges from 0 (closed) to 1 (open). 'Measured opening' is sensor feedback; 'commanded opening' is the requested setting. Use the images to check the grasp, not opening alone.\n\nACTIONS: \"steps\" is an ordered list. Each step has a command list for each arm:\n{\"left\": [...], \"right\": [...]}. The two arms act simultaneously.\nEach arm's list defines one combined motion:\n- rotate, point and home set the pose first, in the order written.\n- Moves then add up along each axis from that pose. For example, [\"move z +5\", \"move z -14\"] gives one move of -9 cm, not two separate moves.\n- The motion planner chooses the path to the target; it may not be straight.\n- The gripper opens or closes during the motion. To close after arriving, put \"gripper close\" in the next step.\nUse [\"wait\"] for an inactive arm.\n\nCommands (one string each; omit the arm name):\n  move x|y|z <cm>              move along a task axis without changing orientation.\n  rotate roll|pitch|yaw <deg>  rotate about task x|y|z respectively, through its reference point.\n  point down|forward|down45   point the fingers down (-z), forward (+x), or halfway between; set the finger axis to +y.\n  gripper open|close|<0..1>   set the opening: 0 is closed, 1 is open.\n  home                       return to the arm's initial position and orientation.\n  wait                       take no action.\nExample: [{\"left\": [\"move x +5\"], \"right\": [\"move x +5\"]},\n          {\"left\": [\"gripper close\"], \"right\": [\"gripper close\"]}]\nTo request a stop, include the string \"done\" in \"steps\".\n\nCONVERSATION: earlier messages, when present, show the previous turn (without images). Use it to track changes and past attempts. Choose the next actions from the current observation.\n\nRESPONSE FORMAT: reply with ONE JSON object and nothing else:\n{\n  \"progress\": \"<the current subtask, without a prefix>\",\n  \"steps\": [{\"left\": [\"<command>\", ...], \"right\": [\"<command>\", ...]}, ...]\n}\nIf a step is FAILED or INVALID, the remaining steps in this turn are SKIPPED. Check the next observation before continuing.\nUse \"done\" to request a stop when no further action is needed. It does not confirm success. If another observation follows, reassess the task before continuing."
    },
    {
      "role": "user",
      "content": "TASK: Stack baskets on shelf by color\n\nTURN 1.\n\nCURRENT STATE:\nLEFT grasp point = (55.0, 9.8, 93.6) cm, approach = (0.38, -0.66, -0.65), finger axis = (0.92, 0.35, 0.19), measured opening = 0.36, commanded opening = unavailable\nRIGHT grasp point = (62.4, -29.4, 84.5) cm, approach = (0.04, 0.22, -0.97), finger axis = (-0.81, 0.58, 0.1), measured opening = 0.00, commanded opening = unavailable"
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Stack the bottom black bin on top of the top black bins\",\"steps\":[{\"left\":[\"wait\"],\"right\":[\"rotate yaw +1.8\",\"move x +0.22\",\"move y +1.45\",\"move z -0.57\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll -2.5\",\"move x -0.21\",\"move z -0.80\"]},{\"left\":[\"move y +0.27\",\"move z -0.25\"],\"right\":[\"rotate yaw +5.4\",\"move x -1.77\",\"move y +1.22\",\"move z -0.45\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll -1.5\",\"rotate pitch -3.4\",\"rotate yaw +6.9\",\"move x -1.32\",\"move y +1.30\",\"move z +0.05\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll -0.1\",\"rotate pitch -0.2\",\"rotate yaw +0.5\",\"move x -0.19\",\"move y +0.11\",\"gripper 0.040\"]},{\"left\":[\"rotate roll +0.8\",\"rotate pitch -0.1\",\"move x +0.03\",\"move y -0.02\",\"move z +0.02\"],\"right\":[\"rotate roll -0.8\",\"rotate pitch -3.0\",\"rotate yaw -1.1\",\"move x +0.96\",\"move y -0.24\",\"move z +0.05\",\"gripper 0.197\"]}]}",
      "loss": false
    },
    {
      "role": "user",
      "content": "<image><image>TASK: Stack baskets on shelf by color\n\nTURN 2.\n\nRESULT OF YOUR LAST TURN:\n- step 1: right [\"rotate yaw +1.8\", \"move x +0.22\", \"move y +1.45\", \"move z -0.57\"]: ok\n- step 2: right [\"rotate roll -2.5\", \"move x -0.21\", \"move z -0.8\"]: ok\n- step 3: left [\"move y +0.27\", \"move z -0.25\"]: ok\n- step 3: right [\"rotate yaw +5.4\", \"move x -1.77\", \"move y +1.22\", \"move z -0.45\"]: ok\n- step 4: right [\"rotate roll -1.5\", \"rotate pitch -3.4\", \"rotate yaw +6.9\", \"move x -1.32\", \"move y +1.3\", \"move z +0.05\"]: ok\n- step 5: right [\"rotate roll -0.1\", \"rotate pitch -0.2\", \"rotate yaw +0.5\", \"move x -0.19\", \"move y +0.11\", \"gripper 0.04\"]: ok\n- step 6: left [\"rotate roll +0.8\", \"rotate pitch -0.1\", \"move x +0.03\", \"move y -0.02\", \"move z +0.02\"]: ok\n- step 6: right [\"rotate roll -0.8\", \"rotate pitch -3.0\", \"rotate yaw -1.1\", \"move x +0.96\", \"move y -0.24\", \"move z +0.05\", \"gripper 0.20\"]: ok\n\nCURRENT STATE:\nLEFT grasp point = (55.1, 10.0, 93.4) cm, approach = (0.39, -0.65, -0.66), finger axis = (0.92, 0.35, 0.19), measured opening = 0.36, commanded opening = unavailable\nRIGHT grasp point = (60.0, -25.6, 82.8) cm, approach = (0.11, 0.15, -0.98), finger axis = (-0.93, 0.37, -0.05), measured opening = 0.20, commanded opening = 0.20\n\nIMAGES: left_camera, right_camera.\n\nReply with the JSON object."
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Adjust the stacked bins\",\"steps\":[{\"left\":[\"wait\"],\"right\":[\"rotate roll -0.5\",\"rotate pitch -1.1\",\"rotate yaw -0.9\",\"move x +0.39\",\"move y -0.21\",\"move z +0.02\",\"gripper 0.257\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll +3.3\",\"rotate pitch +8.5\",\"rotate yaw -5.3\",\"move x -3.20\",\"move y +1.42\",\"move z +0.01\",\"gripper 0.269\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll +4.0\",\"rotate yaw +1.2\",\"move x -2.48\",\"move y +2.46\",\"move z +0.40\"]},{\"left\":[\"rotate pitch +5.8\",\"rotate yaw -5.4\",\"move x -2.43\",\"move y -0.53\",\"move z -1.00\"],\"right\":[\"rotate roll +10.2\",\"rotate pitch +1.7\",\"rotate yaw +3.9\",\"move x -4.77\",\"move y +4.84\",\"move z +1.57\"]},{\"left\":[\"rotate yaw +1.2\",\"move z -1.07\"],\"right\":[\"rotate roll +3.6\",\"move x -1.83\",\"move y +1.48\",\"move z +0.71\"]},{\"left\":[\"rotate roll -3.5\",\"move y -0.84\",\"move z -0.37\"],\"right\":[\"rotate roll -4.9\",\"move x -1.61\",\"move z -2.50\"]},{\"left\":[\"rotate roll +2.0\",\"rotate pitch -1.0\",\"rotate yaw -1.4\",\"move x +0.09\",\"move y -1.11\",\"move z -1.81\"],\"right\":[\"rotate roll -8.0\",\"rotate pitch -2.2\",\"rotate yaw -1.9\",\"move x +0.64\",\"move y -0.74\",\"move z -3.90\"]}]}"
    }
  ],
  "images": [
    "../../fineart_file_groups_7/runs/group-5/events/images/ep29026/f002043_cam_left_wrist.jpg",
    "../../fineart_file_groups_7/runs/group-5/events/images/ep29026/f002043_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_fineart_recovery.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
