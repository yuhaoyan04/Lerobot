# FineART 36743 · 真机 SLOW ACT 动作监督

任务是把右侧大紫色骰子放入绿色容器。输入使用当前真机图像、任务和同帧双臂末端状态。末端位置、四元数和夹爪滑块位置由原始机器人状态及锁定的机器人几何计算。

![第一轮使用的真机图](images/real_00159.jpg)

首个窗口消费源动作帧 **[159, 179)**。下方是该窗口的完整输出监督。动作数值来自该真机片段的记录。

~~~text
<think>Locate the large purple die on the right. Raise and reposition the left wrist as the right arm starts the approach. Check alignment before closing. Lifting with open fingers could leave the die on the table.</think>
{"progress":"Put the right big violet dice into the green bin","steps":[{"left":["rotate roll -4.6","rotate pitch -1.8","move y -0.9","move z +21.3"],"right":["rotate roll +0.1","move z +0.3"]},{"left":["rotate roll -1.6","rotate pitch +2.3","rotate yaw -0.1","move y +0.1","move z +5.3"],"right":["wait"]},{"left":["rotate roll -0.1","rotate pitch +0.5","rotate yaw +1.8","move x +5.8","move y +0.9","move z +0.2"],"right":["rotate roll -0.1","rotate pitch -1.1","rotate yaw -0.2","move x +0.3","move y -0.3","move z +1.7"]},{"left":["rotate pitch +0.1","rotate yaw +3.2","move x +10.0","move y +2.1","move z +0.2"],"right":["rotate roll +2.6","rotate pitch -3.4","rotate yaw -0.5","move x +0.1","move y -2.0","move z +16.3","grip +0.01"]}]}
~~~

动作协议为 **ee_delta_mm_deg_v3**。双臂每步同步移动。位移按世界坐标轴以毫米表示，旋转用角度表示，夹爪以单侧滑块的相对毫米增量表示。第一步相对当前状态，后续步相对上一个解码目标。确认本轮执行结果后，可读取下一张当前图和本体状态。

## 完整轨迹与误差

第一枚的 **462 个 30 Hz 原始动作**连续覆盖在 **35 个控制窗口、138 个编码步**中，每窗至多四步。首窗含简短推演，其余窗口保存直接动作监督。每窗图片来自对应起始真机帧。源时间分配仅存于审计字段。

| 数值回读 | 末端位移最大误差 | 末端旋转最大误差 | 单侧夹爪滑块最大误差 |
| --- | --- | --- | --- |
| 编码节点 | 0.079 mm | 0.078° | 0.005 mm |
| 按源时间插值全路径 | 2.002 mm | 1.488° | 0.546 mm |

Qwen3.5-9B 文本分词实测首窗输出 333 token。全部控制窗最长输出 406 token，最长文本合计 743 token（含系统提示，另计图像编码和对话模板）。

这些误差是离线动作编解码对真机记录的运动学误差。控制器执行、逆运动学、碰撞与接触结果仍待闭环验证。已知的真机—仿真对齐限制保留在重放审计中。

## 样本与证据

- [首轮 SLOW ACT 样本 JSON](real_start_slow_act.json) · [完整动作窗口 JSONL](real_act_windows.jsonl)
- [逐窗误差、源帧与几何版本](real_act_windows_audit.json) · [30 Hz 原始动作数组](trajectories.npz)
- [五阶段仿真事实、反事实与恢复画面](real_start_slow.md) · [原始动作重放审计](../../source_action_replay_alignment.json)
- [wmLLM SLOW ACT 设计](https://github.com/Anguo-star/wmLLM/blob/10d6d7f5be673ff6bb7d8f87cc6760f6b3ac5edb/reports/nanoastra_fineart_semantic_world_model_roadmap.html#design)
