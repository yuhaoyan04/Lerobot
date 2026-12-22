# DROID 真机前后比较

[返回样例目录](../SAMPLES.md) · [批次说明](../README.md)

记录 ID：`real:8ac5e905e8657945f0baed1fd03692f6328ef60fb4fd639236151d835ba70d10`

任务：Pour the contents of the yellow cup into the bowl | Pour the contents of the yellow cup into the pink bowl | Pour the contents of the yellow cup into the bowl

来源域：`real`；分区：`validation`；类型：`compare`；CoT：`none`；审核：`pending`。

## 当前图像 BEFORE

| exterior_image_1_left | exterior_image_2_left | wrist_image_left |
| --- | --- | --- |
| ![exterior_image_1_left](../release/assets/d91e659f700c9e055c3a02374f8c1dab2e2864e880f00ce0f33abb20e2f2ef97.jpg) | ![exterior_image_2_left](../release/assets/2cb038b5e03bc0346ab148e69c3c4e2956035ecf7f5638af4267a586b3c9dbae.jpg) | ![wrist_image_left](../release/assets/b001e9dce0ad912114ea8e681df3456e955c67269fe4c4e8d5da2ee948f33126.jpg) |

## 执行后图像 AFTER

| exterior_image_1_left | exterior_image_2_left | wrist_image_left |
| --- | --- | --- |
| ![exterior_image_1_left](../release/assets/8e5ec1455d11328ee28f44879752caef5e6a53b11143bc87d656d68f35506899.jpg) | ![exterior_image_2_left](../release/assets/921c1bee91c02024560919b10601d5881819dc91ed4262a3a544d7b843af28b1.jpg) | ![wrist_image_left](../release/assets/1c2f19f9334f372805f5d42eb31ea67d3a1b29fed5c1c64169145c9ba1a889f7.jpg) |

比较任务使用前后两组图像；其他任务的 AFTER 仅供核验，不进入该条前向训练输入。

## 实际模型输入

### System

```text
Compare the BEFORE and AFTER camera groups and report the measured after state. A controller request or a changed arm pose does not prove grasping or task success.
```

### User

```text
<image>
<image>
<image>
<image>
<image>
<image>
{"before_view_count":3,"camera_order":["exterior_image_1_left","exterior_image_2_left","wrist_image_left","exterior_image_1_left","exterior_image_2_left","wrist_image_left"],"recorded_action":null,"state":{"arm":{"carriage_mm":40.0,"position_cm":[32.948,19.048,42.322],"quaternion_xyzw":[0.981552,0.144881,0.104222,-0.068579]}},"state_frame_id":"franka_panda_droid:source_frame","task":"Pour the contents of the yellow cup into the bowl | Pour the contents of the yellow cup into the pink bowl | Pour the contents of the yellow cup into the bowl"}
```

### 输入图像顺序

```json
[
  "assets/d91e659f700c9e055c3a02374f8c1dab2e2864e880f00ce0f33abb20e2f2ef97.jpg",
  "assets/2cb038b5e03bc0346ab148e69c3c4e2956035ecf7f5638af4267a586b3c9dbae.jpg",
  "assets/b001e9dce0ad912114ea8e681df3456e955c67269fe4c4e8d5da2ee948f33126.jpg",
  "assets/8e5ec1455d11328ee28f44879752caef5e6a53b11143bc87d656d68f35506899.jpg",
  "assets/921c1bee91c02024560919b10601d5881819dc91ed4262a3a544d7b843af28b1.jpg",
  "assets/1c2f19f9334f372805f5d42eb31ea67d3a1b29fed5c1c64169145c9ba1a889f7.jpg"
]
```

路径相对于本批 `release/`；与上方按视角排列的图片对应。

## 实际监督输出 Assistant

```json
{
  "after_state": {
    "arm": {
      "carriage_mm": 40.0,
      "position_mm": [
        351.9,
        162.05,
        436.91
      ],
      "qpos": [
        0.237667,
        -0.565726,
        0.189675,
        -2.667405,
        0.195439,
        2.367893,
        0.059776
      ],
      "quaternion_xyzw": [
        0.9845,
        0.113606,
        0.1215,
        -0.055596
      ]
    }
  },
  "execution_error": null,
  "task_success": null
}
```

此条仅比较记录到的状态和画面，不猜测未核验的动作或抓取成功。

## 覆盖门控、动作及证据

```json
{
  "source": {
    "dataset_id": "nvidia/Cosmos3-DROID/success",
    "format": "lerobot_v3",
    "parent_unit_ids": [],
    "raw_refs": [
      "/opt/huawei/explorer-env/dataset/ag_data/data/nvidia/Cosmos3-DROID/success/meta/info.json"
    ],
    "revision": "ddfbe0288afef2ed2dd7cee1f265c98cf229b30e98649823e9f979244813d745",
    "source_split": "{\"train\":\"0:57639\"}",
    "source_unit_id": "0",
    "source_unit_type": "episode"
  },
  "action": null,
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
      "compare"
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
    "result_ref": "assets/67854c1a88c2bfb360aa05d49b790df69f2e2122b2addb8d50038631c91123c9.json",
    "world_state_ref": null
  },
  "review": {
    "author_id": "wmllm:production",
    "evidence_refs": [],
    "reviewer_id": null,
    "status": "pending"
  },
  "extensions": {
    "audit_record_digest": "3aa2cec7d1b837944cd9cdcb8d29f8643fc3ce94b322c8fb7ddaf20fe88a0f4b",
    "encoding": {},
    "entity_inventory_status": "unknown",
    "forward_input_policy": "before_only",
    "physical_equivalence": "unverified",
    "source_fps": 15,
    "source_job_id": "953084d4aebc3c7370ba78975562c8ed43df92209321f5771bd1cfe5a9fbc91a",
    "target_state": {
      "arm": {
        "carriage_mm": 40.0,
        "position_mm": [
          351.9,
          162.05,
          436.91
        ],
        "qpos": [
          0.237667,
          -0.565726,
          0.189675,
          -2.667405,
          0.195439,
          2.367893,
          0.059776
        ],
        "quaternion_xyzw": [
          0.9845,
          0.113606,
          0.1215,
          -0.055596
        ]
      }
    }
  }
}
```

证据路径相对于本批 `release/`；完整记录见 [records.jsonl](../release/records.jsonl)。
