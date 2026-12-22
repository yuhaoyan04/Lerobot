# 同一动作的 SLOW Sim 计划

[返回样例目录](../SAMPLES.md) · [批次说明](../README.md)

记录 ID：`sim-action:592fda7507d9d10dde74c58d8483428663c41e6e5b068db723b2536221161889:sim`

任务：Clear the red obstacle out of the yellow tray and place the green cube cleanly inside the yellow tray.

来源域：`sim`；分区：`validation`；类型：`slow_start_plan`；CoT：`sim`；审核：`pending`。

## 当前图像 BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](../release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](../release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](../release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

## 执行后图像 AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/82f868872bab1cef0b4f6508bc029e899900121d2fa383f4dcf0e42e24dc6d5a.jpg) | ![cam_low](../release/assets/3f8ab0bfaf6e4229f907c7fb51b4c1b6284d42dc4a832c7c3df05f238d4aec18.jpg) | ![cam_left_wrist](../release/assets/714f078f8bd8859e47d47c157a6d47f0403db10d67aacb187b55383e0c6cd275.jpg) | ![cam_right_wrist](../release/assets/40b825c908b0af80684f4d2d62275d5c0ee20c1739e6ba55b82249fbaa5ce38d.jpg) |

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
{"camera_order":["cam_high","cam_low","cam_left_wrist","cam_right_wrist"],"control":{"grip_unit":"mm","position_unit":"cm","source_fps":null,"step_ticks":[]},"state":{"left":{"carriage_mm":36.0,"position_cm":[7.03,65.074,31.97],"quaternion_xyzw":[0.069056,0.089828,-0.60555,0.7877]},"right":{"carriage_mm":36.0,"position_cm":[7.03,26.426,31.97],"quaternion_xyzw":[-0.069056,0.089828,0.60555,0.7877]}},"state_frame_id":"fineart_trossen_world","task":"Clear the red obstacle out of the yellow tray and place the green cube cleanly inside the yellow tray."}
```

### 输入图像顺序

```json
[
  "assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg",
  "assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg",
  "assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg",
  "assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg"
]
```

路径相对于本批 `release/`；与上方按视角排列的图片对应。

## 实际监督输出 Assistant

```text
<think>Execute this 4-step synchronized command block, then inspect the new observations before continuing.
<sim>{"horizon":"next_command_block","predicted_after_state":{"confidence":null,"failure_reason":null,"held_by":{"left":null,"right":null},"objects":[{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"yellow_tray","pos_cm":[21.0,47.5,1.6],"stabilized_by":"none","zone":"center_transfer"},{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"red_obstacle","pos_cm":[21.1,48.0,3.4],"stabilized_by":"none","zone":"center_transfer"},{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"green_cube","pos_cm":[23.6,62.8,2.2],"stabilized_by":"none","zone":"left"}],"predicted_outcome":null,"relations":[["red_obstacle","blocking","yellow_tray"]],"subtask":null}}</sim></think>
{"progress":null,"steps":[{"left":["wait"],"right":["rotate roll -0.5","rotate pitch +0.1","rotate yaw -0.3","move x +4.66","move y +7.02","move z -8.26"]},{"left":["wait"],"right":["rotate roll -0.1","rotate yaw +0.3","move x +4.66","move y +7.02","move z -8.26"]},{"left":["wait"],"right":["rotate yaw +0.1","move x +4.66","move y +7.02","move z -8.26"]},{"left":["wait"],"right":["move z -4.00","grip -32.00"]}]}
```

SLOW 计划是规则生成的公开命令摘要，不是记录到的操作者或模型思考。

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
    "source_unit_id": "obstacle_deconfliction_s840001",
    "source_unit_type": "episode"
  },
  "action": {
    "command_frame_id": "fineart_trossen_world",
    "duration_s": null,
    "payload": {
      "progress": null,
      "steps": [
        {
          "left": [
            "wait"
          ],
          "right": [
            "rotate roll -0.5",
            "rotate pitch +0.1",
            "rotate yaw -0.3",
            "move x +4.66",
            "move y +7.02",
            "move z -8.26"
          ]
        },
        {
          "left": [
            "wait"
          ],
          "right": [
            "rotate roll -0.1",
            "rotate yaw +0.3",
            "move x +4.66",
            "move y +7.02",
            "move z -8.26"
          ]
        },
        {
          "left": [
            "wait"
          ],
          "right": [
            "rotate yaw +0.1",
            "move x +4.66",
            "move y +7.02",
            "move z -8.26"
          ]
        },
        {
          "left": [
            "wait"
          ],
          "right": [
            "move z -4.00",
            "grip -32.00"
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
      "yellow_tray",
      "red_obstacle",
      "green_cube"
    ],
    "required_entity_ids": [
      "yellow_tray",
      "red_obstacle",
      "green_cube",
      "table"
    ],
    "required_missing_entity_ids": [],
    "required_unknown_entity_ids": [],
    "scope": "window",
    "sim_modeled_interacted_entity_ids": [
      "yellow_tray",
      "red_obstacle",
      "green_cube"
    ],
    "whole_episode_equivalence": "not_claimed"
  },
  "eligibility": {
    "allowed_supervision": [
      "fast_continuation",
      "slow_start_plan"
    ],
    "claim": "sim_internal",
    "counterfactual": "allowed",
    "reason_codes": []
  },
  "fork": null,
  "labels": {
    "approved_target_ref": null,
    "failure_record_ref": null,
    "label_domain": "sim",
    "loss_mask_ref": null,
    "origin": "sim_execution",
    "physical_facts_ref": null,
    "recovery_result_ref": null,
    "result_ref": "assets/318247128e92a59f66e6583716536e841e76673c159009d94e7e7f5f70ff9a97.json",
    "world_state_ref": "assets/318247128e92a59f66e6583716536e841e76673c159009d94e7e7f5f70ff9a97.json"
  },
  "review": {
    "author_id": "wmllm:production",
    "evidence_refs": [],
    "reviewer_id": null,
    "status": "pending"
  },
  "extensions": {
    "audit_record_digest": "7e8c5bf320cae382ad58a15968e971f455324509fd776d47fc83074c82c57384",
    "chunk_start": 0,
    "executed_steps": 4,
    "execution_error": null,
    "forward_input_policy": "before_only",
    "horizon": "next_command_block",
    "measured_after_state": {
      "confidence": null,
      "failure_reason": null,
      "held_by": {
        "left": null,
        "right": null
      },
      "objects": [
        {
          "grasp_part": null,
          "held_by": "none",
          "major_axis": "upright",
          "name": "yellow_tray",
          "pos_cm": [
            21.0,
            47.5,
            1.6
          ],
          "stabilized_by": "none",
          "zone": "center_transfer"
        },
        {
          "grasp_part": null,
          "held_by": "none",
          "major_axis": "upright",
          "name": "red_obstacle",
          "pos_cm": [
            21.1,
            48.0,
            3.4
          ],
          "stabilized_by": "none",
          "zone": "center_transfer"
        },
        {
          "grasp_part": null,
          "held_by": "none",
          "major_axis": "upright",
          "name": "green_cube",
          "pos_cm": [
            23.6,
            62.8,
            2.2
          ],
          "stabilized_by": "none",
          "zone": "left"
        }
      ],
      "predicted_outcome": null,
      "relations": [
        [
          "red_obstacle",
          "blocking",
          "yellow_tray"
        ]
      ],
      "subtask": null
    },
    "reasoning_source": "rule_based_public_command_summary",
    "source_job_id": "225ee7a1233f3594ed0a9de5325abff828074aa1548777ced963558f8a5f6183",
    "task_success": false
  }
}
```

证据路径相对于本批 `release/`；完整记录见 [records.jsonl](../release/records.jsonl)。
