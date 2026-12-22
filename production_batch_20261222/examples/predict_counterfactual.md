# 同一起点的反事实预测

[返回样例目录](../SAMPLES.md) · [批次说明](../README.md)

记录 ID：`sim:bf524d171994f4762b07690df5f89c289bb2273074d16c4f6e14e878496e30aa`

任务：Clear the red obstacle out of the yellow tray and place the green cube cleanly inside the yellow tray.

来源域：`sim`；分区：`validation`；类型：`counterfactual_predict`；CoT：`none`；审核：`pending`。

## 当前图像 BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](../release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](../release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](../release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

## 执行后图像 AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/09e24fe2e4372e30f341b4129205a9a55eb6fe2df27aa6095af685b2192b3ec8.jpg) | ![cam_low](../release/assets/1b2a095e9e2747174c098c5d02d7dcd332ade3d75db8a43f445853dae89bdf64.jpg) | ![cam_left_wrist](../release/assets/9749161008c6061c7ead2a84690f1d065ce34a2ff31a210a982237216c86670d.jpg) | ![cam_right_wrist](../release/assets/32362b4c597b73d4402640c56e99f911106c2a9e18332d1aaeae7b241a323d15.jpg) |

比较任务使用前后两组图像；其他任务的 AFTER 仅供核验，不进入该条前向训练输入。

## 实际模型输入

### System

```text
Given current views, robot state and one candidate action, predict its actual resulting state and task result. Use null for unknown facts. Do not infer a physical failure cause from an unsuccessful task alone.
```

### User

