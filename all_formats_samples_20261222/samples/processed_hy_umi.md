# processed/llm_wm/hy_umi

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/hy_umi/train/train.jsonl",
  "locator": "line=1",
  "bytes": 717793256,
  "mtime_ns": 1797303679484673256
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### ../images/table_003/212/10614327_high.jpg

![实际媒体](../assets/4a83b373ef11c884ed7a5258792e09885606cbad2bcddc4c8eed525829849dc8.jpg)

### ../images/table_003/212/10614327_left_wrist.jpg

![实际媒体](../assets/bb5d0d8969bb483421de5a47446644c1fae1d1a2f2306d965d1d0a5233e72dde.jpg)

### ../images/table_003/212/10614327_right_wrist.jpg

![实际媒体](../assets/7c96ae97c1b247fc38c9497b74857c81f3d6a799c57cabf6e07219f208304ebf.jpg)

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
      "content": "TASK: 摊平洗衣袋\n\nTURN 1.\n\nCURRENT STATE:\nLEFT grasp point = (35.1, 21.4, -51.7) cm, approach = (0.36, -0.45, -0.81), finger axis = (0.69, 0.72, -0.09), measured opening = 1.00, commanded opening = unavailable\nRIGHT grasp point = (33.3, -26.9, -53.2) cm, approach = (0.32, 0.32, -0.89), finger axis = (-0.58, 0.81, 0.09), measured opening = 0.98, commanded opening = unavailable"
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Move the left gripper right.\",\"steps\":[{\"left\":[\"rotate roll -1.2\",\"rotate yaw -3.2\",\"move x -0.29\",\"move y -0.67\",\"move z +0.29\"],\"right\":[\"rotate roll +0.3\",\"rotate pitch +0.8\",\"rotate yaw +0.3\",\"move x +0.04\",\"move y +0.08\",\"move z -0.07\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll +0.4\",\"rotate pitch -0.9\",\"rotate yaw -0.9\",\"move x -0.07\",\"move y +0.10\",\"move z -0.23\",\"gripper 0.942\"]},{\"left\":[\"rotate roll -0.7\",\"rotate pitch +0.5\",\"rotate yaw -1.8\",\"move x -0.18\",\"move y -0.73\",\"move z -0.04\"],\"right\":[\"rotate roll -1.4\",\"rotate pitch +1.5\",\"rotate yaw +1.4\",\"move x +0.11\",\"move y -0.02\",\"move z +0.13\"]}]}",
      "loss": false
    },
    {
      "role": "user",
      "content": "<image><image><image>TASK: 摊平洗衣袋\n\nTURN 2.\n\nCURRENT STATE:\nLEFT grasp point = (34.7, 20.0, -51.4) cm, approach = (0.31, -0.51, -0.8), finger axis = (0.75, 0.65, -0.12), measured opening = 1.00, commanded opening = unavailable\nRIGHT grasp point = (33.4, -26.8, -53.3) cm, approach = (0.29, 0.31, -0.9), finger axis = (-0.59, 0.8, 0.09), measured opening = 0.94, commanded opening = unavailable\n\nIMAGES: overview, left_camera, right_camera.\n\nReply with the JSON object."
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Move the left gripper right.\",\"steps\":[{\"left\":[\"rotate roll +0.9\",\"rotate pitch -0.9\",\"rotate yaw -7.9\",\"move x -0.66\",\"move y -3.74\",\"move z -0.50\"],\"right\":[\"rotate roll +2.8\",\"rotate yaw -1.6\",\"move y +0.63\",\"move z -0.38\"]},{\"left\":[\"rotate roll -0.7\",\"rotate pitch -0.8\",\"rotate yaw -2.8\",\"move x -0.30\",\"move y -1.62\",\"move z +0.04\",\"gripper 0.980\"],\"right\":[\"rotate roll -2.8\",\"rotate pitch +0.9\",\"rotate yaw +2.5\",\"move x +0.17\",\"move y +0.21\",\"move z +0.45\"]},{\"left\":[\"rotate roll -0.4\",\"rotate yaw -5.9\",\"move x -0.28\",\"move y -3.60\",\"move z -0.28\",\"gripper 0.899\"],\"right\":[\"rotate roll +1.1\",\"rotate pitch +0.1\",\"rotate yaw -0.6\",\"move x +0.04\",\"move y +0.21\",\"move z -0.14\",\"gripper 0.915\"]},{\"left\":[\"rotate roll +0.5\",\"rotate pitch -0.1\",\"rotate yaw -2.2\",\"move x -0.31\",\"move y -1.11\",\"move z -0.20\"],\"right\":[\"rotate roll +0.1\",\"rotate pitch -0.1\",\"rotate yaw -0.7\",\"move y -0.11\",\"move z -0.01\",\"gripper 0.902\"]}]}"
    }
  ],
  "images": [
    "../images/table_003/212/10614327_high.jpg",
    "../images/table_003/212/10614327_left_wrist.jpg",
    "../images/table_003/212/10614327_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_hy_umi.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
