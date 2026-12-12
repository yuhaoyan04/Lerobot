# FineART 36743 四视角反事实试点

36743 的完整任务仍有九次真机物体交互。本试点验证第一枚大骰子的抓取分叉和恢复，并为后五次缺少已验证仿真对象的真机交互各导出一个当前动作窗。

## 真机回退

每排为源视频同一时刻的四路画面。输出是来自原示教的双臂控制 JSON。

| 源帧与子任务 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| `ep36743_f02094_act`<br>Put the green dice into the green bin | ![cam_high](images/real_f02094_cam_high.jpg) | ![cam_low](images/real_f02094_cam_low.jpg) | ![cam_left_wrist](images/real_f02094_cam_left_wrist.jpg) | ![cam_right_wrist](images/real_f02094_cam_right_wrist.jpg) |
| `ep36743_f02442_act`<br>Put the violet dice into the green bin | ![cam_high](images/real_f02442_cam_high.jpg) | ![cam_low](images/real_f02442_cam_low.jpg) | ![cam_left_wrist](images/real_f02442_cam_left_wrist.jpg) | ![cam_right_wrist](images/real_f02442_cam_right_wrist.jpg) |
| `ep36743_f02646_act`<br>Put the red dice into the green bin | ![cam_high](images/real_f02646_cam_high.jpg) | ![cam_low](images/real_f02646_cam_low.jpg) | ![cam_left_wrist](images/real_f02646_cam_left_wrist.jpg) | ![cam_right_wrist](images/real_f02646_cam_right_wrist.jpg) |
| `ep36743_f02856_act`<br>Put the orange dice into the green bin | ![cam_high](images/real_f02856_cam_high.jpg) | ![cam_low](images/real_f02856_cam_low.jpg) | ![cam_left_wrist](images/real_f02856_cam_left_wrist.jpg) | ![cam_right_wrist](images/real_f02856_cam_right_wrist.jpg) |
| `ep36743_f03087_act`<br>Put the yellow dice into the green bin | ![cam_high](images/real_f03087_cam_high.jpg) | ![cam_low](images/real_f03087_cam_low.jpg) | ![cam_left_wrist](images/real_f03087_cam_left_wrist.jpg) | ![cam_right_wrist](images/real_f03087_cam_right_wrist.jpg) |

## 仿真抓取分叉及恢复

正例和负例共用同一个完整积分初态。两条候选的格式和时长相同。右爪先走错方向 65 mm 后仍然照常闭合与抬升。恢复输入取负例执行后的实际状态。

| 实际回放的状态 | 高位 | 低位 | 左腕 | 右腕 |
| --- | --- | --- | --- | --- |
| 共同起点<br>物体高度变化 0.0 mm | ![cam_high](images/sim_start_cam_high.jpg) | ![cam_low](images/sim_start_cam_low.jpg) | ![cam_left_wrist](images/sim_start_cam_left_wrist.jpg) | ![cam_right_wrist](images/sim_start_cam_right_wrist.jpg) |
| 事实末态，抓住并抬起<br>物体高度变化 125.5 mm | ![cam_high](images/sim_nominal_end_cam_high.jpg) | ![cam_low](images/sim_nominal_end_cam_low.jpg) | ![cam_left_wrist](images/sim_nominal_end_cam_left_wrist.jpg) | ![cam_right_wrist](images/sim_nominal_end_cam_right_wrist.jpg) |
| 反事实末态，空抓。也是恢复起点<br>物体高度变化 0.0 mm | ![cam_high](images/sim_negative_end_cam_high.jpg) | ![cam_low](images/sim_negative_end_cam_low.jpg) | ![cam_left_wrist](images/sim_negative_end_cam_left_wrist.jpg) | ![cam_right_wrist](images/sim_negative_end_cam_right_wrist.jpg) |
| 恢复末态，重新抓起<br>物体高度变化 125.6 mm | ![cam_high](images/sim_recovery_end_cam_high.jpg) | ![cam_low](images/sim_recovery_end_cam_low.jpg) | ![cam_left_wrist](images/sim_recovery_end_cam_left_wrist.jpg) | ![cam_right_wrist](images/sim_recovery_end_cam_right_wrist.jpg) |
| 事实继续到放下并回位<br>物体高度变化 3.9 mm | ![cam_high](images/sim_nominal_placed_cam_high.jpg) | ![cam_low](images/sim_nominal_placed_cam_low.jpg) | ![cam_left_wrist](images/sim_nominal_placed_cam_left_wrist.jpg) | ![cam_right_wrist](images/sim_nominal_placed_cam_right_wrist.jpg) |
| 恢复继续到放下并回位<br>物体高度变化 3.9 mm | ![cam_high](images/sim_recovery_placed_cam_high.jpg) | ![cam_low](images/sim_recovery_placed_cam_low.jpg) | ![cam_left_wrist](images/sim_recovery_placed_cam_left_wrist.jpg) | ![cam_right_wrist](images/sim_recovery_placed_cam_right_wrist.jpg) |

