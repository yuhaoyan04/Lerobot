# 实际图文样例

本页从非封存记录中选取四条，保留原记录 ID 和实际监督目标。图片的前后对照供审核；前向预测/动作训练的输入只含 BEFORE 图像。全批待审核，仿真不是对应 FineART 的真机等价重建。完整数据见 [records.jsonl](release/records.jsonl)。

## FineART 真机 FAST 动作窗

`real:1f6eb3284325c9a689d7bdda50fcd90cb22c03abfce324cc5e8635640d17eb53`

任务：Pick & Place Dice

来源域：`real`；分区：`train`；类型：`fast_continuation`；审核：`pending`。

### BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/66b1c095215725271f1f0ebe41e3d4473214fdfac0a0d0fb4f75e8e8587e1024.jpg) | ![cam_low](release/assets/b1225066d7d2d4339fe5661a1e5e7f69b6e539bbe91c0695939285108d228038.jpg) | ![cam_left_wrist](release/assets/d5f8e9c40a56d028f63f7670fe7889e1ac9413490e3279df5fa9b672e2017d76.jpg) | ![cam_right_wrist](release/assets/513cda9d863661074f43951123ad4931fd026bd88d9350413eb72c877258f846.jpg) |

### AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/3b2d27abccdc56e9d5c414aca58e9fa7980424523075e1a209fdc9f4bdc0ec97.jpg) | ![cam_low](release/assets/45e84f7ff6918b58da4085a0ba9462b4d528d57087ccfdeba40923cdc5250487.jpg) | ![cam_left_wrist](release/assets/59e62be86d7878472f5f1d9c004ac43e1add0a69aff783b3fa28fdbbf11cf6fa.jpg) | ![cam_right_wrist](release/assets/454835fd76915527a85b0fdd8abae54d61a74f977f9aab4abdc0f41ec5c3dce1.jpg) |

### 实际监督目标

```text

{"progress":null,"steps":[{"left":["rotate pitch +1.1","rotate yaw +2.5","move x +0.72","move y -0.25","move z -0.73"],"right":["rotate roll +0.5","rotate pitch +0.5","move x -0.10","move y +0.10","move z +0.07"]},{"left":["rotate roll +1.1","rotate pitch +0.6","rotate yaw +0.1","move x +0.06","move y -0.03","move z -0.81"],"right":["rotate pitch +0.1","move x -0.03","move y +0.02","move z +0.01"]},{"left":["rotate roll -0.2","rotate pitch +0.6","rotate yaw +0.9","move x -0.05","move y -0.10","move z -0.12","grip +0.01"],"right":["rotate pitch -0.1","move x +0.02","move z -0.01"]},{"left":["rotate roll -0.8","rotate pitch +2.3","rotate yaw -0.3","move x -0.66","move y -0.25","move z -0.04"],"right":["rotate roll -0.6","rotate pitch -0.7","rotate yaw +0.4","move x -0.02","move y -0.01"]}]}

```

## 仿真正常候选预测

`sim:fd5d7b0b30d5a808a10830f9448fbd63d50abc83fbd9138670ae85cba12cc152`

任务：Clear the red obstacle out of the yellow tray and place the green cube cleanly inside the yellow tray.

来源域：`sim`；分区：`validation`；类型：`counterfactual_predict`；审核：`pending`。

### BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

### AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/b47fc9bf69304be3b703eddf9bbf36f0b7085607eea599e603c1f0c489097ee7.jpg) | ![cam_low](release/assets/ac693f72442ebfaaa3db55092124af73fab32a7c9ad1bb50f022567439370227.jpg) | ![cam_left_wrist](release/assets/3d11d59c476b5a9b08cedaeae74da7ca9d7fb72b2eae53a7401594fc6d7539fa.jpg) | ![cam_right_wrist](release/assets/3424fc11f830aff4d20be291d5b701d90ed946460db50c4d64b0b6784c0455fa.jpg) |

### 实际监督目标

```text

{"after_state":{"confidence":null,"failure_reason":null,"held_by":{"left":null,"right":null},"objects":[{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"yellow_tray","pos_cm":[21.0,47.5,1.6],"stabilized_by":"none","zone":"center_transfer"},{"grasp_part":null,"held_by":"none","major_axis":"tipped_over","name":"red_obstacle","pos_cm":[20.4,26.4,2.2],"stabilized_by":"none","zone":"right"},{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"green_cube","pos_cm":[21.3,47.0,3.0],"stabilized_by":"none","zone":"center_transfer"}],"predicted_outcome":null,"relations":[["green_cube","inside","yellow_tray"]],"subtask":null},"execution_error":null,"failure_cause":null,"task_success":true}

```

