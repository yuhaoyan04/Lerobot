# SPAR-CPT-RoboDesk

[返回全部来源和格式目录](../README.md)

格式：`SPAR BIN + DATA + NPY · 帧偏移/打包 token`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "SPAR-CPT-RoboDesk/shards/chunk_0000_agibotworld-beta__dualarm3cam_agibot/part-0000_metas.data",
  "locator": "row=0",
  "bytes": 30213857,
  "mtime_ns": 1797911823849810630
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### images_info[0][0], byte_offset=0

![实际媒体](../assets/9af947e7d9277016731a47b6245d9384aa39b74374ce5e9395144b6cecc919d3.jpg)

### images_info[1][0], byte_offset=755977

![实际媒体](../assets/ac1d156100250f33a5cd995d687b5396329257992b245ab962da0db5d1290b3c.jpg)

### images_info[2][0], byte_offset=1763267

![实际媒体](../assets/cd44714a09ff819ca01f53dba90596f54483a058285aed5f8fc50befa65710f4.jpg)

## 实际字段与值

```json
{
  "metadata": {
    "source": "agibotworld-beta",
    "embodiment_tag": "dualarm3cam_agibot",
    "images_info": [
      {
        "source_count": 27,
        "preview": [
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 0,
            "length": 29756,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 29756,
            "length": 31876,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 61632,
            "length": 32874,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 94506,
            "length": 28910,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 123416,
            "length": 27944,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 151360,
            "length": 27584,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 178944,
            "length": 27267,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 206211,
            "length": 28136,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 234347,
            "length": 26862,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 261209,
            "length": 26834,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 288043,
            "length": 28257,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 316300,
            "length": 26486,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          }
        ],
        "truncated": true
      },
      {
        "source_count": 27,
        "preview": [
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 755977,
            "length": 48056,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 804033,
            "length": 34191,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 838224,
            "length": 28840,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 867064,
            "length": 47578,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 914642,
            "length": 31499,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 946141,
            "length": 27585,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 973726,
            "length": 48138,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 1021864,
            "length": 33276,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 1055140,
            "length": 31066,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 1086206,
            "length": 47926,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 1134132,
            "length": 32005,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          },
          {
            "bin_path": "part-0000_frames.bin",
            "offset": 1166137,
            "length": 33046,
            "height": 320,
            "width": 448,
            "vit_token_num": 560,
            "image_token_num": 142,
            "is_video": false,
            "image_split": -1
          }
        ],
        "truncated": true
      },
      [
        {
          "bin_path": "part-0000_frames.bin",
          "offset": 1763267,
          "length": 21987,
          "height": 320,
          "width": 448,
          "vit_token_num": 560,
          "image_token_num": 142,
          "is_video": false,
          "image_split": -1
        },
        {
          "bin_path": "part-0000_frames.bin",
          "offset": 1785254,
          "length": 19527,
          "height": 320,
          "width": 448,
          "vit_token_num": 560,
          "image_token_num": 142,
          "is_video": false,
          "image_split": -1
        },
        {
          "bin_path": "part-0000_frames.bin",
          "offset": 1804781,
          "length": 23500,
          "height": 320,
          "width": 448,
          "vit_token_num": 560,
          "image_token_num": 142,
          "is_video": false,
          "image_split": -1
        }
      ]
    ],
    "row_bin_path": "part-0000_frames.bin",
    "row_bin_span": [
      0,
      1828281
    ],
    "expanded_len": 16384,
    "supervised_tokens": 3725,
    "task_types": [
      "subtask_multiturn",
      "subtask_multiturn",
      "multistep_waypoints"
    ]
  },
  "selected_frames": [
    {
      "bin_path": "part-0000_frames.bin",
      "offset": 0,
      "length": 29756,
      "height": 320,
      "width": 448,
      "vit_token_num": 560,
      "image_token_num": 142,
      "is_video": false,
      "image_split": -1
    },
    {
      "bin_path": "part-0000_frames.bin",
      "offset": 755977,
      "length": 48056,
      "height": 320,
      "width": 448,
      "vit_token_num": 560,
      "image_token_num": 142,
      "is_video": false,
      "image_split": -1
    },
    {
      "bin_path": "part-0000_frames.bin",
      "offset": 1763267,
      "length": 21987,
      "height": 320,
      "width": 448,
      "vit_token_num": 560,
      "image_token_num": 142,
      "is_video": false,
      "image_split": -1
    }
  ],
  "token_and_offset_arrays": {
    "part-0000_metas.data.offsets.npy": {
      "shape": [
        2943
      ],
      "dtype": "int64",
      "first_values": {
        "source_count": 32,
        "preview": [
          0,
          9869,
          20265,
          30709,
          41131,
          51038,
          61017,
          71496,
          81493,
          91484,
          101479,
          113004
        ],
        "truncated": true
      }
    },
    "part-0000_token_types.data.npy": {
      "shape": [
        2943,
        16384
      ],
      "dtype": "uint8",
      "first_values": {
        "source_count": 32,
        "preview": [
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31,
              31
            ],
            "truncated": true
          }
        ],
        "truncated": true
      }
    },
    "part-0000_tokens.data.npy": {
      "shape": [
        2943,
        16384
      ],
      "dtype": "int32",
      "first_values": {
        "source_count": 32,
        "preview": [
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              39664,
              264,
              11952,
              8869,
              13,
              1394,
              513
            ],
            "truncated": true
          },
          {
            "source_count": 16384,
            "preview": [
              248045,
              8678,
              198,
              2523,
              513,
              25074,
              264,
              11952,
              13,
              8618,
              2404,
              488
            ],
            "truncated": true
          }
        ],
        "truncated": true
      }
    }
  }
}
```

[本条结构化检查记录](../records/spar_cpt.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
