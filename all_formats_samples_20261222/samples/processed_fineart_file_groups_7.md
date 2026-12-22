# processed/llm_wm/fineart_file_groups_7

[返回全部来源和格式目录](../README.md)

格式：`JSON/TXT · 数据分组索引（非训练样本）`；读取状态：`metadata_only`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "processed/llm_wm/fineart_file_groups_7/groups.json",
  "locator": "row=0",
  "bytes": 749,
  "mtime_ns": 1796802077577085331
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "metadata": {
    "groups": [
      {
        "group": 0,
        "list": "group-0.txt",
        "files": 31,
        "frames": 26951083
      },
      {
        "group": 1,
        "list": "group-1.txt",
        "files": 30,
        "frames": 26455433
      },
      {
        "group": 2,
        "list": "group-2.txt",
        "files": 30,
        "frames": 26420879
      },
      {
        "group": 3,
        "list": "group-3.txt",
        "files": 30,
        "frames": 26397781
      },
      {
        "group": 4,
        "list": "group-4.txt",
        "files": 30,
        "frames": 26401298
      },
      {
        "group": 5,
        "list": "group-5.txt",
        "files": 30,
        "frames": 26454911
      },
      {
        "group": 6,
        "list": "group-6.txt",
        "files": 30,
        "frames": 26453115
      }
    ]
  },
  "not_a_training_sample": true
}
```

[本条结构化检查记录](../records/processed_fineart_file_groups_7.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
