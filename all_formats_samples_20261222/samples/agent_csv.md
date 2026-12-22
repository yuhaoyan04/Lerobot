# Agent-as-Policy/agent-as-policy/crops

[返回全部来源和格式目录](../README.md)

格式：`CSV · 图像裁剪与映射标注表`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "Agent-as-Policy/agent-as-policy/crops/crops-b01.csv",
  "locator": "row=0",
  "bytes": 13333,
  "mtime_ns": 1796287212555315762
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "session_id": "20260904_155618_paper_pyramid_tools1_01",
  "task": "pyramid",
  "arms": "left",
  "camera_serial": "178B0DAE",
  "source_width": "1920",
  "source_height": "1080",
  "crop_x": "0",
  "crop_y": "0",
  "crop_w": "1184",
  "crop_h": "960",
  "basis": "task_arm_union",
  "margin_px": "200",
  "snap_px": "16",
  "n_clicks": "15",
  "n_pose_points": "57"
}
```

[本条结构化检查记录](../records/agent_csv.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
