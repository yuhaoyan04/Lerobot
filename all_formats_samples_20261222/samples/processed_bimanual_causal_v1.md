# processed/llm_wm/bimanual_causal_v1

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/bimanual_causal_v1/train/sft_chat.jsonl",
  "locator": "line=1",
  "bytes": 32798463,
  "mtime_ns": 1796966032723112127
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### /opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_high.jpg

![实际媒体](../assets/463fd2e8abc59bfe6e4fb9f6668b2993c96b6a5f526ea9aeabb83c1518b0a3b0.jpg)

### /opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_low.jpg

![实际媒体](../assets/a3c152ca762f36c3acfa66b09b998572fe01e866b947987123f51d6a3a1f7c4a.jpg)

### /opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_left_wrist.jpg

![实际媒体](../assets/51fcc6b57a203d22891e81e44703ac1e8f16f069e8c207e30119d9cd8bc19064.jpg)

### /opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_right_wrist.jpg

![实际媒体](../assets/da1babc87c2abaff1461978ee5f4287c4dd849895694c1bffb930674a9c01d9a.jpg)

## 实际字段与值

```json
{
  "sample_id": "handover_reorient_s0042_slow_start",
  "scene_id": "handover_reorient_s0042",
  "scenario_name": "handover_reorient",
  "cot_style": "sim",
  "sample_type": "slow_start_plan",
  "messages": [
    {
      "role": "system",
      "content": "Use the current images and robot state to choose the next executable steps.\n\nROBOT\nA dual-arm robot with an end effector and a symmetric gripper on each arm.\n\nCOORDINATE FRAME\nUse the shared right-handed world frame. The positive Z axis points up. Arm bases in cm: right [0.0, 0.0, 0.0], left [0.0, 91.5, 0.0].\n\nIMAGES\nFour current camera views appear in this order:\n1. high camera\n2. low camera\n3. left wrist camera\n4. right wrist camera\n\nGRIPPER\nThe state is the displacement of one mirrored carriage. Allowed ranges: left 0 to 44 mm, right 0 to 44 mm.\n\nACTIONS\nmove x/y/z: relative world-axis translation in cm. rotate roll/pitch/yaw:\nworld x/y/z degrees through the EE reference point. Apply rotations in written\norder, then translations. grip changes the declared gripper coordinate in mm:\npositive opens, negative closes; mirror both carriages, not full jaw aperture.\nCommand order: roll/pitch/yaw/x/y/z/grip. Use signed values: rotate (increments of 0.1 deg, 1 digits after the decimal point), move (increments of 0.01 cm, 2 digits after the decimal point), grip (increments of 0.01 mm, 2 digits after the decimal point).\nValues must be multiples of the declared quantum. Rounding is ties-to-even.\nOmit zero deltas; [\"wait\"] is only for an entirely unchanged arm. No clipping.\nBoth arms and grippers move simultaneously within each ordered step.\nReturn the ordered motion steps supported by the current observation. End the batch when a new observation is needed before choosing the next motion.\nRelative commands start from the previous decoded target (first: current state).\nEncoding precision is not verified hardware accuracy. Use current observations,\ntask and available past evidence. progress is intent, not proof of success.\nMissing execution history is unknown.\n\nRESPONSE FORMAT\nReturn one JSON object without reasoning text. Set \"progress\" to a short description of the current subtask. Use null if the current subtask is unknown.\n{\"progress\":\"<current subtask>\",\"steps\":[{\"left\":[\"<command>\"],\"right\":[\"<command>\"]}]}\n\nMode SLOW (Verifiable Sim-Anchored World Rollout): Before outputting the JSON action object, reason naturally inside <think>...</think> (anchoring past/current state, testing what-if physical consequences, and choosing the execution horizon). Whenever you evaluate a candidate bimanual skill branch or commit a planned stage, embed one inline probe:\n<sim>{\"skill\": {...}, \"pred\": {\"outcome\": \"...\", \"failure\": null, ...}, \"verdict\": \"reject|commit\"}</sim>\nAfter </think>, output one JSON object {\"progress\": \"...\", \"steps\": [...]} (1..24 steps) executing the committed multi-stage chain (or up to the chosen observation checkpoint)."
    },
    {
      "role": "user",
      "content": "<image>\n<image>\n<image>\n<image>\n\nTASK\nTransfer the blue rod from the far-left table into the far-right yellow socket with its orange insert tip unobstructed.\n\nTURN 1\n\nCURRENT STATE\nLeft end-effector position [7.029, 65.077, 31.964] cm, quaternion (x, y, z, w) [0.069073, 0.089851, -0.605548, 0.787697], gripper carriage 36.0 mm.\nRight end-effector position [7.029, 26.423, 31.964] cm, quaternion (x, y, z, w) [-0.069073, 0.089851, 0.605548, 0.787697], gripper carriage 36.0 mm.\n\nCAMERA ORDER\nhigh camera, low camera, left wrist camera, right wrist camera\n\nReturn one JSON object with the current progress and the next action steps."
    },
    {
      "role": "assistant",
      "content": "<think>\nPast -> Now: Episode start, no prior action executed. Current state: Left EE [7.0, 65.1, 32.0] cm, Right EE [7.0, 26.4, 32.0] cm; objects: blue_rod(left@[21.8, 65.3, 1.4]), target_socket(far_right@[17.0, 19.2, 2.2]).\nWhat-if check: trying `right_arm grasp blue_rod (center) at [21.8, 65.3, 2.5]` directly will fail with IK_UNREACHABLE (right_arm cannot reach pos_cm=[np.float64(21.8), np.float64(65.3), np.float64(10.5)] (radial distance 68.8 cm from right base exceeds 62.5 cm collision-free workspace; IK residual 9.9 cm).) -> reject this branch.\n<sim>{\"skill\":{\"kind\":\"grasp\",\"arm\":\"right\",\"target\":\"blue_rod\",\"pos_cm\":[21.8,65.3,2.5],\"part\":\"center\",\"axis\":\"y\"},\"pred\":{\"outcome\":\"out_of_bounds\",\"failure\":\"IK_UNREACHABLE\"},\"verdict\":\"reject\",\"from_step\":0}</sim>\nValidated forward rollout:\n1) left_arm grasp blue_rod (right_end) at [21.8, 71.1, 2.5] -> outcome=progressed [blue_rod(in_air@[21.7, 65.3, 16.3],held=left); target_socket(far_right@[17.0, 19.2, 2.2])].\n<sim>{\"skill\":{\"kind\":\"grasp\",\"arm\":\"left\",\"target\":\"blue_rod\",\"pos_cm\":[21.8,71.1,2.5],\"part\":\"right_end\",\"axis\":\"y\"},\"pred\":{\"outcome\":\"progressed\",\"failure\":null,\"obj\":{\"blue_rod\":{\"zone\":\"in_air\",\"held_by\":\"left\",\"pos_cm\":[21.7,65.3,16.3]},\"target_socket\":{\"zone\":\"far_right\",\"held_by\":\"none\",\"pos_cm\":[17.0,19.2,2.2]}}},\"verdict\":\"commit\",\"from_step\":0}</sim>\n2) handover blue_rod from left_arm to right_arm at [19.4, 45.8, 14.0] (center) -> outcome=progressed [blue_rod(in_air@[18.9, 43.7, 13.7],held=right); target_socket(far_right@[17.0, 19.2, 2.2])].\n<sim>{\"skill\":{\"kind\":\"handover\",\"arm\":\"left\",\"to_arm\":\"right\",\"target\":\"blue_rod\",\"pos_cm\":[19.4,45.8,14.0],\"part\":\"center\",\"axis\":\"y\"},\"pred\":{\"outcome\":\"progressed\",\"failure\":null,\"obj\":{\"blue_rod\":{\"zone\":\"in_air\",\"held_by\":\"right\",\"pos_cm\":[18.9,43.7,13.7]},\"target_socket\":{\"zone\":\"far_right\",\"held_by\":\"none\",\"pos_cm\":[17.0,19.2,2.2]}}},\"verdict\":\"commit\",\"from_step\":1}</sim>\n3) right_arm place target_socket at [17.0, 19.2, 4.8] -> outcome=progressed [blue_rod(far_right@[17.0, 20.3, 2.4]); target_socket(far_right@[17.0, 19.2, 2.2])].\n<sim>{\"skill\":{\"kind\":\"place\",\"arm\":\"right\",\"target\":\"target_socket\",\"pos_cm\":[17.0,19.2,4.8],\"axis\":\"y\"},\"pred\":{\"outcome\":\"progressed\",\"failure\":null,\"obj\":{\"blue_rod\":{\"zone\":\"far_right\",\"held_by\":\"none\",\"pos_cm\":[17.0,20.3,2.4]},\"target_socket\":{\"zone\":\"far_right\",\"held_by\":\"none\",\"pos_cm\":[17.0,19.2,2.2]}}},\"verdict\":\"commit\",\"from_step\":2}</sim>\nExecution horizon: All 3 stages are fully observable; emit the complete 15-step dual-arm action chain in one turn.\n</think>\n{\"progress\":\"grasp(blue_rod) -> handover(blue_rod) -> place(target_socket)\",\"steps\":[{\"left\":[\"move x +4.92\",\"move y +2.01\",\"move z -6.65\"],\"right\":[\"wait\"]},{\"left\":[\"move x +4.92\",\"move y +2.01\",\"move z -6.65\"],\"right\":[\"wait\"]},{\"left\":[\"move x +4.92\",\"move y +2.01\",\"move z -6.65\"],\"right\":[\"wait\"]},{\"left\":[\"move z -9.50\",\"grip -26.00\"],\"right\":[\"wait\"]},{\"left\":[\"move z +7.75\"],\"right\":[\"wait\"]},{\"left\":[\"move z +7.75\"],\"right\":[\"wait\"]},{\"left\":[\"move x -0.80\",\"move y -7.37\",\"move z -1.34\"],\"right\":[\"move x +4.12\",\"move y +5.39\",\"move z -4.65\"]},{\"left\":[\"move x -0.80\",\"move y -7.37\",\"move z -1.34\"],\"right\":[\"move x +4.12\",\"move y +5.39\",\"move z -4.65\"]},{\"left\":[\"move x -0.80\",\"move y -7.37\",\"move z -1.34\"],\"right\":[\"move x +4.12\",\"move y +5.39\",\"move z -4.65\"]},{\"left\":[\"wait\"],\"right\":[\"move z -4.00\",\"grip -26.00\"]},{\"left\":[\"move y +9.00\",\"move z +3.00\",\"grip +26.00\"],\"right\":[\"move z +2.00\"]},{\"left\":[\"wait\"],\"right\":[\"move x -1.19\",\"move y -11.70\",\"move z -1.61\"]},{\"left\":[\"wait\"],\"right\":[\"move x -1.19\",\"move y -11.70\",\"move z -1.61\"]},{\"left\":[\"wait\"],\"right\":[\"move z -8.00\",\"grip +26.00\"]},{\"left\":[\"wait\"],\"right\":[\"move z +9.00\"]}]}"
    }
  ],
  "images": [
    "/opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_high.jpg",
    "/opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_low.jpg",
    "/opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_left_wrist.jpg",
    "/opt/huawei/explorer-env/dataset/ag_data/data/processed/llm_wm/bimanual_causal_v1/train/frames/handover_reorient_s0042/t0_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_bimanual_causal_v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
