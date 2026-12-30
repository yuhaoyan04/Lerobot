# 版本、归属与可移植性

核验日期 2026-12-30。保留原数据、代码和资产各自的来源与许可，不为整个混合仓库另作统一授权声明。

| 来源 | 版本、用途和归属 |
|---|---|
| [yuhaoyan04/Lerobot](https://github.com/yuhaoyan04/Lerobot/tree/700190076647497d6f1b7edf2fed5d601425b9d7) | 保留 7001900 已发布的 episode、审核批次、格式盘点、统一记录和验证工具。路径和文件清单不变 |
| [Anguo-star/wmLLM](https://github.com/Anguo-star/wmLLM/tree/677d9f6194edee8ae788e1d9aa5953aaffbbf9c1) | 工作区基线，沿用 FAST、动作编解码、本体配置与相关检查工具。SLOW、分叉实验及交接工具在此基础上迭代。更新的接口参考 [a30cf51](https://github.com/Anguo-star/wmLLM/tree/a30cf5122fd3d74c3a0aaab2bbed903caee740bc) |
| [FineART](https://huggingface.co/datasets/lerobot/FineART) | Scale AI 与 Hugging Face LeRobot，来源卡注明 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。处理含切段、帧抽取及缩放、动作编码、语义编排。原始资产归属不变。[本地数据卡](../production_batch_20261222/upstream_data_cards/FineART.md) |
| [Cosmos3-DROID](https://huggingface.co/datasets/nvidia/Cosmos3-DROID) | NVIDIA 转换的 DROID。统一批次含一条真机比较，来源卡标示 openmdw-1.1。[卡片快照](../production_batch_20261222/upstream_data_cards/Cosmos3-DROID.md) |
| [Trossen Robotics MJCF](https://github.com/TrossenRobotics/trossen_arm_mujoco/tree/77aba5d32654f17945f139e63310e7a3ac2cd4ab) | Stationary AI 机器人与相关资产。新增的 model.mjb 为基于该资产构建的 36743 适配场景，加入目标、容器、接触和控制配置，由 MuJoCo 3.3.7 编译。[随附 BSD 3-Clause 声明](../data/derived/FineART/slow-sft-v0.6/probe40/LICENSE.trossen) |
| [格式盘点](../all_formats_samples_20261222/README.md) | 各来源按自身条款使用。原生样例、工具调用和文本片段只用于格式检查，不自动继承 FineART 许可或训练资格 |

## 如何追溯

- [v0.6 输入锁](../schemas/slow/v0.6/pilot.lock.json) 固定综合样例、episode 索引、旧动作行和仿真执行记录。[manifest](../data/derived/FineART/slow-sft-v0.6/review/manifest.json) 保存源档案、转换代码和处理器摘要。相对原工作区，仅 source_index 路径和 UTC 构建时间不同。
- [新试验](../data/derived/FineART/slow-sft-v0.6/probe40/probe.json) 保存源组、父快照、模型、控制周期、动作、轨迹键和前后图。脚本 [probe_slow_layout_pair.py](../tools/simulation/probe_slow_layout_pair.py) 对应实跑构建器。[重放工具](../tools/simulation/replay_layout_pair.py) 直接核验已保存的四条控制。
- [几何锁](../configs/nanoastra_baseline/fineart_geometry.lock.json) 保留文件 URL 与 SHA-256。交付副本去掉原工作区的 local_snapshot 绝对路径，原锁摘要由 episode 和 manifest 保留。两份 JSON 文件本身摘要不同，不可用于替换旧档案验收签名。
- 批次身份与历史代码版本见 [12 月 22 日生产来源](../production_batch_20261222/provenance.json)。原始绝对路径是归档信息，读取发布图像应使用相对引用。新样本不覆盖原始 FineART，也没有把独立仿真标成真实反事实。
