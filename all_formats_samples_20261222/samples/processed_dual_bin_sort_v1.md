# processed/llm_wm/dual_bin_sort_v1

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/dual_bin_sort_v1/train/sft_action_free_cot.jsonl",
  "locator": "line=1",
  "bytes": 149286,
  "mtime_ns": 1797071530152108476
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### frames/dual_bin_sort_s0100/t0_cam_high.jpg

![实际媒体](../assets/3037f97e397b86bd30a49abeb89c37eac809feb48270b1b43af5d699372e5375.jpg)

### frames/dual_bin_sort_s0100/t0_cam_low.jpg

![实际媒体](../assets/abb0b2fee497e75b553e934a72a254b532e3b10518eb2d2c4b9181919034a74e.jpg)

### frames/dual_bin_sort_s0100/t0_cam_left_wrist.jpg

![实际媒体](../assets/2ebdbfa3e72c3faf76bafdb76aba195b167ed2a01eb7228cf871a12ed91385cc.jpg)

### frames/dual_bin_sort_s0100/t0_cam_right_wrist.jpg

![实际媒体](../assets/67913ef57264548b4c46f8ea5c0762999d6dffb4ceae4f3ff2925d14b4fd3127.jpg)

## 实际字段与值

```json
{
  "sample_id": "dual_bin_sort_s0100_slow_start_free",
  "scene_id": "dual_bin_sort_s0100",
  "scenario_name": "dual_bin_sort",
  "cot_style": "free",
  "sample_type": "slow_start_plan",
  "messages": [
    {
      "role": "system",
      "content": "Use the current images and robot state to choose the next executable steps.\n\nROBOT\nA dual-arm robot with an end effector and a symmetric gripper on each arm.\n\nCOORDINATE FRAME\nUse the shared right-handed world frame. The positive Z axis points up. Arm bases in cm: right [0.0, 0.0, 0.0], left [0.0, 91.5, 0.0].\n\nIMAGES\nFour current camera views appear in this order:\n1. high camera\n2. low camera\n3. left wrist camera\n4. right wrist camera\n\nGRIPPER\nThe state is the displacement of one mirrored carriage. Allowed ranges: left 0 to 44 mm, right 0 to 44 mm.\n\nACTIONS\nmove x/y/z: relative world-axis translation in cm. rotate roll/pitch/yaw:\nworld x/y/z degrees through the EE reference point. Apply rotations in written\norder, then translations. grip changes the declared gripper coordinate in mm:\npositive opens, negative closes; mirror both carriages, not full jaw aperture.\nCommand order: roll/pitch/yaw/x/y/z/grip. Use signed values: rotate (increments of 0.1 deg, 1 digits after the decimal point), move (increments of 0.01 cm, 2 digits after the decimal point), grip (increments of 0.01 mm, 2 digits after the decimal point).\nValues must be multiples of the declared quantum. Rounding is ties-to-even.\nOmit zero deltas; [\"wait\"] is only for an entirely unchanged arm. No clipping.\nBoth arms and grippers move simultaneously within each ordered step.\nReturn the ordered motion steps supported by the current observation. End the batch when a new observation is needed before choosing the next motion.\nRelative commands start from the previous decoded target (first: current state).\nEncoding precision is not verified hardware accuracy. Use current observations,\ntask and available past evidence. progress is intent, not proof of success.\nMissing execution history is unknown.\n\nRESPONSE FORMAT\nAfter closing </think>, return one JSON object. Set \"progress\" to a short description of the current subtask. Use null if the current subtask is unknown.\n{\"progress\":\"<current subtask>\",\"steps\":[{\"left\":[\"<command>\"],\"right\":[\"<command>\"]}]}\n\nMode SLOW (Natural Embodied World Rollout): Before outputting the JSON action object, think naturally inside <think>...</think>:\n1. Locate past & current state: verify whether previous expectations matched current observation, and anchor dual-arm poses plus key object positions, sizes, parts, and stability constraints;\n2. Predict action consequences: reason through what will physically happen under candidate maneuvers (reach limits, base slip without stabilization, midline collision, affordance blocking, torque topple) to rule out failing branches;\n3. Choose execution horizon: trace the multi-stage waypoint chain and decide whether to output the full multi-stage action sequence in one shot or pause at an observation/contact checkpoint.\nAfter </think>, output one JSON object {\"progress\": \"...\", \"steps\": [...]} (1..24 steps)."
    },
    {
      "role": "user",
      "content": "<image>\n<image>\n<image>\n<image>\n\nTASK\nSimultaneously pick up the blue cube with the left arm and the orange cube with the right arm, and place each cube into its color-matched bin.\n\nTURN 1\n\nCURRENT STATE\nLeft end-effector position [7.03, 65.074, 31.97] cm, quaternion (x, y, z, w) [0.069056, 0.089828, -0.60555, 0.7877], gripper carriage 36.0 mm.\nRight end-effector position [7.03, 26.426, 31.97] cm, quaternion (x, y, z, w) [-0.069056, 0.089828, 0.60555, 0.7877], gripper carriage 36.0 mm.\n\nCAMERA ORDER\nhigh camera, low camera, left wrist camera, right wrist camera\n\nReturn one JSON object with the current progress and the next action steps."
    },
    {
      "role": "assistant",
      "content": "<think>\nPast -> Now: Episode start, no prior action executed. Current state: Left EE [7.0, 65.1, 32.0] cm, Right EE [7.0, 26.4, 32.0] cm; objects: blue_bin(far_left@[18.0, 67.9, 1.6]), orange_bin(far_right@[16.9, 22.9, 1.6]), blue_cube(left@[21.8, 53.4, 2.0]), orange_cube(right@[19.3, 35.7, 2.0]).\nWhat-if check: trying `simultaneously left_arm grasp blue_cube (center) at [17.4, 55.9, 2.3] while right_arm grasp orange_cube (center) at [23.7, 38.2, 2.3]` directly will fail with MISSED_GRASP (Dual-arm grasp at left=[17.4, 55.9, 2.3] / right=[23.7, 38.2, 2.3] cm missed blue_cube (dist_l=2.7 cm, dist_r=2.7 cm).) -> reject this branch.\nValidated forward rollout:\n1) simultaneously left_arm grasp blue_cube (center) at [21.8, 53.4, 2.3] while right_arm grasp orange_cube (center) at [19.3, 35.7, 2.3] -> outcome=progressed [blue_bin(far_left@[18.0, 67.9, 1.6]); orange_bin(far_right@[16.9, 22.9, 1.6]); blue_cube(in_air@[21.7, 53.4, 16.7],held=left); orange_cube(in_air@[18.9, 35.7, 15.6],held=right)].\n2) simultaneously left_arm place blue_bin at [18.0, 67.9, 2.8] while right_arm place orange_bin at [16.9, 22.9, 2.8] -> outcome=progressed [blue_bin(far_left@[18.0, 67.9, 1.6]); orange_bin(far_right@[16.9, 22.9, 1.6]); blue_cube(far_left@[18.0, 68.1, 2.8]); orange_cube(far_right@[16.8, 22.5, 2.8])].\nExecution horizon: All 2 stages are fully observable; emit the complete 10-step dual-arm action chain in one turn.\n</think>\n{\"progress\":\"simultaneous(bimanual) -> simultaneous(bimanual)\",\"steps\":[{\"left\":[\"rotate roll +0.2\",\"rotate pitch -0.1\",\"rotate yaw +0.6\",\"move x +4.92\",\"move y -3.89\",\"move z -6.66\"],\"right\":[\"rotate roll -0.2\",\"rotate pitch -0.1\",\"rotate yaw -0.6\",\"move x +4.09\",\"move y +3.09\",\"move z -6.66\"]},{\"left\":[\"rotate roll +0.4\",\"rotate pitch +0.2\",\"rotate yaw -0.5\",\"move x +4.92\",\"move y -3.89\",\"move z -6.66\"],\"right\":[\"rotate roll -0.4\",\"rotate pitch +0.2\",\"rotate yaw +0.4\",\"move x +4.09\",\"move y +3.09\",\"move z -6.66\"]},{\"left\":[\"rotate roll +0.1\",\"rotate pitch +0.1\",\"rotate yaw -0.2\",\"move x +4.92\",\"move y -3.89\",\"move z -6.66\"],\"right\":[\"rotate roll -0.3\",\"rotate pitch +0.1\",\"rotate yaw +0.3\",\"move x +4.09\",\"move y +3.09\",\"move z -6.66\"]},{\"left\":[\"rotate roll +0.7\",\"rotate pitch +0.1\",\"rotate yaw -0.2\",\"move z -9.70\",\"grip -26.00\"],\"right\":[\"rotate roll -1.4\",\"rotate pitch +0.4\",\"rotate yaw +0.4\",\"move z -9.70\",\"grip -26.00\"]},{\"left\":[\"move z +7.75\"],\"right\":[\"move z +7.75\"]},{\"left\":[\"move z +7.75\"],\"right\":[\"move z +7.75\"]},{\"left\":[\"move x -1.89\",\"move y +7.25\",\"move z -2.89\"],\"right\":[\"move x -1.20\",\"move y -6.40\",\"move z -2.89\"]},{\"left\":[\"rotate roll -9.6\",\"rotate pitch -2.1\",\"move x -1.89\",\"move y +7.25\",\"move z -2.89\"],\"right\":[\"rotate roll +10.6\",\"rotate pitch -2.3\",\"rotate yaw +0.6\",\"move x -1.20\",\"move y -6.40\",\"move z -2.89\"]},{\"left\":[\"rotate roll +12.2\",\"rotate pitch +3.1\",\"rotate yaw -0.6\",\"move z -9.20\",\"grip +26.00\"],\"right\":[\"rotate roll -16.7\",\"rotate pitch +3.6\",\"rotate yaw -2.3\",\"move z -9.20\",\"grip +26.00\"]},{\"left\":[\"rotate roll -11.1\",\"rotate pitch -2.6\",\"rotate yaw +1.2\",\"move z +9.00\"],\"right\":[\"rotate roll +13.0\",\"rotate pitch -3.2\",\"rotate yaw +0.7\",\"move z +9.00\"]}]}"
    }
  ],
  "images": [
    "frames/dual_bin_sort_s0100/t0_cam_high.jpg",
    "frames/dual_bin_sort_s0100/t0_cam_low.jpg",
    "frames/dual_bin_sort_s0100/t0_cam_left_wrist.jpg",
    "frames/dual_bin_sort_s0100/t0_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_dual_bin_sort_v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
