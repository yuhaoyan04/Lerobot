# image_editing/omnicontext

[返回全部来源和格式目录](../README.md)

格式：`Arrow IPC stream · 编辑指令 + 内嵌输入图`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "image_editing/omnicontext/data-00000-of-00002.arrow",
  "locator": "row=0",
  "bytes": 251509264,
  "mtime_ns": 1787519143254274915
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.input_images[0].bytes

![实际媒体](../assets/a063515caacb2be84e1085ab25df319f52c9625590547a661cdb70c15d1e4ce4.png)

## 原生 Schema

```text
task_type: string
instruction: string
input_images: list<item: struct<bytes: binary, path: string>>
  child 0, item: struct<bytes: binary, path: string>
      child 0, bytes: binary
      child 1, path: string
instruction_language: string
key: string
-- schema metadata --
huggingface: '{"info": {"features": {"task_type": {"dtype": "string", "_t' + 250
```

## 实际字段与值

```json
{
  "task_type": "single_character",
  "instruction": "He crouches in a dense, mist-laced forest, carefully examining a strange bioluminescent plant whose faint glow contrasts with the shifting golden sunlight filtering through the moving canopy above. As he jots notes into a weathered field journal with one hand, the other delicately lifts a translucent leaf with tweezers. Dewdrops cling to his sleeves, and a startled lizard scurries past his boots. Birds chirp overhead, their sounds echoing softly through the layered foliage, while dust motes swirl in the filtered light.",
  "input_images": [
    {
      "bytes": {
        "asset_ref": "assets/a063515caacb2be84e1085ab25df319f52c9625590547a661cdb70c15d1e4ce4.png",
        "sha256": "a063515caacb2be84e1085ab25df319f52c9625590547a661cdb70c15d1e4ce4",
        "size_wh": [
          767,
          1024
        ],
        "label": "row.input_images[0].bytes"
      },
      "path": null
    }
  ],
  "instruction_language": "en",
  "key": "21b9d0ae-bebf-4242-8e6e-e5637e4b86dd"
}
```

[本条结构化检查记录](../records/image_edit_arrow.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
