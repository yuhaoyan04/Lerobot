# nvidia/Nemotron-Post-Training-v3/Nemotron-Math-Proofs-v1

[返回全部来源和格式目录](../README.md)

格式：`JSONL/Parquet · 后训练/工具/偏好任务（按原字段）`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-Post-Training-v3/Nemotron-Math-Proofs-v1/data/lean.jsonl",
  "locator": "line=1",
  "bytes": 29525155225,
  "mtime_ns": 1775125735135409966
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "problem": "Prove that there exists a polynomial $ P \\in \\mathbb{Z}[X] $ such that the number \n$$\n\\sqrt[2003]{5 - 2\\sqrt{6}} + \\sqrt[2003]{5 + 2\\sqrt{6}}\n$$\nis a root of $ P $.",
  "source": "aops",
  "formal_statement": "theorem problem_568570 :\n    ∃ P : Polynomial ℤ,\n      IsRoot (P.map (Int.castRingHom ℝ))\n        ((5 - 2 * Real.sqrt (6 : ℝ)) ^ (1 / (2003 : ℝ)) +\n          (5 + 2 * Real.sqrt (6 : ℝ)) ^ (1 / (2003 : ℝ))) := by sorry",
  "lean_header": "import Mathlib\nimport Aesop\nimport Mathlib\nset_option maxHeartbeats 0\nopen BigOperators Real Nat Topology Rat\nopen Polynomial",
  "url": null,
  "user_name": null,
  "user_url": null,
  "sft_line_number": null,
  "messages": [],
  "uuid": "b2ee7144-44aa-5d7f-8acc-812fae259c90",
  "used_in": [],
  "tools": [],
  "license": "cc-by-4.0"
}
```

[本条结构化检查记录](../records/nemotron_math-proofs-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