### 模型监督的实际输出

两条 PREDICT 行各只看到一条内联候选。下表后续阶段由原有仿真关节指令执行，用于核验恢复可接回整次交互。该续跑不充当本次的语言动作训练标签。

**ep36743_t1_grasp_act**

```text
<think>Close the aligned right jaws on the die and lift it vertically. Check that the die rises with the jaws.</think>
{"progress":null,"steps":[{"left":["wait"],"right":["move y +0.1"]},{"left":["wait"],"right":["grip -16.14"]},{"left":["wait"],"right":["move z +130.0"]}]}
```

**ep36743_t1_grasp_predict_a**

候选动作 `{"progress":null,"steps":[{"left":["wait"],"right":["move y +0.1"]},{"left":["wait"],"right":["grip -16.14"]},{"left":["wait"],"right":["move z +130.0"]}]}`

```text
{"outcome_category":"progressed","after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"right big violet die","zone":null,"pos_cm":[-12.7,39.4,13.9],"major_axis":null,"held_by":"right","grasp_part":null,"stabilized_by":"none"}]}}
```

**ep36743_t1_grasp_predict_b**

候选动作 `{"progress":null,"steps":[{"left":["wait"],"right":["move y -65.0"]},{"left":["wait"],"right":["grip -16.14"]},{"left":["wait"],"right":["move z +130.0"]}]}`

```text
{"outcome_category":"missed_grasp","after_state":{"object_frame":"fineart_trossen_world","objects":[{"name":"right big violet die","zone":null,"pos_cm":[-12.8,39.4,1.4],"major_axis":null,"held_by":"none","grasp_part":null,"stabilized_by":"none"}]}}
```

**ep36743_t1_grasp_recover**

```text
<think>The right jaw is closed above empty space while the die remains on the table. Reopen and align over the die, descend, close, and lift. Check that the die rises with the jaws.</think>
{"progress":null,"steps":[{"left":["wait"],"right":["move y +64.8","grip +16.15"]},{"left":["wait"],"right":["move z -127.7"]},{"left":["wait"],"right":["grip -16.14"]},{"left":["wait"],"right":["move z +130.0"]}]}
```

## 文件与审核边界

- [真机 FAST 四视角 JSONL](sft_chat_real.jsonl)保留五个原始动作标签。 [仿真四视角对话预览](sft_chat_sim_preview.jsonl)有 ACT、两条 PREDICT 和 RECOVER。
- [分叉索引](fork_groups.jsonl)关联一个正例、一个负例和一个恢复。 [物理证据](world_state_records.jsonl)另外保存终点图及状态转移。
- [执行报告](sim_grasp_run.json)和[轨迹](sim_grasp_trace.npz)记录完整检查点指纹、 30 Hz 控制与本体状态、抓取判据及恢复后的后续重放。原始示教与仿真时钟分别保留。
- 9 条输出全部通过四视角、同源分组和长度检查。 Qwen3.5 分词后的最长回答为 431 token。视觉和其他输入开销另计。
- 真机与仿真配备相同的 FineART Trossen 机器人坐标约定。动作位置用 mm，物体锚点用 cm。 机器人 FK 对齐仅验证运动学坐标转换，真机物体位姿和动力学迁移仍待验证。
- 当前只有一个 episode 的一个新格式分叉。模型看图与盲猜对照、不同场景的恢复稳健性及真实执行仍待验证。
- [上游数据指南](https://github.com/Anguo-star/wmLLM/blob/5f3aacf6f3eec4936da8a2f301b006f4d72ca235/reports/counterfactual_sim_data_guide.md) · [上游语义枚举](https://github.com/Anguo-star/wmLLM/blob/5f3aacf6f3eec4936da8a2f301b006f4d72ca235/configs/protocols/state/world_state_v1/schema.json)