```text
<image>
<image>
<image>
<image>
{"camera_order":["cam_high","cam_low","cam_left_wrist","cam_right_wrist"],"candidate_action":{"progress":"grasp(green_cube) -> place(yellow_tray)","steps":[{"left":["rotate roll +0.2","rotate pitch -0.2","rotate yaw +1.1","move x +5.52","move y -0.76","move z -6.66"],"right":["wait"]},{"left":["rotate roll +0.4","rotate pitch +0.3","rotate yaw -0.8","move x +5.52","move y -0.76","move z -6.66"],"right":["wait"]},{"left":["rotate roll +0.6","rotate pitch +0.2","rotate yaw -0.5","move x +5.52","move y -0.76","move z -6.66"],"right":["wait"]},{"left":["rotate roll +1.9","rotate pitch +0.6","rotate yaw -1.0","move z -9.60","grip -26.00"],"right":["wait"]},{"left":["move z +7.75"],"right":["wait"]},{"left":["move z +7.75"],"right":["wait"]},{"left":["move x -1.29","move y -7.65","move z -2.94"],"right":["wait"]},{"left":["move x -1.29","move y -7.65","move z -2.94"],"right":["wait"]},{"left":["rotate roll -2.7","rotate pitch -0.7","rotate yaw +0.9","move z -9.20","grip +26.00"],"right":["wait"]},{"left":["rotate roll -1.0","rotate pitch -0.3","rotate yaw +0.4","move z +9.00"],"right":["wait"]}]},"horizon":"until_candidate_completion_or_execution_error","position_unit":"cm","state":{"left":{"carriage_mm":36.0,"position_cm":[7.03,65.074,31.97],"quaternion_xyzw":[0.069056,0.089828,-0.60555,0.7877]},"right":{"carriage_mm":36.0,"position_cm":[7.03,26.426,31.97],"quaternion_xyzw":[-0.069056,0.089828,0.60555,0.7877]}},"state_frame_id":"fineart_trossen_world","task":"Clear the red obstacle out of the yellow tray and place the green cube cleanly inside the yellow tray."}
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

```json
{
  "after_state": {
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
          21.0,
          47.5,
          3.2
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
          21.3,
          47.0,
          7.8
        ],
        "stabilized_by": "none",
        "zone": "center_transfer"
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
  "execution_error": null,
  "failure_cause": null,
  "task_success": false
}
```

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
      "progress": "grasp(green_cube) -> place(yellow_tray)",
      "steps": [
        {
          "left": [
            "rotate roll +0.2",
            "rotate pitch -0.2",
            "rotate yaw +1.1",
            "move x +5.52",
            "move y -0.76",
            "move z -6.66"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "rotate roll +0.4",
            "rotate pitch +0.3",
            "rotate yaw -0.8",
            "move x +5.52",
            "move y -0.76",
            "move z -6.66"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "rotate roll +0.6",
            "rotate pitch +0.2",
            "rotate yaw -0.5",
            "move x +5.52",
            "move y -0.76",
            "move z -6.66"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "rotate roll +1.9",
            "rotate pitch +0.6",
            "rotate yaw -1.0",
            "move z -9.60",
            "grip -26.00"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "move z +7.75"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "move z +7.75"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "move x -1.29",
            "move y -7.65",
            "move z -2.94"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "move x -1.29",
            "move y -7.65",
            "move z -2.94"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "rotate roll -2.7",
            "rotate pitch -0.7",
            "rotate yaw +0.9",
            "move z -9.20",
            "grip +26.00"
          ],
          "right": [
            "wait"
          ]
        },
        {
          "left": [
            "rotate roll -1.0",
            "rotate pitch -0.3",
            "rotate yaw +0.4",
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
      "counterfactual_predict"
    ],
    "claim": "sim_internal",
    "counterfactual": "allowed",
    "reason_codes": []
  },
  "fork": {
    "branch_id": "obstacle_deconfliction_s840001:ee:cf_place_without_clearing_obstacle:failure",
    "comparison_id": "obstacle_deconfliction_s840001:ee:cf_place_without_clearing_obstacle",
    "contract_version": "fork_v1",
    "fork_group_id": "obstacle_deconfliction_s840001_fork0",
    "segments_ref": "assets/ab945f309608d48d42b296631ff679960ce6bda9aef29582edad32aa4374e98c.jsonl"
  },
  "labels": {
    "approved_target_ref": null,
    "failure_record_ref": null,
    "label_domain": "sim",
    "loss_mask_ref": null,
    "origin": "sim_execution",
    "physical_facts_ref": null,
    "recovery_result_ref": null,
    "result_ref": "assets/8dff8e70c05ea60f3aa25ad4b2812ae344249578122f86216e1e04a005923f33.json",
    "world_state_ref": "assets/8dff8e70c05ea60f3aa25ad4b2812ae344249578122f86216e1e04a005923f33.json"
  },
  "review": {
    "author_id": "wmllm:production",
    "evidence_refs": [],
    "reviewer_id": null,
    "status": "pending"
  },
  "extensions": {
    "audit_record_digest": "3f19c5ac8ddbccc643122a5cee41987cc406748d84ae09a7cac401fb1cea89e6",
    "branch_type": "counterfactual",
    "executed_steps": 10,
    "execution_error": null,
    "forward_input_policy": "before_and_candidate_only",
    "horizon": "until_candidate_completion_or_execution_error",
    "layout_geometry": [
      "obstacle_deconfliction",
      [
        [
          "green_cube",
          23.6,
          62.8,
          2.1
        ],
        [
          "red_obstacle",
          21.0,
          47.5,
          3.2
        ],
        [
          "yellow_tray",
          21.0,
          47.5,
          1.6
        ]
      ]
    ],
    "legacy_skill_label": {
      "failure_code": "TARGET_ZONE_OCCUPIED",
      "intent_achieved": false,
      "outcome_category": "collision_or_knocked",
      "phase_transition": {
        "is_meaningful_decision_point": true,
        "should_switch_action": true
      }
    },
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
            21.0,
            47.5,
            3.2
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
            21.3,
            47.0,
            7.8
          ],
          "stabilized_by": "none",
          "zone": "center_transfer"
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
    "source_job_id": "225ee7a1233f3594ed0a9de5325abff828074aa1548777ced963558f8a5f6183",
    "task_success": false
  }
}
```

证据路径相对于本批 `release/`；完整记录见 [records.jsonl](../release/records.jsonl)。
