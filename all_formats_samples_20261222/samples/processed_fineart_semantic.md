# processed/llm_wm/fineart_semantic

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/fineart_semantic/train/train.jsonl",
  "locator": "line=1",
  "bytes": 3161502657,
  "mtime_ns": 1797090451265959109
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### ../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_high.jpg

![实际媒体](../assets/db4595f3a8bd756f7d35924f81a8409ddabddad1bc56024f6591b562b55c9c8c.jpg)

### ../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_low.jpg

![实际媒体](../assets/d473fbedede45d3cb2140f9dbdc69d6eff233daf4d448ef1d2f8eb8a87ca688d.jpg)

### ../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_left_wrist.jpg

![实际媒体](../assets/545b1e0539f2a341f9a1ec264fed35e82e22112f06a275ade6ec4a3d1a487049.jpg)

### ../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_right_wrist.jpg

![实际媒体](../assets/6a8301dff273cf684bdc7b89a56351e42945fd461bd72fd2eee66add420b5e57.jpg)

## 实际字段与值

```json
{
  "messages": [
    {
      "role": "system",
      "content": "Use the images and state to complete the task. Reply with the next steps to execute.\n\nROBOT: Two Trossen arms, left and right, each with six joints and a parallel gripper.\n\nCOORDINATE FRAME: Use fixed right-handed world axes in cm. The right arm base is at (0, 0, 0) facing +y and the left at (0, 91.5, 0) facing -y. +z is up.\n\nWORKSPACE: The two arms face each other across a table.\n\nIMAGES (attached every turn, in this order):\n- overview: high external camera\n- low_camera: low external camera\n- left_camera: left wrist camera\n- right_camera: right wrist camera\n\nGRIPPER: Positions refer to the midpoint between the fingertips. Approach is the unit vector along the fingers. Finger axis is the opening direction of the left jaw. Opening is one carriage's displacement divided by its 44 mm travel.\nOpening ranges from 0 (closed) to 1 (open). 'Measured opening' is sensor feedback; 'commanded opening' is the requested setting. Use the images to check the grasp, not opening alone.\n\nACTIONS: \"steps\" is an ordered list. Each step has a command list for each arm:\n{\"left\": [...], \"right\": [...]}. The two arms act simultaneously.\nEach arm's list defines one combined motion:\n- rotate, point and home set the pose first, in the order written.\n- Moves then add up along each axis from that pose. For example, [\"move z +5\", \"move z -14\"] gives one move of -9 cm, not two separate moves.\n- The motion planner chooses the path to the target; it may not be straight.\n- The gripper opens or closes during the motion. To close after arriving, put \"gripper close\" in the next step.\nUse [\"wait\"] for an inactive arm.\n\nCommands (one string each; omit the arm name):\n  move x|y|z <cm>              move along a task axis without changing orientation.\n  rotate roll|pitch|yaw <deg>  rotate about task x|y|z respectively, through its reference point.\n  point down|forward|down45   point the fingers down (-z), forward (+x), or halfway between; set the finger axis to +y.\n  gripper open|close|<0..1>   set the opening: 0 is closed, 1 is open.\n  home                       return to the arm's initial position and orientation.\n  wait                       take no action.\nExample: [{\"left\": [\"move x +5\"], \"right\": [\"move x +5\"]},\n          {\"left\": [\"gripper close\"], \"right\": [\"gripper close\"]}]\nTo request a stop, include the string \"done\" in \"steps\".\n\nCONVERSATION: earlier messages, when present, show the previous turn (without images). Use it to track changes and past attempts. Choose the next actions from the current observation.\n\nRESPONSE FORMAT: reply with ONE JSON object and nothing else:\n{\n  \"progress\": \"<the current subtask, without a prefix>\",\n  \"steps\": [{\"left\": [\"<command>\", ...], \"right\": [\"<command>\", ...]}, ...]\n}\nIf a step is FAILED or INVALID, the remaining steps in this turn are SKIPPED. Check the next observation before continuing.\nUse \"done\" to request a stop when no further action is needed. It does not confirm success. If another observation follows, reassess the task before continuing."
    },
    {
      "role": "user",
      "content": "<image><image><image><image>TASK: Pick & Place Kitchen Items\n\nTURN 1.\n\nCURRENT STATE:\nLEFT grasp point = (3.2, 74.8, 39.7) cm, approach = (0.28, -0.58, 0.77), finger axis = (0.79, -0.31, -0.53), measured opening = 0.01, commanded opening = unavailable\nRIGHT grasp point = (-19.3, 34.8, 37.7) cm, approach = (-0.39, 0.86, -0.33), finger axis = (-0.85, -0.2, 0.49), measured opening = 0.35, commanded opening = unavailable\n\nIMAGES: overview, low_camera, left_camera, right_camera.\n\nReply with the JSON object."
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Put the top dark brown serving spoon into the black wire basket\",\"steps\":[{\"left\":[\"rotate roll -0.2\",\"rotate pitch +1.2\",\"rotate yaw -4.7\",\"move x -1.11\",\"move y -1.89\",\"move z +2.00\"],\"right\":[\"rotate roll +0.7\",\"rotate pitch -0.5\",\"rotate yaw +1.8\",\"move x -0.86\",\"move y -0.71\",\"move z +0.27\"]},{\"left\":[\"rotate roll +1.9\",\"rotate pitch -2.0\",\"rotate yaw -1.1\",\"move x -2.01\",\"move y -4.53\",\"move z +4.16\"],\"right\":[\"rotate roll +0.3\",\"rotate pitch -0.3\",\"rotate yaw +0.3\",\"move y -0.10\",\"move z +0.11\"]},{\"left\":[\"rotate roll +5.5\",\"rotate pitch -7.9\",\"rotate yaw +3.2\",\"move x -2.13\",\"move y -4.26\",\"move z +1.45\",\"gripper 0.022\"],\"right\":[\"rotate roll +0.2\",\"rotate pitch -0.1\",\"move x +0.04\",\"move y -0.02\",\"move z +0.05\"]},{\"left\":[\"rotate roll +10.5\",\"rotate pitch -9.8\",\"move x -2.89\",\"move y -5.34\",\"move z -0.72\",\"gripper 0.061\"],\"right\":[\"rotate roll -0.1\",\"rotate yaw +0.7\",\"move x -0.35\",\"move y -0.21\",\"move z -0.02\",\"gripper 0.331\"]},{\"left\":[\"rotate roll +10.1\",\"rotate pitch -5.8\",\"rotate yaw -0.3\",\"move x -1.49\",\"move y -3.42\",\"move z -1.94\",\"gripper 0.100\"],\"right\":[\"rotate pitch +0.1\",\"rotate yaw +0.8\",\"move x -0.49\",\"move y -0.30\"]},{\"left\":[\"rotate roll +11.9\",\"rotate pitch -6.5\",\"rotate yaw +0.2\",\"move x -0.89\",\"move y -2.65\",\"move z -3.07\",\"gripper 0.145\"],\"right\":[\"rotate roll -0.3\",\"rotate pitch +0.4\",\"rotate yaw +0.8\",\"move x -0.52\",\"move y -0.33\"]},{\"left\":[\"rotate roll +11.9\",\"rotate pitch -4.6\",\"rotate yaw +1.8\",\"move x +0.19\",\"move y -1.57\",\"move z -3.57\",\"gripper 0.190\"],\"right\":[\"rotate roll -0.3\",\"rotate pitch +0.8\",\"rotate yaw +0.4\",\"move x -0.47\",\"move y -0.30\",\"move z +0.02\"]},{\"left\":[\"rotate roll +13.7\",\"rotate pitch -5.9\",\"rotate yaw +5.2\",\"move x +1.68\",\"move y -0.54\",\"move z -4.10\",\"gripper 0.235\"],\"right\":[\"rotate roll -0.6\",\"rotate pitch +1.0\",\"rotate yaw +0.5\",\"move x -0.49\",\"move y -0.33\",\"move z +0.01\",\"gripper 0.319\"]}]}"
    }
  ],
  "images": [
    "../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_high.jpg",
    "../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_low.jpg",
    "../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_left_wrist.jpg",
    "../../fineart_file_groups_7/runs/group-4/events/images/ep22473/f001800_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_fineart_semantic.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
