# 真机起始输入 · 五阶段空间推演审核

**任务**　用右臂把右侧的大紫色骰子放进绿色容器，释放骰子并撤离回位。

![唯一使用的模型输入图像](images/real_00159.jpg)

真机源帧 **159**。14 维本体记录和图像引用同一时刻。

[完整 SLOW ACT 动作监督](real_start_slow_act.md)包含真机输入、简短推演和由示教动作编码的控制 JSON。

## 仿真分叉的语言摘要

靠近。张开右夹爪，移到骰子的抓取位置并对准，骰子保持静止。若横向偏离，夹爪离抓取点过远。退回偏移前的位置再对准。

抓取。闭夹并垂直抬升，骰子应随夹爪离开桌面。若张开夹爪抬臂，骰子留在桌上。下降重新对准，闭夹抬升并确认随动。

搬入。保持夹持，越过框边，进入框口后下降。若持物折返，骰子仍在框外。保持夹持重新搬入，确认骰子在框内并接近框底。

释放。将骰子降到框底后张开夹爪，由框底承托。若仍夹紧就抬臂，骰子会离开框底。重新降到框底后张开，确认骰子稳定且夹爪已分离。

回位。张开夹爪，退出框口并回位。若撤离后折返回框边，骰子仍在框里，机械臂没有回位。沿撤离路径继续回位，确认骰子留在框内。

## 仿真审核画面

下表用于核查语言监督的物理依据。训练输入仅使用上方真机起始图、任务和初始本体记录。

| 阶段 | 共同仿真起点 | 正常仿真结果 | 错误仿真结果 | 恢复仿真结果 |
| --- | --- | --- | --- | --- |
| 靠近 | ![共同仿真起点](images/ep36743_t1_approach_start.jpg) | ![正常仿真结果](images/ep36743_t1_approach_nominal.jpg) | ![错误仿真结果](images/ep36743_t1_approach_wrong_direction_wrong.jpg) | ![恢复仿真结果](images/ep36743_t1_approach_wrong_direction_repair.jpg) |
| 抓取 | ![共同仿真起点](images/ep36743_t1_grasp_start.jpg) | ![正常仿真结果](images/ep36743_t1_grasp_nominal.jpg) | ![错误仿真结果](images/ep36743_t1_grasp_no_close_wrong.jpg) | ![恢复仿真结果](images/ep36743_t1_grasp_no_close_repair.jpg) |
| 搬入 | ![共同仿真起点](images/ep36743_t1_insert_start.jpg) | ![正常仿真结果](images/ep36743_t1_insert_nominal.jpg) | ![错误仿真结果](images/ep36743_t1_insert_wrong_destination_wrong.jpg) | ![恢复仿真结果](images/ep36743_t1_insert_wrong_destination_repair.jpg) |
| 释放 | ![共同仿真起点](images/ep36743_t1_release_start.jpg) | ![正常仿真结果](images/ep36743_t1_release_nominal.jpg) | ![错误仿真结果](images/ep36743_t1_release_lift_before_release_wrong.jpg) | ![恢复仿真结果](images/ep36743_t1_release_lift_before_release_repair.jpg) |
| 回位 | ![共同仿真起点](images/ep36743_t1_return_start.jpg) | ![正常仿真结果](images/ep36743_t1_return_nominal.jpg) | ![错误仿真结果](images/ep36743_t1_return_reverse_after_withdrawal_wrong.jpg) | ![恢复仿真结果](images/ep36743_t1_return_reverse_after_withdrawal_repair.jpg) |

[真机示教 GIF](real_object_1.gif) · [抓取近景 GIF](grasp_fork.gif) · [五阶段完整轨迹与状态变化](object_1_sample.md)

## 验收

当前样例用于格式和仿真证据审核。原始关节动作重放未通过该场景的任务复现门槛，真机与仿真的物体轨迹误差待测。

本地 Qwen3.5-9B 分词器实测文本输入 136、输出 241 token。视觉编码和对话模板的开销另计。

[模型数据](real_start_slow_candidate.json) · [来源与准入状态](real_start_slow_audit.json) · [原始动作重放审计](../../source_action_replay_alignment.json)
