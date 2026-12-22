# tencent/Hy-Embodied-0.5-VLA-Data

[返回全部来源和格式目录](../README.md)

格式：`Lance · 双臂状态 + 内嵌三视角图像`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "tencent/Hy-Embodied-0.5-VLA-Data/table_000/table_000.lance",
  "locator": "row=0"
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.observation_images_cam_high

![实际媒体](../assets/ba5ece486136d227747d16af5f7a7577981e84357dc1a758407b031606a1ea40.jpg)

### row.observation_images_cam_left_wrist

![实际媒体](../assets/89e503552a88e38019f680941de9b1813d3eedbf701182508bb1e1d13b4ffd6e.jpg)

### row.observation_images_cam_right_wrist

![实际媒体](../assets/9d73d0772d505caa190d83d9b299ed4f33d3843939ab57b3a5809c66b7deff13.jpg)

## 原生 Schema

```text
episode_index: int32
frame_index: int32
index: int64
timestamp: float
task_index: int32
observation_images_cam_high: binary
observation_images_cam_left_wrist: binary
observation_images_cam_right_wrist: binary
observation_state: fixed_size_list<item: float>[16]
  child 0, item: float
action: fixed_size_list<item: float>[2]
  child 0, item: float
```

## 实际字段与值

```json
{
  "episode_index": 0,
  "frame_index": 0,
  "index": 0,
  "timestamp": 0.0,
  "task_index": 992,
  "observation_images_cam_high": {
    "asset_ref": "assets/ba5ece486136d227747d16af5f7a7577981e84357dc1a758407b031606a1ea40.jpg",
    "sha256": "ba5ece486136d227747d16af5f7a7577981e84357dc1a758407b031606a1ea40",
    "size_wh": [
      424,
      240
    ],
    "label": "row.observation_images_cam_high"
  },
  "observation_images_cam_left_wrist": {
    "asset_ref": "assets/89e503552a88e38019f680941de9b1813d3eedbf701182508bb1e1d13b4ffd6e.jpg",
    "sha256": "89e503552a88e38019f680941de9b1813d3eedbf701182508bb1e1d13b4ffd6e",
    "size_wh": [
      424,
      240
    ],
    "label": "row.observation_images_cam_left_wrist"
  },
  "observation_images_cam_right_wrist": {
    "asset_ref": "assets/9d73d0772d505caa190d83d9b299ed4f33d3843939ab57b3a5809c66b7deff13.jpg",
    "sha256": "9d73d0772d505caa190d83d9b299ed4f33d3843939ab57b3a5809c66b7deff13",
    "size_wh": [
      424,
      240
    ],
    "label": "row.observation_images_cam_right_wrist"
  },
  "observation_state": [
    0.337212473154068,
    0.19519858062267303,
    -0.44496095180511475,
    0.769240140914917,
    0.36321914196014404,
    0.23775602877140045,
    0.4688427448272705,
    11.529245376586914,
    0.33349189162254333,
    -0.26151609420776367,
    -0.42492520809173584,
    0.28801316022872925,
    0.7811055183410645,
    0.5189812183380127,
    0.193858340382576,
    16.454639434814453
  ],
  "action": [
    11.529245376586914,
    16.454639434814453
  ]
}
```

[本条结构化检查记录](../records/hy_lance.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
