# SLOW v0.3：真实/仿真事件与任务关联合同

状态：review implementation。用户已确认设计方向；具体语义标签和物理数据尚未验收，未训练。本版增加事件目录与跨域关系，不替代v0.2决策/候选动作合同，也不意味着37条事件都是37条合格推理样本。

- [事件Schema](event.schema.json)、[任务关联Schema](task_link.schema.json)。
- 实现：`tools/data/slow_linked_contract.py`。
- 构建：`tools/data/build_linked_slow_review.py`。
- 校验与错误样本检查：`tools/data/check_linked_slow_review.py`。
- 样例：`data/derived/FineART/linked-slow-review-v0.3/`，仅36743一条源轨迹及已有模拟结果，不复制视频/Parquet。

## 三个独立状态

1. 数据结构合法、引用/时间正确。
2. 人工阶段/物体结果标签经审核。
3. 仿真物理质量、扰动稳定性和真实迁移经验证。

本轮只验证1。真实源标签未审核；仿真任务代理成功，但碰撞质量失败，继续blocked。设计获同意不会自动把标签或物理状态设为approved。

## 核心字段

| 字段 | 含义 |
|---|---|
| `domain` | `real`或`adapted_sim`，后者动作已重新规划，场景参数是设计/估计值 |
| `level` / `parent_id` | 任务与阶段独立记录，阶段通过父事件关联 |
| `span` | 动作半开区间、前后状态索引、实际时间、时钟及索引约定 |
| `storage` | 只读存储引用、数组列名、机器人状态切片、动作协议 |
| `action_lineage` | 源数据是否改变、执行目标是否改变；适配控制不得冒充源动作 |
| `evidence` | 文件、窄行/帧选择器、证据来源、可用时间与input/target/audit_only |
| `actual_outcome` | unknown或有依据的结果，带判定时间、范围和证据；任务末态结果不能复制给中间阶段 |
| `audit` | 人工审核、物理门、训练准入及阻塞原因；不进入模型输入 |
| `lineage` | 原episode/版本、源元数据hash、同族split分组；仿真器版本、初态ID、随机种子（不适用为null） |
| `branch` | 本轮必须为null；没有生成、执行或验证反事实分支 |

`scene_initial_state_id`是模型及初始化参考的标识，不是完整积分状态checkpoint。仿真pilot使用确定性生成，`random_seed=null`；不能凭此字段声称分支已具备精确续接能力。

## 时间、单位与索引

真实动作[a,b)对应`state[a]`与`state[b]`，时间是源episode秒。`observation.state`是记录参考，不能称已确认的独立传感器反馈。

原生模拟`states.npz`每行保存一次执行之后的状态：控制步[a,b)的前状态为`qpos[a-1]`，后状态为`qpos[b-1]`，时间为simulation秒。本目录任务/阶段都从settling之后开始，因此a>0；未伪造不存在的初始观测行。两域时间不能对齐或相减。

动作矩阵仍是14维：每臂6个旋转位置rad和1个单侧夹爪行程m。模拟完整qpos还包含物体/镜像关节，`robot_qpos_columns`按冻结MJB的关节名称验证，仅选择对应14维。完整物体状态仅audit_only，不能当机器人proprio输入。

源任务1的候选操作是[159,623)，语言提示范围是[159,621)。与任务2有2个动作步、3个观测边界重叠；保留这个事实，统一同族划分，不偷偷裁切。任务2、4阶段未定，不生成假阶段。

## 关系和训练视图

跨域关系仅支持任务层`task_related`：目标语义相近、对象对应仍是估计，状态及时间对齐均未验证。本轮禁止将关系改为state_aligned。四个真实任务、所有候选阶段、模拟事件共用同一split_group，split=review，scene_cluster尚未知。

`predict_review_only.json`仅展示“当前多视角帧/记录参考 + 给定动作计划 → 未来记录参考增量”的格式。已执行的未来动作被显式当成给定候选条件，不能冒充部署时模型已知的专家未来命令。目标仅是记录参考差值；物体结果null、loss mask=false，不强迫模型把缺失标注学成永远答unknown。

PREDICT输入不含后图、事后阶段标签、oracle、生成器或模拟参数。视频按已验证的当前PTS窄选择器引用，不向模型提供整段视频或Parquet供其读取未来。COMPARE可以在事后看前后图，但本轮未实现它的生产导出器。v0.2仍提供决策合同的参考；专家决策字段、CoT收益、完整状态分支和生产训练加载器都没有被假称完成。

默认训练筛选为空。真实事件是review_only，失败物理仿真是blocked；仅改人工审核字段不能绕过其余准入条件；伪造质量flag、篡改机器人列索引或把当前PTS换成未来帧会被校验器拒绝。

## 复现

在仓库根目录执行：

```bash
FINEART_LINKED_PYTHON=/opt/huawei/explorer-env/dataset/ag_data/wm_runtime/envs/fineart-mujoco-py310/bin/python
$FINEART_LINKED_PYTHON tools/data/build_linked_slow_review.py --out /tmp/linked_slow_review_new
$FINEART_LINKED_PYTHON tools/data/check_linked_slow_review.py --review /tmp/linked_slow_review_new
```

构建器拒绝写入非空输出目录，避免覆盖人工审核CSV。Schema自动写到本目录；历史v0.2不改。校验包含正例和17项故意破坏用例，只证明合同与输入隔离行为，不能代替标签/物理验收。