候选动作：

```json

{
  "progress": "push_clear(red_obstacle) -> grasp(green_cube) -> place(yellow_tray)",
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
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "rotate roll -0.1",
        "rotate pitch +0.1",
        "rotate yaw -0.1",
        "move y -7.50"
      ]
    },
    {
      "left": [
        "wait"
      ],
      "right": [
        "rotate roll -0.1",
        "rotate yaw -0.1",
        "move y -7.50"
      ]
    },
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
}

```

## 同一起点的反事实候选预测

`sim:bf524d171994f4762b07690df5f89c289bb2273074d16c4f6e14e878496e30aa`

任务：Clear the red obstacle out of the yellow tray and place the green cube cleanly inside the yellow tray.

来源域：`sim`；分区：`validation`；类型：`counterfactual_predict`；审核：`pending`。

### BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

### AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/09e24fe2e4372e30f341b4129205a9a55eb6fe2df27aa6095af685b2192b3ec8.jpg) | ![cam_low](release/assets/1b2a095e9e2747174c098c5d02d7dcd332ade3d75db8a43f445853dae89bdf64.jpg) | ![cam_left_wrist](release/assets/9749161008c6061c7ead2a84690f1d065ce34a2ff31a210a982237216c86670d.jpg) | ![cam_right_wrist](release/assets/32362b4c597b73d4402640c56e99f911106c2a9e18332d1aaeae7b241a323d15.jpg) |

### 实际监督目标

```text

{"after_state":{"confidence":null,"failure_reason":null,"held_by":{"left":null,"right":null},"objects":[{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"yellow_tray","pos_cm":[21.0,47.5,1.6],"stabilized_by":"none","zone":"center_transfer"},{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"red_obstacle","pos_cm":[21.0,47.5,3.2],"stabilized_by":"none","zone":"center_transfer"},{"grasp_part":null,"held_by":"none","major_axis":"upright","name":"green_cube","pos_cm":[21.3,47.0,7.8],"stabilized_by":"none","zone":"center_transfer"}],"predicted_outcome":null,"relations":[["red_obstacle","blocking","yellow_tray"]],"subtask":null},"execution_error":null,"failure_cause":null,"task_success":false}

```

候选动作：

```json

{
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
}

```

## 从失败状态执行恢复动作

`sim-recovery:3e1be20b45355834c1d53dba60e47fe6185941abb93805484728bdcd90e63819`

任务：Simultaneously pick up the blue cube with the left arm and the orange cube with the right arm, and place each cube into its color-matched bin.

来源域：`sim`；分区：`train`；类型：`slow_perturbation_replan`；审核：`pending`。

### BEFORE

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/821522f8a021dfbd2a27744ffc3b03989b6c11ab3fb7bf4bea1a58f8fe70a701.jpg) | ![cam_low](release/assets/d8ca29111ea9c5447b9e3f76171345525425b53b3c9fd5d384cbaaf78bf9de6d.jpg) | ![cam_left_wrist](release/assets/9635c8eb5cb6c9d4d5020d873e0abf91f38c478aa6527366fefb883daad217fe.jpg) | ![cam_right_wrist](release/assets/95a94bc7e6d395b40aaae9fec36257417043af2927d724bca77c551b78ee64c9.jpg) |

### AFTER

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/36e349cebad7e9f992ecd954d094f8550d8f529fde24622270394ae4baa9c30d.jpg) | ![cam_low](release/assets/a50fdfe8df2a6fa4bc630faefcc39815bde5097b62ee9695cc83f951580706de.jpg) | ![cam_left_wrist](release/assets/96a10ca2d757d66b4a463388b7c753b66489536ea0c3a77074b9fb7018dcbe62.jpg) | ![cam_right_wrist](release/assets/f162503daf2a52313425c97b02b44659d04b48d46714e95da16a266a7f5bec72.jpg) |

### 实际监督目标

```text

<think>Execute this 3-step synchronized command block, then inspect the new observations before continuing.</think>
{"progress":"place(blue_bin)","steps":[{"left":["rotate roll +2.4","rotate pitch +0.5","rotate yaw +0.1","move x -0.02","move z +0.12"],"right":["wait"]},{"left":["rotate roll +6.8","rotate pitch +2.1","rotate yaw -2.3","move z -9.20","grip +25.12"],"right":["wait"]},{"left":["rotate roll -9.6","rotate pitch -2.3","rotate yaw +2.5","move z +9.00"],"right":["wait"]}]}

```

即时 AFTER 是恢复段 R 的末态；`task_success` 取恢复后续跑 C 的结果，不能把单段恢复末帧当作整个任务完成。
