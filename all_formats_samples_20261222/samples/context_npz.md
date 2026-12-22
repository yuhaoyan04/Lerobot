# world_model/ContextWorld-v1-full/trajectory_payload

[返回全部来源和格式目录](../README.md)

格式：`NPZ · 轨迹/动作/观测数组`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "world_model/ContextWorld-v1-full/artifacts/evaluation/history3/hidden_passage_validation_v2/payloads/s42-e000-h3-hidden-hp-d030-left_to_right-v02.npz",
  "locator": "row=0",
  "bytes": 50189,
  "mtime_ns": 1784798052548982043
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.query_pixels.sample

![实际媒体](../assets/ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3.png)

## 实际字段与值

```json
{
  "query_pixels": {
    "shape": [
      224,
      224,
      3
    ],
    "dtype": "uint8",
    "sample": {
      "asset_ref": "assets/ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3.png",
      "sha256": "ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3",
      "size_wh": [
        224,
        1
      ],
      "label": "row.query_pixels.sample"
    }
  },
  "query_state": {
    "shape": [
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1
      ],
      "dtype": "float32",
      "values": [
        99.5
      ]
    }
  },
  "query_action": {
    "shape": [
      5,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          1.0,
          0.0
        ]
      ]
    }
  },
  "goal_pixels": {
    "shape": [
      224,
      224,
      3
    ],
    "dtype": "uint8",
    "sample": {
      "asset_ref": "assets/ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3.png",
      "sha256": "ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3",
      "size_wh": [
        224,
        1
      ],
      "label": "row.goal_pixels.sample"
    }
  },
  "goal_state": {
    "shape": [
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1
      ],
      "dtype": "float32",
      "values": [
        190.0
      ]
    }
  },
  "target_passable_pixels": {
    "shape": [
      224,
      224,
      3
    ],
    "dtype": "uint8",
    "sample": {
      "asset_ref": "assets/ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3.png",
      "sha256": "ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3",
      "size_wh": [
        224,
        1
      ],
      "label": "row.target_passable_pixels.sample"
    }
  },
  "target_passable_state": {
    "shape": [
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1
      ],
      "dtype": "float32",
      "values": [
        124.5
      ]
    }
  },
  "target_blocked_pixels": {
    "shape": [
      224,
      224,
      3
    ],
    "dtype": "uint8",
    "sample": {
      "asset_ref": "assets/ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3.png",
      "sha256": "ac7714178e84ddbdf3f5cebe6a682352189cdcf6bcdee490a922b9169fd1c9e3",
      "size_wh": [
        224,
        1
      ],
      "label": "row.target_blocked_pixels.sample"
    }
  },
  "target_blocked_state": {
    "shape": [
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1
      ],
      "dtype": "float32",
      "values": [
        99.5
      ]
    }
  },
  "observed_passable_history_pixels": {
    "shape": [
      3,
      224,
      224,
      3
    ],
    "dtype": "uint8",
    "sample": {
      "shape": [
        1,
        224,
        224,
        3
      ],
      "dtype": "uint8",
      "values": [
        {
          "source_count": 224,
          "preview": [
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            }
          ],
          "truncated": true
        }
      ]
    }
  },
  "observed_passable_history_states": {
    "shape": [
      3,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          98.0,
          43.0
        ]
      ]
    }
  },
  "observed_passable_action_blocks": {
    "shape": [
      3,
      5,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        5,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          [
            1.0,
            0.0
          ],
          [
            1.0,
            0.0
          ],
          [
            0.0,
            0.0
          ],
          [
            0.0,
            0.0
          ],
          [
            0.0,
            0.0
          ]
        ]
      ]
    }
  },
  "observed_blocked_history_pixels": {
    "shape": [
      3,
      224,
      224,
      3
    ],
    "dtype": "uint8",
    "sample": {
      "shape": [
        1,
        224,
        224,
        3
      ],
      "dtype": "uint8",
      "values": [
        {
          "source_count": 224,
          "preview": [
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            }
          ],
          "truncated": true
        }
      ]
    }
  },
  "observed_blocked_history_states": {
    "shape": [
      3,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          98.0,
          43.0
        ]
      ]
    }
  },
  "observed_blocked_action_blocks": {
    "shape": [
      3,
      5,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        5,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          [
            1.0,
            0.0
          ],
          [
            1.0,
            0.0
          ],
          [
            0.0,
            0.0
          ],
          [
            0.0,
            0.0
          ],
          [
            0.0,
            0.0
          ]
        ]
      ]
    }
  },
  "did_not_attempt_crossing_history_pixels": {
    "shape": [
      3,
      224,
      224,
      3
    ],
    "dtype": "uint8",
    "sample": {
      "shape": [
        1,
        224,
        224,
        3
      ],
      "dtype": "uint8",
      "values": [
        {
          "source_count": 224,
          "preview": [
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  255,
                  255,
                  255
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            },
            {
              "source_count": 224,
              "preview": [
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ],
                [
                  0,
                  0,
                  0
                ]
              ],
              "truncated": true
            }
          ],
          "truncated": true
        }
      ]
    }
  },
  "did_not_attempt_crossing_history_states": {
    "shape": [
      3,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          89.5,
          43.0
        ]
      ]
    }
  },
  "did_not_attempt_crossing_action_blocks": {
    "shape": [
      3,
      5,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        5,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          [
            1.0,
            0.0
          ],
          [
            1.0,
            0.0
          ],
          [
            0.0,
            0.0
          ],
          [
            0.0,
            0.0
          ],
          [
            0.0,
            0.0
          ]
        ]
      ]
    }
  },
  "did_not_attempt_crossing_history_raw_states": {
    "shape": [
      10,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          94.5,
          43.0
        ]
      ]
    }
  },
  "observed_passable_history_raw_states": {
    "shape": [
      10,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          103.0,
          43.0
        ]
      ]
    }
  },
  "observed_blocked_history_raw_states": {
    "shape": [
      10,
      2
    ],
    "dtype": "float32",
    "sample": {
      "shape": [
        1,
        2
      ],
      "dtype": "float32",
      "values": [
        [
          99.5,
          43.0
        ]
      ]
    }
  }
}
```

[本条结构化检查记录](../records/context_npz.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
