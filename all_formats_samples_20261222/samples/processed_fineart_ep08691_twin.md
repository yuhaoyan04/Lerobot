# processed/llm_wm/fineart_ep08691_twin

[返回全部来源和格式目录](../README.md)

格式：`JSON TaskSpec · 本地重放场景描述`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/fineart_ep08691_twin/replay_twin_episode.json",
  "locator": "row=0",
  "bytes": 10324,
  "mtime_ns": 1797073610875594944
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "episode_index": 8691,
  "frames": {
    "source_count": 20,
    "preview": [
      443,
      455,
      464,
      473,
      486,
      489,
      517,
      528,
      539,
      548,
      554,
      560,
      564,
      578,
      580,
      585
    ],
    "truncated": true
  },
  "timestamps": {
    "source_count": 20,
    "preview": [
      14.766666412353516,
      15.166666984558105,
      15.466666221618652,
      15.766666412353516,
      16.200000762939453,
      16.299999237060547,
      17.233333587646484,
      17.600000381469727,
      17.96666717529297,
      18.266666412353516,
      18.46666717529297,
      18.66666603088379,
      18.799999237060547,
      19.266666412353516,
      19.33333396911621,
      19.5
    ],
    "truncated": true
  },
  "q14_start": [
    0.3084229826927185,
    0.20237277448177338,
    0.10929274559020996,
    0.33111804723739624,
    -0.006294346414506435,
    -0.1817730963230133,
    0.009272927418351173,
    0.7295719981193542,
    1.1164840459823608,
    0.6603413820266724,
    -1.1315492391586304,
    0.24577541649341583,
    1.6996643543243408,
    0.02236330695450306
  ],
  "q14_end": [
    0.308041512966156,
    0.20275425910949707,
    0.10891126841306686,
    0.27500826120376587,
    -0.11959258466959,
    -0.27027541399002075,
    0.009269589558243752,
    -0.052221253514289856,
    0.8851741552352905,
    0.5018310546875,
    -0.08647913485765457,
    0.4356743097305298,
    0.441541463136673,
    0.025494392961263657
  ],
  "compiled_ee_delta_cm": {
    "progress": "Pick up the yellow block with the right arm and place it into the right sorting bin.",
    "steps": {
      "source_count": 19,
      "preview": [
        {
          "left": [
            "rotate yaw +0.1",
            "move x +0.02",
            "move y +0.01"
          ],
          "right": [
            "rotate roll +0.5",
            "rotate pitch +1.9",
            "rotate yaw -0.1",
            "move x -0.57",
            "move y +0.41",
            "move z -0.37",
            "grip +5.79"
          ]
        },
        {
          "left": [
            "move x +0.01",
            "move z -0.01"
          ],
          "right": [
            "rotate roll +3.4",
            "rotate pitch -1.1",
            "rotate yaw -16.7",
            "move x +2.12",
            "move y +0.63",
            "move z -0.86",
            "grip +4.07"
          ]
        },
        {
          "left": [
            "rotate roll +0.2",
            "move x -0.01",
            "move y -0.02",
            "move z -0.06"
          ],
          "right": [
            "rotate roll -8.5",
            "rotate pitch +0.3",
            "rotate yaw -5.3",
            "move x -0.04",
            "move y -1.11",
            "move z -2.55",
            "grip -0.09"
          ]
        },
        {
          "left": [
            "rotate roll +0.1",
            "move x +0.01",
            "move y -0.02",
            "move z -0.07"
          ],
          "right": [
            "rotate roll +0.5",
            "rotate pitch +1.4",
            "rotate yaw +0.1",
            "move x -1.75",
            "move y +1.93",
            "move z -2.58",
            "grip -0.09"
          ]
        },
        {
          "left": [
            "move y +0.01",
            "move z +0.02"
          ],
          "right": [
            "rotate roll +0.5",
            "rotate pitch -0.6",
            "rotate yaw -0.2",
            "move x -0.09",
            "move y +0.12",
            "move z -0.17",
            "grip -0.45"
          ]
        },
        {
          "left": [
            "rotate roll -0.2",
            "rotate pitch +0.3",
            "rotate yaw +0.2",
            "move x +0.07",
            "move y +0.03",
            "move z +0.02"
          ],
          "right": [
            "rotate roll +9.2",
            "rotate pitch -3.3",
            "rotate yaw +3.0",
            "move x -0.25",
            "move y +2.75",
            "move z +0.86",
            "grip -20.10"
          ]
        },
        {
          "left": [
            "rotate roll +0.2",
            "rotate pitch -0.3",
            "rotate yaw +0.2",
            "move x +0.05",
            "move y +0.01",
            "move z -0.02"
          ],
          "right": [
            "rotate roll +24.7",
            "rotate pitch -14.9",
            "rotate yaw +7.8",
            "move x +3.93",
            "move y +11.90",
            "move z +7.82",
            "grip +1.60"
          ]
        },
        {
          "left": [
            "rotate roll +0.2",
            "rotate pitch +0.2",
            "rotate yaw +0.6",
            "move x +0.21",
            "move y +0.04",
            "move z -0.11"
          ],
          "right": [
            "rotate roll +6.7",
            "rotate pitch -12.1",
            "rotate yaw +11.3",
            "move x +5.42",
            "move y +7.29",
            "move z +4.71",
            "grip -0.43"
          ]
        },
        {
          "left": [
            "rotate roll +2.0",
            "rotate pitch +0.7",
            "rotate yaw +0.1",
            "move x +0.08",
            "move y -0.18",
            "move z -0.92"
          ],
          "right": [
            "rotate roll +3.0",
            "rotate pitch -1.4",
            "rotate yaw +3.9",
            "move x +5.62",
            "move y +1.65",
            "move z +1.67",
            "grip -0.20"
          ]
        },
        {
          "left": [
            "rotate roll +2.8",
            "rotate pitch +0.9",
            "move x +0.05",
            "move y -0.21",
            "move z -1.27"
          ],
          "right": [
            "rotate roll -3.0",
            "rotate pitch -1.6",
            "rotate yaw -4.1",
            "move x +5.18",
            "move y -2.89",
            "move z +0.27",
            "grip -0.02"
          ]
        },
        {
          "left": [
            "rotate roll -0.5",
            "rotate pitch +1.4",
            "rotate yaw -0.2",
            "move z -0.02"
          ],
          "right": [
            "rotate roll +1.8",
            "rotate pitch -2.0",
            "rotate yaw -7.3",
            "move x +3.59",
            "move y -5.63",
            "move z +1.84",
            "grip +0.27"
          ]
        },
        {
          "left": [
            "rotate roll -0.2",
            "rotate pitch +0.1",
            "rotate yaw +1.2",
            "move x +0.36",
            "move y +0.14",
            "move z +0.08"
          ],
          "right": [
            "rotate roll -5.7",
            "rotate pitch -0.2",
            "rotate yaw -14.2",
            "move x +3.49",
            "move y -6.75",
            "move z -1.61",
            "grip +0.05"
          ]
        }
      ],
      "truncated": true
    }
  },
  "executed_steps": 19,
  "execution_error": null,
  "world_state_after": {
    "subtask": null,
    "held_by": {
      "left": null,
      "right": null
    },
    "relations": [
      [
        "yellow_cube",
        "inside",
        "right_bin"
      ]
    ],
    "predicted_outcome": null,
    "failure_reason": null,
    "confidence": null,
    "objects": [
      {
        "name": "yellow_cube",
        "zone": "far_right",
        "pos_cm": [
          24.0,
          19.8,
          -2.1
        ],
        "major_axis": "tipped_over",
        "held_by": "none",
        "grasp_part": null,
        "stabilized_by": "none"
      },
      {
        "name": "right_bin",
        "zone": "far_right",
        "pos_cm": [
          23.0,
          18.4,
          -1.4
        ],
        "major_axis": "upright",
        "held_by": "none",
        "grasp_part": null,
        "stabilized_by": "none"
      },
      {
        "name": "left_bin",
        "zone": "left",
        "pos_cm": [
          7.5,
          61.0,
          -1.4
        ],
        "major_axis": "upright",
        "held_by": "none",
        "grasp_part": null,
        "stabilized_by": "none"
      }
    ]
  }
}
```

[本条结构化检查记录](../records/processed_fineart_ep08691_twin.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
