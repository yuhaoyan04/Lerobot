# processed/llm_wm/hy_umi_transitions

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/hy_umi_transitions/train/train.jsonl",
  "locator": "line=1",
  "bytes": 625533897,
  "mtime_ns": 1797515473985269228
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### ../../hy_umi_events/images/table_003/163/8193961_high.jpg

![实际媒体](../assets/b73d67cadfa185edfc3bf6db94ac7b86787fa78f11651d4708e50361815a5fe5.jpg)

### ../../hy_umi_events/images/table_003/163/8193961_left_wrist.jpg

![实际媒体](../assets/7120ee5dd028976758763cf268cedecf1f5ebd68329d83cf3d3c50761e12a0de.jpg)

### ../../hy_umi_events/images/table_003/163/8193961_right_wrist.jpg

![实际媒体](../assets/02da6d95ba99921f6546856a1ce8e57621a5a31a65a39c8a9a767c00f520e729.jpg)

## 实际字段与值

```json
{
  "messages": [
    {
      "role": "system",
      "content": "Use the images and state to complete the task. Reply with the next steps to execute.\n\nROBOT: Two handheld UMI parallel grippers, left and right.\n\nCOORDINATE FRAME: Fixed right-handed scene axes in cm. +x is forward, +y is left, +z is up.\n\nWORKSPACE: Both grippers share the same workspace.\n\nIMAGES (attached every turn, in this order):\n- overview: scene camera\n- left_camera: left wrist camera\n- right_camera: right wrist camera\n\nGRIPPER: The grasp point denotes the recorded end-effector reference point. Approach points along the fingers. Finger axis points toward the left jaw. Opening is the fraction of the 90 mm travel remaining before full closure.\nOpening ranges from 0 (closed) to 1 (open). 'Measured opening' is sensor feedback; 'commanded opening' is the requested setting. Use the images to check the grasp, not opening alone.\n\nACTIONS: \"steps\" is an ordered list. Each step has a command list for each arm:\n{\"left\": [...], \"right\": [...]}. The two arms act simultaneously.\nEach arm's list defines one combined motion:\n- rotate, point and home set the pose first, in the order written.\n- Moves then add up along each axis from that pose. For example, [\"move z +5\", \"move z -14\"] gives one move of -9 cm, not two separate moves.\n- The motion planner chooses the path to the target; it may not be straight.\n- The gripper opens or closes during the motion. To close after arriving, put \"gripper close\" in the next step.\nUse [\"wait\"] for an inactive arm.\n\nCommands (one string each; omit the arm name):\n  move x|y|z <cm>              move along a task axis without changing orientation.\n  rotate roll|pitch|yaw <deg>  rotate about task x|y|z respectively, through its reference point.\n  point down|forward|down45   point the fingers down (-z), forward (+x), or halfway between; set the finger axis to +y.\n  gripper open|close|<0..1>   set the opening: 0 is closed, 1 is open.\n  home                       return to the arm's initial position and orientation.\n  wait                       take no action.\nExample: [{\"left\": [\"move x +5\"], \"right\": [\"move x +5\"]},\n          {\"left\": [\"gripper close\"], \"right\": [\"gripper close\"]}]\nTo request a stop, include the string \"done\" in \"steps\".\n\nCONVERSATION: earlier messages, when present, show the previous turn (without images). Use it to track changes and past attempts. Choose the next actions from the current observation.\n\nRESPONSE FORMAT: reply with ONE JSON object and nothing else:\n{\n  \"progress\": \"<the current subtask, without a prefix>\",\n  \"steps\": [{\"left\": [\"<command>\", ...], \"right\": [\"<command>\", ...]}, ...]\n}\nIf a step is FAILED or INVALID, the remaining steps in this turn are SKIPPED. Check the next observation before continuing.\nUse \"done\" to request a stop when no further action is needed. It does not confirm success. If another observation follows, reassess the task before continuing."
    },
    {
      "role": "user",
      "content": "TASK: 收拾前方叉\n\nTURN 1.\n\nCURRENT STATE:\nLEFT grasp point = (31.0, 10.1, -39.2) cm, approach = (0.73, -0.63, -0.26), finger axis = (0.63, 0.77, -0.08), measured opening = 0.98, commanded opening = unavailable\nRIGHT grasp point = (29.0, -17.7, -41.8) cm, approach = (0.72, 0.59, -0.37), finger axis = (-0.64, 0.77, -0.03), measured opening = 0.14, commanded opening = unavailable"
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Adjust both grippers.\",\"steps\":[{\"left\":[\"rotate roll -2.9\",\"rotate pitch +0.7\",\"rotate yaw -4.1\",\"move x +0.3\",\"move y -3.1\",\"move z -0.2\"],\"right\":[\"rotate yaw +1.7\",\"move x -0.6\",\"move y +1.5\",\"move z -0.4\"]},{\"left\":[\"rotate roll -2.5\",\"rotate pitch +2.7\",\"rotate yaw -6.0\",\"move x -0.3\",\"move y -3.0\",\"move z -0.4\"],\"right\":[\"rotate roll +1.3\",\"rotate pitch -2.3\",\"rotate yaw +0.5\",\"move x -0.8\",\"move y +1.3\"]},{\"left\":[\"rotate pitch +2.0\",\"rotate yaw +2.0\",\"move x +0.6\",\"move y +3.3\",\"move z +0.8\",\"gripper close\"],\"right\":[\"rotate roll +1.1\",\"rotate pitch +4.8\",\"rotate yaw -0.9\",\"move x +1.2\",\"move y -1.7\",\"gripper open\"]},{\"left\":[\"rotate pitch +1.7\",\"rotate yaw -0.9\",\"move y +4.1\",\"move z +0.8\"],\"right\":[\"rotate roll -2.8\",\"rotate pitch -1.5\",\"rotate yaw -4.5\",\"move x -0.4\",\"move y -3.0\",\"move z -0.6\"]}]}",
      "loss": false
    },
    {
      "role": "user",
      "content": "<image><image><image>TASK: 收拾前方叉\n\nTURN 2.\n\nCURRENT STATE:\nLEFT grasp point = (31.6, 11.4, -38.1) cm, approach = (0.59, -0.75, -0.29), finger axis = (0.72, 0.65, -0.23), measured opening = 0.10, commanded opening = unavailable\nRIGHT grasp point = (28.5, -19.5, -42.6) cm, approach = (0.75, 0.54, -0.38), finger axis = (-0.6, 0.8, -0.03), measured opening = 0.86, commanded opening = unavailable\n\nIMAGES: overview, left_camera, right_camera.\n\nReply with the JSON object."
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Open the left gripper. 收拾前方叉\",\"steps\":[{\"left\":[\"rotate roll +4.4\",\"rotate pitch +18.4\",\"rotate yaw -4.7\",\"move x -2.3\",\"move y +9.9\",\"move z -3.5\"],\"right\":[\"rotate roll -4.4\",\"rotate pitch -1.3\",\"rotate yaw -11.0\",\"move x -3.2\",\"move y -7.8\",\"move z -4.1\"]},{\"left\":[\"rotate roll +7.3\",\"rotate pitch +6.5\",\"rotate yaw +6.1\",\"move x +3.0\",\"move z -8.2\"],\"right\":[\"rotate roll -2.1\",\"rotate pitch +0.6\",\"rotate yaw +0.5\",\"move y +0.5\",\"move z -0.6\"]},{\"left\":[\"rotate roll -5.4\",\"rotate pitch -26.0\",\"rotate yaw +21.9\",\"move x -3.8\",\"move y +2.6\",\"move z +5.5\",\"gripper open\"],\"right\":[\"rotate roll +5.3\",\"rotate pitch -1.3\",\"move x -0.4\",\"move y -1.4\",\"move z +0.4\"]},{\"left\":[\"rotate roll +0.6\",\"rotate pitch -5.7\",\"rotate yaw +5.0\",\"move x -1.4\",\"move y +2.2\",\"move z +0.9\"],\"right\":[\"rotate roll +1.3\",\"rotate pitch -1.5\",\"rotate yaw -0.7\",\"move x -0.2\",\"move y -1.7\"]}]}"
    }
  ],
  "images": [
    "../../hy_umi_events/images/table_003/163/8193961_high.jpg",
    "../../hy_umi_events/images/table_003/163/8193961_left_wrist.jpg",
    "../../hy_umi_events/images/table_003/163/8193961_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_hy_umi_transitions.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
