# processed/llm_wm/fineart_fast

[返回全部来源和格式目录](../README.md)

格式：`本地派生格式 · 原生监督/事件/轨迹记录`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/fineart_fast/test/validation.jsonl",
  "locator": "line=1",
  "bytes": 2954320,
  "mtime_ns": 1796961106077633691
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### ../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_high.jpg

![实际媒体](../assets/cccc60fa0187f15e5053f13d0f6310c48654eed89d14e4cf90d5fb8275f22943.jpg)

### ../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_low.jpg

![实际媒体](../assets/2dba98e58e4d153da95612137a510d73bbc15e7813bf27da4f79b6bd35d4c057.jpg)

### ../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_left_wrist.jpg

![实际媒体](../assets/f0a3598e5ac929e9e62bf8ce2ca8bcd317ef73df8e60a1035cf41b942656d3da.jpg)

### ../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_right_wrist.jpg

![实际媒体](../assets/d1c1fba437e4e9ebece004c6c94ae009eba7174779459d3ff0adcdc1e92785d8.jpg)

## 实际字段与值

```json
{
  "messages": [
    {
      "role": "user",
      "content": "cam_high: <image>\ncam_low: <image>\ncam_left_wrist: <image>\ncam_right_wrist: <image>\n{\"action_profile\":{\"protocol_id\":\"ee_delta_mm_deg_v3\",\"profile_id\":\"fineart_trossen_v1\",\"encoding_profile_id\":\"fineart_standard_v1\"},\"task\":\"Pick & Place Mini bowls\",\"state\":{\"left\":{\"position_mm\":[3.55,662.08,185.04],\"quaternion_xyzw\":[-0.096602,0.041143,-0.702907,0.70349],\"carriage_mm\":3.24},\"right\":{\"position_mm\":[-8.84,250.89,193.87],\"quaternion_xyzw\":[0.059635,-0.013174,0.730104,0.680602],\"carriage_mm\":2.95}},\"history\":{\"availability\":\"no_verified_attempt_log\",\"recent_attempts\":[],\"older_summary\":null}}"
    },
    {
      "role": "assistant",
      "content": "{\"progress\":\"Return to Home Position\",\"steps\":[{\"left\":[\"move x +0.1\"],\"right\":[\"rotate roll -4.2\",\"rotate pitch +0.4\",\"rotate yaw -3.1\",\"move x +10.2\",\"move y +1.7\",\"move z -18.5\"]}]}"
    }
  ],
  "images": [
    "../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_high.jpg",
    "../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_low.jpg",
    "../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_left_wrist.jpg",
    "../../fineart_file_groups_7/runs/group-5/events/images/ep26215/f004618_cam_right_wrist.jpg"
  ]
}
```

[本条结构化检查记录](../records/processed_fineart_fast.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
