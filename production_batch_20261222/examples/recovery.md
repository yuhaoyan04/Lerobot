# 从失败状态执行恢复

[返回样例目录](../SAMPLES.md) · [批次说明](../README.md)

记录 ID：`sim-recovery:3e1be20b45355834c1d53dba60e47fe6185941abb93805484728bdcd90e63819`

任务：Simultaneously pick up the blue cube with the left arm and the orange cube with the right arm, and place each cube into its color-matched bin.

来源域：`sim`；分区：`train`；类型：`slow_perturbation_replan`；CoT：`free`；审核：`pending`。

## 当前图像 BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/821522f8a021dfbd2a27744ffc3b03989b6c11ab3fb7bf4bea1a58f8fe70a701.jpg) | ![cam_low](../release/assets/d8ca29111ea9c5447b9e3f76171345525425b53b3c9fd5d384cbaaf78bf9de6d.jpg) | ![cam_left_wrist](../release/assets/9635c8eb5cb6c9d4d5020d873e0abf91f38c478aa6527366fefb883daad217fe.jpg) | ![cam_right_wrist](../release/assets/95a94bc7e6d395b40aaae9fec36257417043af2927d724bca77c551b78ee64c9.jpg) |

## 执行后图像 AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/36e349cebad7e9f992ecd954d094f8550d8f529fde24622270394ae4baa9c30d.jpg) | ![cam_low](../release/assets/a50fdfe8df2a6fa4bc630faefcc39815bde5097b62ee9695cc83f951580706de.jpg) | ![cam_left_wrist](../release/assets/96a10ca2d757d66b4a463388b7c753b66489536ea0c3a77074b9fb7018dcbe62.jpg) | ![cam_right_wrist](../release/assets/f162503daf2a52313425c97b02b44659d04b48d46714e95da16a266a7f5bec72.jpg) |

比较任务使用前后两组图像；其他任务的 AFTER 仅供核验，不进入该条前向训练输入。

## 实际模型输入

### System

```text
Use the current images and robot state to choose the next executable steps.

ROBOT
A dual-arm robot with an end effector and a symmetric gripper on each arm.

COORDINATE FRAME
Use the shared right-handed world frame. The positive Z axis points up. Arm bases in cm: right [0.0, 0.0, 0.0], left [0.0, 91.5, 0.0].

IMAGES
Four current camera views appear in this order:
1. high camera
2. low camera
3. left wrist camera
4. right wrist camera

GRIPPER
The state is the displacement of one mirrored carriage. Allowed ranges: left 0 to 44 mm, right 0 to 44 mm.

ACTIONS
move x/y/z: relative world-axis translation in cm. rotate roll/pitch/yaw:
world x/y/z degrees through the EE reference point. Apply rotations in written
order, then translations. grip changes the declared gripper coordinate in mm:
positive opens, negative closes; mirror both carriages, not full jaw aperture.
Command order: roll/pitch/yaw/x/y/z/grip. Use signed values: rotate (increments of 0.1 deg, 1 digits after the decimal point), move (increments of 0.01 cm, 2 digits after the decimal point), grip (increments of 0.01 mm, 2 digits after the decimal point).
Values must be multiples of the declared quantum. Rounding is ties-to-even.
Omit zero deltas; ["wait"] is only for an entirely unchanged arm. No clipping.
Both arms and grippers move simultaneously within each ordered step.
Return the ordered motion steps supported by the current observation. End the batch when a new observation is needed before choosing the next motion.
Relative commands start from the previous decoded target (first: current state).
Encoding precision is not verified hardware accuracy. Use current observations,
task and available past evidence. progress is intent, not proof of success.
Missing execution history is unknown.

RESPONSE FORMAT
Return one JSON object without reasoning text. Set "progress" to a short description of the current subtask. Use null if the current subtask is unknown.
{"progress":"<current subtask>","steps":[{"left":["<command>"],"right":["<command>"]}]}
For this SLOW example, give a brief public plan before the JSON.
```

### User

