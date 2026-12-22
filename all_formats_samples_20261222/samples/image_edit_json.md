# image_editing/multiref

[返回全部来源和格式目录](../README.md)

格式：`JSON 列表 · 多参考图路径与编辑指令`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "image_editing/multiref/combined1990.json",
  "locator": "row=0",
  "bytes": 900888,
  "mtime_ns": 1787518939204077339
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### compressed_images/imgur_i66Jq_001_5ax4AG8.jpg

![实际媒体](../assets/3b8525ddf1b90a5c9b260613c08ad0c0f0e29599b505704d92b33a7e06167be9.jpg)

## 读取问题

```json
{
  "notes": [
    {
      "unresolved_source_image_refs": [
        "compressed_images/imgur_i66Jq_002_829hMi7.png"
      ],
      "status": "media_missing_in_local_source"
    }
  ],
  "error": null
}
```

## 实际字段与值

```json
{
  "row_id": 0,
  "prompt": "Edit image <image2> by replacing the face in the helmet with the face from <image1>.",
  "image_path_mapping": {
    "image1": "compressed_images/imgur_i66Jq_001_5ax4AG8.jpg",
    "image2": "compressed_images/imgur_i66Jq_002_829hMi7.png"
  },
  "category": "Realistic",
  "sub_category": "Element Replacement"
}
```

[本条结构化检查记录](../records/image_edit_json.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
