# nvidia/Nemotron-RL-coding-competitive_coding

[返回全部来源和格式目录](../README.md)

格式：`Parquet · RL 编程监督与测试`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-RL-coding-competitive_coding/data/train-00000-of-00011.parquet",
  "locator": "row=0",
  "bytes": 288937866,
  "mtime_ns": 1777017328975600255
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 原生 Schema

```text
responses_create_params: struct<input: list<element: struct<role: string, content: string>>>
  child 0, input: list<element: struct<role: string, content: string>>
      child 0, element: struct<role: string, content: string>
          child 0, role: string
          child 1, content: string
verifier_metadata: struct<unit_tests: struct<inputs: list<element: string>, outputs: list<element: string>>>
  child 0, unit_tests: struct<inputs: list<element: string>, outputs: list<element: string>>
      child 0, inputs: list<element: string>
          child 0, element: string
      child 1, outputs: list<element: string>
          child 0, element: string
hash_id: string
dataset: string
source: string
-- schema metadata --
huggingface: '{"info": {"features": {"responses_create_params": {"input":' + 479
```

## 实际字段与值

```json
{
  "responses_create_params": {
    "input": [
      {
        "role": "user",
        "content": "You are a helpful and harmless assistant. You should think step-by-step before responding to the instruction below.\n\nPlease use python programming language only.\n\nYou must use ```python for just the final solution code block with the following format:\n```python\n# Your code here\n```\n\nIt is lunch time for Mole. His friend, Marmot, prepared him a nice game for lunch.\n\nMarmot brought Mole n ordered piles of worms such that i-th pile contains a_{i} worms. He labeled all these worms with consecutive integers: worms in first pile are labeled with numbers 1 to a_1, worms in second pile are labeled with numbers a_1 + 1 to a_1 + a_2 and so on. See the example for a better understanding.\n\nMole can't eat all the worms (Marmot brought a lot) and, as we all know, Mole is blind, so Marmot tells him the labels of the best juicy worms. Marmot will only give Mole a worm if Mole says correctly in which pile this worm is contained.\n\nPoor Mole asks for your help. For all juicy worms said by Marmot, tell Mole the correct answers.\n\n\n-----Input-----\n\nThe first line contains a single integer n (1 ≤ n ≤ 10^5), the number of piles.\n\nThe second line contains n integers a_1, a_2, ..., a_{n} (1 ≤ a_{i} ≤ 10^3, a_1 + a_2 + ... + a_{n} ≤ 10^6), where a_{i} is the number of worms in the i-th pile.\n\nThe third line contains single integer m (1 ≤ m ≤ 10^5), the number of juicy worms said by Marmot.\n\nThe fourth line contains m integers q_1, q_2, ..., q_{m} (1 ≤ q_{i} ≤ a_1 + a_2 + ... + a_{n}), the labels of the juicy worms.\n\n\n-----Output-----\n\nPrint m lines to the standard output. The i-th line should contain an integer, representing the number of the pile where the worm labeled with the number q_{i} is.\n\n\n-----Examples-----\nInput\n5\n2 7 3 4 9\n3\n1 25 11\n\nOutput\n1\n5\n3\n\n\n\n-----Note-----\n\nFor the sample input:\n\n  The worms with labels from [1, 2] are in the first pile.  The worms with labels from [3, 9] are in the second pile.  The worms with labels from [10, 12] are in the third pile.  The worms with labels from [13, 16] are in the fourth pile.  The worms with labels from [17, 25] are in the fifth pile."
      }
    ]
  },
  "verifier_metadata": {
    "unit_tests": {
      "inputs": [
        "5\r\n2 7 3 4 9\r\n3\r\n1 25 11\r\n"
      ],
      "outputs": [
        "1\r\n5\r\n3\r\n"
      ]
    }
  },
  "hash_id": "fd52e18df463da29e06dab4545f6477b",
  "dataset": "open-r1/codeforces",
  "source": "codeforces"
}
```

[本条结构化检查记录](../records/coding_parquet.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
