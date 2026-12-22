# FineART 真机 FAST

[返回样例目录](../SAMPLES.md) · [批次说明](../README.md)

记录 ID：`real:1f6eb3284325c9a689d7bdda50fcd90cb22c03abfce324cc5e8635640d17eb53`

任务：Pick & Place Dice

来源域：`real`；分区：`train`；类型：`fast_continuation`；CoT：`none`；审核：`pending`。

## 当前图像 BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/66b1c095215725271f1f0ebe41e3d4473214fdfac0a0d0fb4f75e8e8587e1024.jpg) | ![cam_low](../release/assets/b1225066d7d2d4339fe5661a1e5e7f69b6e539bbe91c0695939285108d228038.jpg) | ![cam_left_wrist](../release/assets/d5f8e9c40a56d028f63f7670fe7889e1ac9413490e3279df5fa9b672e2017d76.jpg) | ![cam_right_wrist](../release/assets/513cda9d863661074f43951123ad4931fd026bd88d9350413eb72c877258f846.jpg) |

## 执行后图像 AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](../release/assets/3b2d27abccdc56e9d5c414aca58e9fa7980424523075e1a209fdc9f4bdc0ec97.jpg) | ![cam_low](../release/assets/45e84f7ff6918b58da4085a0ba9462b4d528d57087ccfdeba40923cdc5250487.jpg) | ![cam_left_wrist](../release/assets/59e62be86d7878472f5f1d9c004ac43e1add0a69aff783b3fa28fdbbf11cf6fa.jpg) | ![cam_right_wrist](../release/assets/454835fd76915527a85b0fdd8abae54d61a74f977f9aab4abdc0f41ec5c3dce1.jpg) |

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
```

### User

```text
<image>
<image>
<image>
<image>
{"camera_order":["cam_high","cam_low","cam_left_wrist","cam_right_wrist"],"control":{"grip_unit":"mm","position_unit":"cm","source_fps":30,"step_ticks":[5,4,3,3]},"state":{"left":{"carriage_mm":38.93,"position_cm":[12.897,59.546,8.004],"quaternion_xyzw":[0.484331,0.333065,-0.564901,0.579118]},"right":{"carriage_mm":23.86,"position_cm":[-21.65,46.252,20.774],"quaternion_xyzw":[-0.199528,0.069909,0.466226,0.859031]}},"state_frame_id":"fineart_trossen_world","task":"Pick & Place Dice"}
```

### 输入图像顺序

```json
[
  "assets/66b1c095215725271f1f0ebe41e3d4473214fdfac0a0d0fb4f75e8e8587e1024.jpg",
  "assets/b1225066d7d2d4339fe5661a1e5e7f69b6e539bbe91c0695939285108d228038.jpg",
  "assets/d5f8e9c40a56d028f63f7670fe7889e1ac9413490e3279df5fa9b672e2017d76.jpg",
  "assets/513cda9d863661074f43951123ad4931fd026bd88d9350413eb72c877258f846.jpg"
]
```

路径相对于本批 `release/`；与上方按视角排列的图片对应。

## 实际监督输出 Assistant

```json
{
  "progress": null,
  "steps": [
    {
      "left": [
        "rotate pitch +1.1",
        "rotate yaw +2.5",
        "move x +0.72",
        "move y -0.25",
        "move z -0.73"
      ],
      "right": [
        "rotate roll +0.5",
        "rotate pitch +0.5",
        "move x -0.10",
        "move y +0.10",
        "move z +0.07"
      ]
    },
    {
      "left": [
        "rotate roll +1.1",
        "rotate pitch +0.6",
        "rotate yaw +0.1",
        "move x +0.06",
        "move y -0.03",
        "move z -0.81"
      ],
      "right": [
        "rotate pitch +0.1",
        "move x -0.03",
        "move y +0.02",
        "move z +0.01"
      ]
    },
    {
      "left": [
        "rotate roll -0.2",
        "rotate pitch +0.6",
        "rotate yaw +0.9",
        "move x -0.05",
        "move y -0.10",
        "move z -0.12",
        "grip +0.01"
      ],
      "right": [
        "rotate pitch -0.1",
        "move x +0.02",
        "move z -0.01"
      ]
    },
    {
      "left": [
        "rotate roll -0.8",
        "rotate pitch +2.3",
        "rotate yaw -0.3",
        "move x -0.66",
        "move y -0.25",
        "move z -0.04"
      ],
      "right": [
        "rotate roll -0.6",
        "rotate pitch -0.7",
        "rotate yaw +0.4",
        "move x -0.02",
        "move y -0.01"
      ]
    }
  ]
}
```

动作位置单位为 cm、旋转为度、grip 为单滑块 mm 增量；源 `action[t]` 在本来源中是下一状态目标。编码误差不代表真机控制精度。物体和接触重建未验收，真机反事实被阻断。

## 覆盖门控、动作及证据

```json
{
  "source": {
    "dataset_id": "lerobot/FineART",
    "format": "lerobot_v3",
    "parent_unit_ids": [],
    "raw_refs": [
      "/opt/huawei/explorer-env/dataset/ag_data/data/lerobot/FineART/meta/info.json"
    ],
    "revision": "96c2cc1723a92f841cdc75dedc03ef8e54cc82182cecb09ee15eca670b0ff956",
    "source_split": "{\"train\":\"0:40543\"}",
    "source_unit_id": "36778",
    "source_unit_type": "episode"
  },
  "action": {
    "command_frame_id": "fineart_trossen_world",
    "duration_s": 0.5,
    "payload": {
      "progress": null,
      "steps": [
        {
          "left": [
            "rotate pitch +1.1",
            "rotate yaw +2.5",
            "move x +0.72",
            "move y -0.25",
            "move z -0.73"
          ],
          "right": [
            "rotate roll +0.5",
            "rotate pitch +0.5",
            "move x -0.10",
            "move y +0.10",
            "move z +0.07"
          ]
        },
        {
          "left": [
            "rotate roll +1.1",
            "rotate pitch +0.6",
            "rotate yaw +0.1",
            "move x +0.06",
            "move y -0.03",
            "move z -0.81"
          ],
          "right": [
            "rotate pitch +0.1",
            "move x -0.03",
            "move y +0.02",
            "move z +0.01"
          ]
        },
        {
          "left": [
            "rotate roll -0.2",
            "rotate pitch +0.6",
            "rotate yaw +0.9",
            "move x -0.05",
            "move y -0.10",
            "move z -0.12",
            "grip +0.01"
          ],
          "right": [
            "rotate pitch -0.1",
            "move x +0.02",
            "move z -0.01"
          ]
        },
        {
          "left": [
            "rotate roll -0.8",
            "rotate pitch +2.3",
            "rotate yaw -0.3",
            "move x -0.66",
            "move y -0.25",
            "move z -0.04"
          ],
          "right": [
            "rotate roll -0.6",
            "rotate pitch -0.7",
            "rotate yaw +0.4",
            "move x -0.02",
            "move y -0.01"
          ]
        }
      ]
    },
    "protocol_id": "ee_delta_mm_deg_v3",
    "representation": "eef_primitives",
    "source_action_ref": null,
    "source_semantics": "next_state_target",
    "step_ticks": [
      5,
      4,
      3,
      3
    ]
  },
  "coverage": {
    "gates": {
      "clock_sync": "pass",
      "context_coverage": "unknown",
      "identity_mapping": "unknown",
      "nominal_replay": "unknown",
      "physical_model": "unknown"
    },
    "real_interacted_entity_ids": [],
    "required_entity_ids": [],
    "required_missing_entity_ids": [],
    "required_unknown_entity_ids": [],
    "scope": "window",
    "sim_modeled_interacted_entity_ids": [],
    "whole_episode_equivalence": "not_claimed"
  },
  "eligibility": {
    "allowed_supervision": [
      "fast_continuation"
    ],
    "claim": "none",
    "counterfactual": "blocked",
    "reason_codes": [
      "UNREVIEWED_OBJECT_INVENTORY",
      "NO_VERIFIED_CONTACT_RECONSTRUCTION"
    ]
  },
  "fork": null,
  "labels": {
    "approved_target_ref": null,
    "failure_record_ref": null,
    "label_domain": "real",
    "loss_mask_ref": null,
    "origin": "real_observation",
    "physical_facts_ref": null,
    "recovery_result_ref": null,
    "result_ref": "assets/02cc93884a952037d1f3e8bf9107d7dd49d584edd4dcda18cb45ec1220c9b54e.json",
    "world_state_ref": null
  },
  "review": {
    "author_id": "wmllm:production",
    "evidence_refs": [],
    "reviewer_id": null,
    "status": "pending"
  },
  "extensions": {
    "audit_record_digest": "1cdf27f0df4f388b19332d9b58d21df4a79bed97c72f62b227191debadfa48f6",
    "encoding": {
      "actual_source_frames": 16,
      "knots": [
        0,
        5,
        9,
        12,
        15
      ],
      "max_endpoint_error_mm_deg_mm": [
        0.07633630294450051,
        0.06880875970203963,
        0.0033514404296894895
      ],
      "path_tolerances_mm_deg_mm": [
        2.0,
        1.5,
        0.5
      ],
      "requested_source_frames": 16
    },
    "entity_inventory_status": "unknown",
    "forward_input_policy": "before_only",
    "physical_equivalence": "unverified",
    "source_fps": 30,
    "source_job_id": "764350e7810d66c61240e2c8697bab155238096aeea2ee8c17ffbe6d59bfe62b",
    "target_state": {
      "left": {
        "carriage_mm": 38.94,
        "position_mm": [
          129.68,
          589.2,
          63.08
        ],
        "qpos": [
          0.405862,
          1.58484,
          1.079767,
          -0.729191,
          0.051288,
          0.468353
        ],
        "quaternion_xyzw": [
          0.452804,
          0.369754,
          -0.567214,
          0.580102
        ]
      },
      "right": {
        "carriage_mm": 23.86,
        "position_mm": [
          -217.8,
          463.63,
          208.44
        ],
        "qpos": [
          0.785238,
          2.170405,
          1.943838,
          -0.863851,
          1.22015,
          0.763994
        ],
        "quaternion_xyzw": [
          -0.20121,
          0.067698,
          0.468441,
          0.85761
        ]
      }
    }
  }
}
```

证据路径相对于本批 `release/`；完整记录见 [records.jsonl](../release/records.jsonl)。
