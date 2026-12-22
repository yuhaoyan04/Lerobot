# processed/llm_wm/fineart_transitions

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/fineart_transitions/train/train.jsonl",
  "locator": "line=1",
  "bytes": 1954866637,
  "mtime_ns": 1797515450934734338
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### ../../fineart_file_groups_7/runs/group-6/events/images/ep28553/f004130_cam_left_wrist.jpg

![实际媒体](../assets/74237ef927bc9247c4d78905989f03dd9619f635bbe0deee0203534a551f0727.jpg)

### ../../fineart_file_groups_7/runs/group-6/events/images/ep28553/f004130_cam_right_wrist.jpg

![实际媒体](../assets/62580fd38769dcab869b315b77525e8ab9fe727418ebab9feb66e21bb05fb50d.jpg)

## 实际字段与值

```json
{
  "messages": [
    {
      "role": "system",
      "content": "Use the images and state to complete the task. Reply with the next steps to execute.\n\nROBOT: Two Trossen arms, left and right, each with six joints and a parallel gripper.\n\nCOORDINATE FRAME: Use fixed right-handed world axes in cm. The right arm base is at (0, 0, 0) facing +y and the left at (0, 91.5, 0) facing -y. +z is up.\n\nWORKSPACE: The two arms face each other across a table.\n\nIMAGES (attached every turn, in this order):\n- left_camera: left wrist camera\n- right_camera: right wrist camera\n\nGRIPPER: Positions refer to the midpoint between the fingertips. Approach is the unit vector along the fingers. Finger axis is the opening direction of the left jaw. Opening is one carriage's displacement divided by its 44 mm travel.\nOpening ranges from 0 (closed) to 1 (open). 'Measured opening' is sensor feedback; 'commanded opening' is the requested setting. Use the images to check the grasp, not opening alone.\n\nACTIONS: \"steps\" is an ordered list. Each step has a command list for each arm:\n{\"left\": [...], \"right\": [...]}. The two arms act simultaneously.\nEach arm's list defines one combined motion:\n- rotate, point and home set the pose first, in the order written.\n- Moves then add up along each axis from that pose. For example, [\"move z +5\", \"move z -14\"] gives one move of -9 cm, not two separate moves.\n- The motion planner chooses the path to the target; it may not be straight.\n- The gripper opens or closes during the motion. To close after arriving, put \"gripper close\" in the next step.\nUse [\"wait\"] for an inactive arm.\n\nCommands (one string each; omit the arm name):\n  move x|y|z <cm>              move along a task axis without changing orientation.\n  rotate roll|pitch|yaw <deg>  rotate about task x|y|z respectively, through its reference point.\n  point down|forward|down45   point the fingers down (-z), forward (+x), or halfway between; set the finger axis to +y.\n  gripper open|close|<0..1>   set the opening: 0 is closed, 1 is open.\n  home                       return to the arm's initial position and orientation.\n  wait                       take no action.\nExample: [{\"left\": [\"move x +5\"], \"right\": [\"move x +5\"]},\n          {\"left\": [\"gripper close\"], \"right\": [\"gripper close\"]}]\nTo request a stop, include the string \"done\" in \"steps\".\n\nCONVERSATION: earlier messages, when present, show the previous turn (without images). Use it to track changes and past attempts. Choose the next actions from the current observation.\n\nRESPONSE FORMAT: reply with ONE JSON object and nothing else:\n{\n  \"progress\": \"<the current subtask, without a prefix>\",\n  \"steps\": [{\"left\": [\"<command>\", ...], \"right\": [\"<command>\", ...]}, ...]\n}\nIf a step is FAILED or INVALID, the remaining steps in this turn are SKIPPED. Check the next observation before continuing.\nUse \"done\" to request a stop when no further action is needed. It does not confirm success. If another observation follows, reassess the task before continuing."
    },
    {
      "role": "user",
      "content": "TASK: Pick & Place Toothbrushes\n\nTURN 1.\n\nCURRENT STATE:\nLEFT grasp point = (25.6, 68.3, 0.8) cm, approach = (0.38, -0.12, -0.92), finger axis = (0.83, 0.49, 0.27), measured opening = 0.28, commanded opening = unavailable\nRIGHT grasp point = (12.0, 45.6, 27.7) cm, approach = (0.24, 0.93, 0.28), finger axis = (-0.97, 0.22, 0.1), measured opening = 0.37, commanded opening = unavailable"
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Close the left gripper.\",\"steps\":[{\"left\":[\"rotate roll +7.5\",\"rotate pitch +2.9\",\"rotate yaw -4.7\",\"move x +0.9\",\"move y +0.7\",\"move z -3.0\"],\"right\":[\"rotate roll -1.2\",\"move y +0.1\",\"move z -0.5\"]},{\"left\":[\"rotate roll -1.9\",\"rotate yaw +5.3\",\"move z -0.2\",\"gripper close\"],\"right\":[\"rotate roll -1.6\",\"move y +0.2\",\"move z -0.7\"]},{\"left\":[\"rotate roll -1.1\",\"rotate pitch +3.1\",\"rotate yaw +2.8\",\"move x -2.5\",\"move y +0.5\",\"move z +1.9\"],\"right\":[\"wait\"]}]}",
      "loss": false
    },
    {
      "role": "user",
      "content": "<image><image>TASK: Pick & Place Toothbrushes\n\nTURN 2.\n\nCURRENT STATE:\nLEFT grasp point = (24.1, 69.5, -0.7) cm, approach = (0.28, -0.04, -0.96), finger axis = (0.83, 0.52, 0.22), measured opening = 0.01, commanded opening = unavailable\nRIGHT grasp point = (12.1, 46.0, 26.0) cm, approach = (0.25, 0.95, 0.21), finger axis = (-0.97, 0.23, 0.11), measured opening = 0.36, commanded opening = unavailable\n\nIMAGES: left_camera, right_camera.\n\nReply with the JSON object."
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Close the right gripper. Put the green toothbrush into the white bin\",\"steps\":[{\"left\":[\"rotate roll -47.9\",\"rotate pitch -17.1\",\"rotate yaw -16.3\",\"move x -10.9\",\"move y -16.1\",\"move z +21.3\"],\"right\":[\"rotate roll +1.7\",\"rotate pitch -0.8\",\"rotate yaw +4.1\",\"move x -2.5\",\"move y +1.9\",\"move z +2.7\"]},{\"left\":[\"rotate roll -13.6\",\"rotate pitch -8.5\",\"rotate yaw -8.5\",\"move x -6.0\",\"move y -4.3\",\"move z +6.2\"],\"right\":[\"rotate roll +4.6\",\"rotate pitch -3.7\",\"rotate yaw +4.3\",\"move x -2.6\",\"move y +1.1\",\"move z +4.4\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll -0.8\",\"rotate pitch -4.4\",\"move x -1.6\",\"move y +0.6\",\"move z +0.4\",\"gripper close\"]},{\"left\":[\"rotate roll +3.9\",\"rotate pitch +1.2\",\"rotate yaw +2.4\",\"move x +0.2\",\"move y +1.0\",\"move z -1.3\"],\"right\":[\"rotate roll -3.6\",\"rotate yaw -1.0\",\"move x +1.2\",\"move y +0.3\",\"move z -1.5\"]}]}"
    }
  ],
  "images": [
    "../../fineart_file_groups_7/runs/group-6/events/images/ep28553/f004130_cam_left_wrist.jpg",
    "../../fineart_file_groups_7/runs/group-6/events/images/ep28553/f004130_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_fineart_transitions.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