```text
<image>
<image>
<image>
<image>
{"camera_order":["cam_high","cam_low","cam_left_wrist","cam_right_wrist"],"control":{"grip_unit":"mm","position_unit":"cm","source_fps":null,"step_ticks":[]},"state":{"left":{"carriage_mm":10.88,"position_cm":[19.116,69.902,11.878],"quaternion_xyzw":[0.042425,0.059291,-0.607253,0.791156]},"right":{"carriage_mm":10.69,"position_cm":[21.517,36.914,17.662],"quaternion_xyzw":[-0.078649,0.10233,0.608119,0.783285]}},"state_frame_id":"fineart_trossen_world","task":"Simultaneously pick up the blue cube with the left arm and the orange cube with the right arm, and place each cube into its color-matched bin."}
```

### 输入图像顺序

```json
[
  "assets/821522f8a021dfbd2a27744ffc3b03989b6c11ab3fb7bf4bea1a58f8fe70a701.jpg",
  "assets/d8ca29111ea9c5447b9e3f76171345525425b53b3c9fd5d384cbaaf78bf9de6d.jpg",
  "assets/9635c8eb5cb6c9d4d5020d873e0abf91f38c478aa6527366fefb883daad217fe.jpg",
  "assets/95a94bc7e6d395b40aaae9fec36257417043af2927d724bca77c551b78ee64c9.jpg"
]
```

路径相对于本批 `release/`；与上方按视角排列的图片对应。

## 实际监督输出 Assistant

```text
<think>Execute this 3-step synchronized command block, then inspect the new observations before continuing.</think>
{"progress":"place(blue_bin)","steps":[{"left":["rotate roll +2.4","rotate pitch +0.5","rotate yaw +0.1","move x -0.02","move z +0.12"],"right":["wait"]},{"left":["rotate roll +6.8","rotate pitch +2.1","rotate yaw -2.3","move z -9.20","grip +25.12"],"right":["wait"]},{"left":["rotate roll -9.6","rotate pitch -2.3","rotate yaw +2.5","move z +9.00"],"right":["wait"]}]}
```

SLOW 计划是规则生成的公开命令摘要，不是记录到的操作者或模型思考。

`measured_after_state` 是恢复段 R 的即时末态；`task_success` 来自恢复后续跑 C。不能将恢复末帧解释为整个任务已完成。

## 覆盖门控、动作及证据

