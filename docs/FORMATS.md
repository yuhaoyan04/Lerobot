# 样本格式、时间边界与接入

各目录的行数采用不同计数单位。下表中的键用于连接数据，不能作为模型判断分支好坏的特征。

| 系列 | 单位与关联键 | 读取方式 |
|---|---|---|
| [来源盘点](../all_formats_samples_20261222/records/fineart.json) | source_format_preview_v1，一次原生格式检查 | source_identity 指回源数据。保留受阻状态，禁止训练导出 |
| [分层档案](slow-format.md) | 一个 episode，按 operation、stage、分支和数组键下钻 | 目录内解析 RGB、NPZ 和 GIF。真机与仿真分别取时钟 |
| [四视角 v1](fineart_integrated_review_schema.md) | sample_id 连接 world_state_records，fork_group_id 连接 fork_groups | 图片相对 review_batch_v1。训练行、措辞候选和证据分开 |
| [统一记录](../production_batch_20261222/schema/wm_sample_v1.schema.json) | wm_sample_v1，record_id 连接候选，split.group_id 和 aliases 锁定分区 | assets 相对 release。读对应候选文件前检查 review 和 training_export_allowed |
| [短窗 v0.6](../schemas/slow/v0.6/README.md) | 一个对话，line 从 1 开始。evidence 连接一个或多个 window_id | 每条只含 messages 和 images，路径相对 sft.jsonl。元信息只出现在 lineage 和 trajectory |

## 实际字段与可见性

[六条完整模型输入和目标](SAMPLES.md) 来自原始行。程序读取例子如下。

```python
import json
from pathlib import Path

root = Path("data/derived/FineART/slow-sft-v0.6/review")
def read(name):
    return [json.loads(x) for x in (root / name).read_text(encoding="utf-8").splitlines()]

row = read("sft.jsonl")[436]
meta = read("lineage.jsonl")[436]
assert meta["line"] == 437
inputs = row["messages"][:2]
images = [root / name for name in row["images"]]
target = json.loads(row["messages"][-1]["content"])
index = {w["window_id"]: w for w in read("trajectory.jsonl")}
evidence = [index[k] for k in meta["evidence"]]
assert target["choice"] == "A" and len(evidence) == 2
```

- 训练只监督 assistant。模型用户消息末行是 JSON。ACT 与 RECOVER 需要生成持续时间，PREDICT 与 COMPARE 的候选本身包含时长。ROLLOUT2 后一窗由新的实测姿态重新作增量参考，不能把两窗直接拼成开环命令。
- 成功指当前阶段通过。接触、几何投影、框底支撑和稳定性须区分。仿真测量是标签证据，预测字段只描述模型应预测的量。任务文本和动作命令均不证明成功。
- v0.6 命令坐标为右基座原点、世界轴；末端和夹爪用 mm、旋转用度，四元数 xyzw。快照 pos_cm 以 cm 表示物体中心。轨迹 measurement 的距离量用 m。时间用 s，帧区间左闭右开。未提供的状态保持 null 或缺省，不能补零。
- 历史 v1 的 SLOW 对话可带简短 think 文本。v0.6 的监督目标是纯 JSON。控制时应解出动作字段并交给版本匹配的解析器。样例不提供真机执行授权。

## 相同名字下的不同任务

| 任务 | 旧统一批次 | v0.6 |
|---|---|---|
| compare / COMPARE | 事后解释，可读取 before 和 after，包含一条 DROID 记录 | 前向选择，只给当前帧和两个动作，分别预测后果后选择 |
| counterfactual_predict / PREDICT | 根据统一记录中的候选预测，分支引用指向 segments_ref | 当前四图和单个候选，标签包含物体位移、接触和局部失败码 |
| slow_perturbation_replan / RECOVER | R 段即时结果和后续 C 的 task_success 分开记录 | 输入截止失败末态，输出诊断、时间、纠错动作和检查条件 |

如需统一数据加载，可先采用 `{messages, images}` 外层，再在独立索引中保留来源版本、输入截止点、结果时间、机器人协议、任务、组和审核状态。此迁移为 `proposed`。当前没有把 DROID、SPAR、Lance 等来源自动转为 v0.6。其他格式适配先检查时戳、对齐、夹爪符号、相机顺序、姿态参考和缺失值。

## 历史合同

[0.2](../schemas/slow/v0.2/README.md) 定义决策和证据隔离，[0.3](../schemas/slow/v0.3/README.md) 把真机事实与仿真事件关联，[0.4](../schemas/slow/v0.4/README.md) 切为原子交互，[0.5](../schemas/slow/v0.5/README.md) 组织同初态组。旧文档内的试制路径属于历史工作区。v0.6 把组展开为有界可计量的对话，仍保留所有证据引用。版本号只在各自系列中排序。
