# processed/llm_wm/bimanual_causal_v2

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/bimanual_causal_v2/train/sft_action_free_cot.jsonl",
  "locator": "line=1",
  "bytes": 11960663,
  "mtime_ns": 1797073469648737125
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### frames/handover_reorient_s0042/t0_cam_high.jpg

![实际媒体](../assets/e7a80a374ebe6a1cb93c1a086f8a9735dd6d8c5cb124e496db6edd8e1e839035.jpg)

### frames/handover_reorient_s0042/t0_cam_low.jpg

![实际媒体](../assets/c51102478ef086af1d6f5bd6c5da3b28f1758d530db2e7fd1c42e9605824d394.jpg)

### frames/handover_reorient_s0042/t0_cam_left_wrist.jpg

![实际媒体](../assets/f3dd975f7ca8d6f7f6fbe9ad554f090f0a66942838a1a8f3b6f7eb63ef9807da.jpg)

### frames/handover_reorient_s0042/t0_cam_right_wrist.jpg

![实际媒体](../assets/001997e8bc68573950f123d4e8912f802b633f268afe8f83243458f041e30675.jpg)

## 实际字段与值

```json
{
  "sample_id": "handover_reorient_s0042_slow_start_free",
  "scene_id": "handover_reorient_s0042",
  "scenario_name": "handover_reorient",
  "cot_style": "free",
  "sample_type": "slow_start_plan",
  "messages": [
    {
      "role": "system",
      "content": "Use the current images and robot state to choose the next executable steps.\n\nROBOT\nA dual-arm robot with an end effector and a symmetric gripper on each arm.\n\nCOORDINATE FRAME\nUse the shared right-handed world frame. The positive Z axis points up. Arm bases in cm: right [0.0, 0.0, 0.0], left [0.0, 91.5, 0.0].\n\nIMAGES\nFour current camera views appear in this order:\n1. high camera\n2. low camera\n3. left wrist camera\n4. right wrist camera\n\nGRIPPER\nThe state is the displacement of one mirrored carriage. Allowed ranges: left 0 to 44 mm, right 0 to 44 mm.\n\nACTIONS\nmove x/y/z: relative world-axis translation in cm. rotate roll/pitch/yaw:\nworld x/y/z degrees through the EE reference point. Apply rotations in written\norder, then translations. grip changes the declared gripper coordinate in mm:\npositive opens, negative closes; mirror both carriages, not full jaw aperture.\nCommand order: roll/pitch/yaw/x/y/z/grip. Use signed values: rotate (increments of 0.1 deg, 1 digits after the decimal point), move (increments of 0.01 cm, 2 digits after the decimal point), grip (increments of 0.01 mm, 2 digits after the decimal point).\nValues must be multiples of the declared quantum. Rounding is ties-to-even.\nOmit zero deltas; [\"wait\"] is only for an entirely unchanged arm. No clipping.\nBoth arms and grippers move simultaneously within each ordered step.\nReturn the ordered motion steps supported by the current observation. End the batch when a new observation is needed before choosing the next motion.\nRelative commands start from the previous decoded target (first: current state).\nEncoding precision is not verified hardware accuracy. Use current observations,\ntask and available past evidence. progress is intent, not proof of success.\nMissing execution history is unknown.\n\nRESPONSE FORMAT\nAfter closing </think>, return one JSON object. Set \"progress\" to a short description of the current subtask. Use null if the current subtask is unknown.\n{\"progress\":\"<current subtask>\",\"steps\":[{\"left\":[\"<command>\"],\"right\":[\"<command>\"]}]}\n\nMode SLOW (Natural Embodied World Rollout): Before outputting the JSON action object, think naturally inside <think>...</think>:\n1. Locate past & current state: verify whether previous expectations matched current observation, and anchor dual-arm poses plus key object positions, sizes, parts, and stability constraints;\n2. Predict action consequences: reason through what will physically happen under candidate maneuvers (reach limits, base slip without stabilization, midline collision, affordance blocking, torque topple) to rule out failing branches;\n3. Choose execution horizon: trace the multi-stage waypoint chain and decide whether to output the full multi-stage action sequence in one shot or pause at an observation/contact checkpoint.\nAfter </think>, output one JSON object {\"progress\": \"...\", \"steps\": [...]} (1..24 steps)."
    },
    {
      "role": "user",
      "content": "<image>\n<image>\n<image>\n<image>\n\nTASK\nTransfer the blue rod from the far-left table into the far-right yellow socket with its orange insert tip unobstructed.\n\nTURN 1\n\nCURRENT STATE\nLeft end-effector position [7.03, 65.074, 31.97] cm, quaternion (x, y, z, w) [0.069056, 0.089828, -0.60555, 0.7877], gripper carriage 36.0 mm.\nRight end-effector position [7.03, 26.426, 31.97] cm, quaternion (x, y, z, w) [-0.069056, 0.089828, 0.60555, 0.7877], gripper carriage 36.0 mm.\n\nCAMERA ORDER\nhigh camera, low camera, left wrist camera, right wrist camera\n\nReturn one JSON object with the current progress and the next action steps."
    },
    {
      "role": "assistant",
      "content": "<think>\nPast -> Now: Episode start, no prior action executed. Current state: Left EE [7.0, 65.1, 32.0] cm, Right EE [7.0, 26.4, 32.0] cm; objects: blue_rod(left@[21.8, 65.3, 1.4]), target_socket(far_right@[20.9, 19.2, 2.2]).\nWhat-if check: trying `right_arm grasp blue_rod (center) at [21.8, 65.3, 2.5]` directly will fail with IK_UNREACHABLE (right_arm cannot reach pos_cm=[21.8, 65.3, 10.5] (radial distance 68.8 cm from right base exceeds 62.5 cm collision-free workspace (IK residual 0.00 cm)).) -> reject this branch.\nValidated forward rollout:\n1) left_arm grasp blue_rod (right_end) at [21.8, 71.1, 2.5] -> outcome=progressed [blue_rod(in_air@[22.1, 65.3, 17.2],held=left); target_socket(far_right@[20.9, 19.2, 2.2])].\n2) handover blue_rod from left_arm to right_arm at [25.9, 45.8, 14.0] (center) -> outcome=progressed [blue_rod(in_air@[25.7, 43.4, 12.9],held=right); target_socket(far_right@[20.9, 19.2, 2.2])].\n3) right_arm place target_socket at [20.9, 19.2, 4.8] -> outcome=progressed [blue_rod(far_right@[21.4, 19.7, 2.4]); target_socket(far_right@[20.9, 19.2, 2.2])].\nExecution horizon: All 3 stages are fully observable; emit the complete 15-step dual-arm action chain in one turn.\n</think>\n{\"progress\":\"grasp(blue_rod) -> handover(blue_rod) -> place(target_socket)\",\"steps\":[{\"left\":[\"rotate roll +0.3\",\"rotate pitch -0.4\",\"rotate yaw +2.6\",\"move x +4.92\",\"move y +2.01\",\"move z -6.66\"],\"right\":[\"wait\"]},{\"left\":[\"rotate pitch +0.4\",\"rotate yaw -1.7\",\"move x +4.92\",\"move y +2.01\",\"move z -6.66\"],\"right\":[\"wait\"]},{\"left\":[\"rotate roll +0.6\",\"rotate pitch +0.2\",\"rotate yaw -1.1\",\"move x +4.92\",\"move y +2.01\",\"move z -6.66\"],\"right\":[\"wait\"]},{\"left\":[\"rotate roll +2.6\",\"rotate pitch +1.2\",\"rotate yaw -2.6\",\"move z -9.50\",\"grip -26.00\"],\"right\":[\"wait\"]},{\"left\":[\"rotate roll -5.8\",\"rotate pitch -1.7\",\"rotate yaw +3.5\",\"move z +7.75\"],\"right\":[\"wait\"]},{\"left\":[\"rotate roll -2.1\",\"rotate pitch -0.3\",\"rotate yaw +0.3\",\"move z +7.75\"],\"right\":[\"wait\"]},{\"left\":[\"move x +1.37\",\"move y -7.37\",\"move z -1.33\"],\"right\":[\"rotate roll -0.2\",\"rotate yaw -0.5\",\"move x +6.29\",\"move y +5.39\",\"move z -4.66\"]},{\"left\":[\"move x +1.37\",\"move y -7.37\",\"move z -1.33\"],\"right\":[\"rotate roll -0.4\",\"rotate pitch +0.1\",\"rotate yaw +0.4\",\"move x +6.29\",\"move y +5.39\",\"move z -4.66\"]},{\"left\":[\"move x +1.37\",\"move y -7.37\",\"move z -1.33\"],\"right\":[\"rotate roll -12.9\",\"rotate pitch +3.5\",\"rotate yaw -16.7\",\"move x +6.29\",\"move y +5.39\",\"move z -4.66\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll -0.9\",\"rotate pitch +0.6\",\"move z -6.40\",\"grip -26.00\"]},{\"left\":[\"rotate roll +4.9\",\"rotate pitch +1.1\",\"rotate yaw -1.0\",\"move y +9.00\",\"move z +3.00\",\"grip +26.00\"],\"right\":[\"move z +4.40\"]},{\"left\":[\"wait\"],\"right\":[\"move x -2.50\",\"move y -11.70\",\"move z -1.59\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll +0.3\",\"rotate pitch -0.6\",\"rotate yaw -16.8\",\"move x -2.50\",\"move y -11.70\",\"move z -1.59\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll -0.2\",\"rotate pitch +0.7\",\"rotate yaw +0.6\",\"move z -8.00\",\"grip +26.00\"]},{\"left\":[\"wait\"],\"right\":[\"rotate roll +0.7\",\"rotate pitch -0.8\",\"move z +9.00\"]}]}"
    }
  ],
  "images": [
    "frames/handover_reorient_s0042/t0_cam_high.jpg",
    "frames/handover_reorient_s0042/t0_cam_low.jpg",
    "frames/handover_reorient_s0042/t0_cam_left_wrist.jpg",
    "frames/handover_reorient_s0042/t0_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_bimanual_causal_v2.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
