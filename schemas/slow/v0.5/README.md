# SLOW 分叉组视图 v0.5

一行对应一个 stage 的同初态分叉组。训练读取时先抽取 `fork_group_id`，再在组内展开两个候选，同组样本进入同一采样单元。`split_group` 保留 source episode 分组。当前三条属于试制数据，后续按实际场景和采集分组校验留出划分。

| 字段 | 使用方式 |
|---|---|
| `input.before` | 两路同步仿真 RGB、当前 14 维本体和速度、仿真时间 |
| `input.candidates[cid].controls_ref` | 等长的 30Hz 关节目标。读取 `路径:NPZ键` 为控制数值，路径相对当前 JSONL 目录 |
| `input.candidates[cid].after` | COMPARE 可用的结果观测。PREDICT 编译时省略该字段，schema 拒绝含该字段的输入 |
| `target[cid]` | PREDICT 提供 `after_state` 与 `transition`，COMPARE 提供 `transition` |
| `lineage.jsonl` | 对应源片段、父样本、共同积分状态、干预控制索引和候选角色，用于审核与分组 |

为每个候选构造提示时，取 `input.before`、stage 目标和该候选动作，COMPARE 加入它的 `after`。将 RGB 与动作路径解析为图像及动作张量。候选角色和特权快照不进入提示。输入的本体位置和动作单位依次是六维 rad、单侧夹爪滑轨 m，并按左、右臂排列。速度单位对应 rad/s 和 m/s。空间变化标签用 MuJoCo 世界坐标 XYZ、单位 m。带符号的框底间隙是物体底面高度减框底高度。

状态关系取实际仿真接触、位置、姿态或关节核验证据。双侧接触用 `bilateral_contact_with` 表示。单时刻接触不提供持续可靠夹持结论，因此 `held_by` 在接触时填 null。XY 包围盒与框底间隙的语义独立。复用 v0.4 的框底接触代理字段，尚未测量承载力。成功是当前 stage 的判据通过；`check_next` 是可复查的局部检测条件。若想确认错误动作能否恢复，需要从失败结果另起仿真并保存执行证据。

这版采用 wmLLM 规范建议的状态与前后变化结构，使用自己的扩展关系和局部失败细类。样本中的观测与标签来自适配仿真，控制接口保留执行时的 14D 目标。数据结构可供下游读取，Swift `messages+images` 转换与上游末端增量协议需要单独对接和验证。