```json
{
  "source": {
    "dataset_id": "wmllm/bimanual_code",
    "format": "executed_mujoco",
    "parent_unit_ids": [],
    "raw_refs": [
      "native/world_state_records.jsonl"
    ],
    "revision": "087ca4097912697663fdbc633675ad3fdc664cdc2e0ed910b70265ee34004d3c",
    "source_split": null,
    "source_unit_id": "dual_bin_sort_s810002",
    "source_unit_type": "episode"
  },
  "action": {
    "command_frame_id": "fineart_trossen_world",
    "duration_s": 1.0299999999998866,
    "payload": {
      "progress": "place(blue_bin)",
      "steps": [
        {
          "left": [
            "rotate roll +2.4",
            "rotate pitch +0.5",
            "rotate yaw +0.1",
            "move x -0.02",
            "move z +0.12"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "rotate roll +6.8",
            "rotate pitch +2.1",
            "rotate yaw -2.3",
            "move z -9.20",
            "grip +25.12"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "rotate roll -9.6",
            "rotate pitch -2.3",
            "rotate yaw +2.5",
            "move z +9.00"
          ],
          "right": [
            "wait"
          ]
        }
      ]
    },
    "protocol_id": "ee_delta_mm_deg_v3",
    "representation": "eef_primitives",
    "source_action_ref": null,
    "source_semantics": "recorded_command",
    "step_ticks": []
  },
  "coverage": {
    "gates": {
      "clock_sync": "pass",
      "context_coverage": "pass",
      "identity_mapping": "pass",
      "nominal_replay": "pass",
      "physical_model": "pass"
    },
    "real_interacted_entity_ids": [
      "blue_cube",
      "orange_cube"
    ],
    "required_entity_ids": [
      "blue_bin",
      "orange_bin",
      "blue_cube",
      "orange_cube",
      "table"
    ],
    "required_missing_entity_ids": [],
    "required_unknown_entity_ids": [],
    "scope": "window",
    "sim_modeled_interacted_entity_ids": [
      "blue_cube",
      "orange_cube"
    ],
    "whole_episode_equivalence": "not_claimed"
  },
  "eligibility": {
    "allowed_supervision": [
      "slow_perturbation_replan"
    ],
    "claim": "sim_internal",
    "counterfactual": "allowed",
    "reason_codes": []
  },
  "fork": {
    "branch_id": "R",
    "comparison_id": "dual_bin_sort_s810002:retained_grasp",
    "contract_version": "fork_v1",
    "fork_group_id": "dual_bin_sort_s810002_fork0",
    "segments_ref": "assets/dc9b303bec253402fa8cc37e10350f7fc140e513f8b4f949af9f593e01284a20.jsonl"
  },
  "labels": {
    "approved_target_ref": null,
    "failure_record_ref": "assets/780ca02ddc42502114f284918f1d7a9cbea83f14ff8fc83bd6772a9599fdd4ad.json",
    "label_domain": "sim",
    "loss_mask_ref": null,
    "origin": "sim_execution",
    "physical_facts_ref": "assets/780ca02ddc42502114f284918f1d7a9cbea83f14ff8fc83bd6772a9599fdd4ad.json",
    "recovery_result_ref": "assets/780ca02ddc42502114f284918f1d7a9cbea83f14ff8fc83bd6772a9599fdd4ad.json",
    "result_ref": "assets/780ca02ddc42502114f284918f1d7a9cbea83f14ff8fc83bd6772a9599fdd4ad.json",
    "world_state_ref": "assets/796bdd631dcef491abf38a55ef23047365a867c83631f685bc38a16304d30cd3.json"
  },
  "review": {
    "author_id": "wmllm:production",
    "evidence_refs": [],
    "reviewer_id": null,
    "status": "pending"
  },
  "extensions": {
    "audit_record_digest": "6a5da8acca643ca7b393476a2eb73b5037768048f781b034a6b54f798eb1f601",
    "budget_used": 1,
    "execution_error": null,
    "horizon": "executed_recovery_segment",
    "imitation_blocked_reason": null,
    "imitation_eligible": true,
    "measured_after_state": {
      "confidence": null,
      "failure_reason": null,
      "held_by": {
        "left": null,
        "right": "orange_cube"
      },
      "objects": [
        {
          "grasp_part": null,
          "held_by": "none",
          "major_axis": "upright",
          "name": "blue_bin",
          "pos_cm": [
            19.1,
            69.9,
            1.6
          ],
          "stabilized_by": "none",
          "zone": "far_left"
        },
        {
          "grasp_part": null,
          "held_by": "none",
          "major_axis": "upright",
          "name": "orange_bin",
          "pos_cm": [
            17.2,
            22.9,
            1.6
          ],
          "stabilized_by": "none",
          "zone": "far_right"
        },
        {
          "grasp_part": null,
          "held_by": "none",
          "major_axis": "upright",
          "name": "blue_cube",
          "pos_cm": [
            20.4,
            70.0,
            2.8
          ],
          "stabilized_by": "none",
          "zone": "far_left"
        },
        {
          "grasp_part": "center",
          "held_by": "right",
          "major_axis": "upright",
          "name": "orange_cube",
          "pos_cm": [
            21.5,
            36.8,
            16.8
          ],
          "stabilized_by": "none",
          "zone": "in_air"
        }
      ],
      "predicted_outcome": null,
      "relations": [
        [
          "blue_cube",
          "inside",
          "blue_bin"
        ],
        [
          "right_gripper",
          "carrying",
          "orange_cube"
        ]
      ],
      "subtask": null
    },
    "paired_direct_success": false,
    "reasoning_source": "rule_based_public_command_summary",
    "recovery_budget": 2,
    "source_job_id": "4cfd9898bf8a7a70e154f4c712e6b5290adfdd5f62d7172dd50b26822776383a",
    "task_success": true
  }
}
```

证据路径相对于本批 `release/`；完整记录见 [records.jsonl](../release/records.jsonl)。
