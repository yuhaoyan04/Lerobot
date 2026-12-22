# 所有本地格式：真实样本检查目录

本目录补齐此前只展示 FineART/DROID 的覆盖缺口：按已盘点的 **47 个来源根目录**逐一列出，并对机器人、世界模型、工具对话、视觉问答、数学/编程及本地派生格式扩展抽样。

当前有 **112 个检查点、37 个格式/语义变体、69 个带真实图片的检查点**。状态：`empty_directory` 3；`metadata_only` 1；`quality_blocked` 1；`sampled` 107。

这里展示的是**从真实文件读取的原生样本/时间步**，不是将所有来源宣称为已转换、已审核的统一训练数据。全部 `training_export_allowed=false`；长字段明确截断，纯文本不配假图，缺失图片不拿别条替代。已有 147 条生产数据另见 [生产批次](../production_batch_20261222/README.md)。

来源根目录覆盖是对 sources.json 明确列出的抽样点检查，不代表扫描每个文件或审核每条记录；同一数据的发布镜像/派生版本不视为独立训练样本。图像编辑按已下载的 Arrow 和 JSON 多参考图两种实际格式抽样，不逐个重复实验目录。

[全部结构化抽样清单](sources.json) · [逐项读取状态](coverage.json) · [覆盖统计](validation.json)

## 原有 47 个来源逐项覆盖

| 本地来源根目录 | 实际抽样点 | 状态 |
| --- | --- | --- |
| lerobot/FineART | [fineart](samples/fineart.md) | sampled: 1 |
| nvidia/Cosmos3-DROID | [droid_failure](samples/droid_failure.md) · [droid_success](samples/droid_success.md) | sampled: 2 |
| nvidia/BridgeData2_LeRobot_v3 | [bridge](samples/bridge.md) | sampled: 1 |
| tencent/Hy-Embodied-0.5-VLA-Data | [hy_lance](samples/hy_lance.md) | sampled: 1 |
| SPAR-CPT-RoboDesk | [spar_cpt](samples/spar_cpt.md) | sampled: 1 |
| SPAR-SFT-RoboDesk | [spar_sft](samples/spar_sft.md) | sampled: 1 |
| SPAR-CoSFT-Sim | [cosft_calvin](samples/cosft_calvin.md) · [cosft_libero](samples/cosft_libero.md) · [cosft_robocasa](samples/cosft_robocasa.md) · [cosft_robodojo](samples/cosft_robodojo.md) · [cosft_robotwin2_clean](samples/cosft_robotwin2_clean.md) · [cosft_robotwin2_rand](samples/cosft_robotwin2_rand.md) | sampled: 6 |
| Fast-RUA-SFT-Action | [fast_rua](samples/fast_rua.md) | sampled: 1 |
| Fast-RUA-SFT-Action-Reasoning | [fast_rua_reason](samples/fast_rua_reason.md) | sampled: 1 |
| Robot-Use-Agent-SFTData | [robot_use](samples/robot_use.md) | quality_blocked: 1 |
| CaPtain-SFT-Data | [captain](samples/captain.md) · [captain_broken_refs](samples/captain_broken_refs.md) | sampled: 2 |
| Agent-as-Policy/agent-as-policy | [agent_policy](samples/agent_policy.md) · [agent_csv](samples/agent_csv.md) | sampled: 2 |
| OpenMOSS-Team/robocasa365-lerobot-v3.0 | [robocasa](samples/robocasa.md) | sampled: 1 |
| world_model/lerobot/metaworld_mt50 | [metaworld](samples/metaworld.md) | sampled: 1 |
| world_model/libero_no_noops | [libero_10](samples/libero_10.md) · [libero_90](samples/libero_90.md) · [libero_goal](samples/libero_goal.md) · [libero_object](samples/libero_object.md) · [libero_spatial](samples/libero_spatial.md) | sampled: 5 |
| world_model/lance-format | [lewm_lance_cube](samples/lewm_lance_cube.md) · [lewm_lance_pusht](samples/lewm_lance_pusht.md) · [lewm_lance_reacher](samples/lewm_lance_reacher.md) · [lewm_lance_tworoom](samples/lewm_lance_tworoom.md) | sampled: 4 |
| world_model/datasets | [empty_world_datasets](samples/empty_world_datasets.md) | empty_directory: 1 |
| world_model/quentinll | [hdf5_pusht](samples/hdf5_pusht.md) · [hdf5_reacher](samples/hdf5_reacher.md) · [hdf5_tworoom](samples/hdf5_tworoom.md) · [hdf5_cube](samples/hdf5_cube.md) | sampled: 4 |
| datasets/lewm-pusht | [empty_lewm_pusht](samples/empty_lewm_pusht.md) | empty_directory: 1 |
| lewm/datasets | [empty_lewm_datasets](samples/empty_lewm_datasets.md) | empty_directory: 1 |
| HoneyDataV2 | [honey](samples/honey.md) | sampled: 1 |
| vqa_benchmarks | [vqa_cv_bench](samples/vqa_cv_bench.md) · [vqa_erqa](samples/vqa_erqa.md) · [vqa_mmmu](samples/vqa_mmmu.md) | sampled: 3 |
| BAAI/TACO | [taco](samples/taco.md) | sampled: 1 |
| codeparrot/apps | [apps](samples/apps.md) | sampled: 1 |
| gsm8k | [gsm8k](samples/gsm8k.md) | sampled: 1 |
| openai/prm800k-main | [prm800k](samples/prm800k.md) | sampled: 1 |
| HuggingFaceH4/MATH-500 | [math500](samples/math500.md) | sampled: 1 |
| livecodebench | [livecodebench](samples/livecodebench.md) | sampled: 1 |
| image_editing | [image_edit_arrow](samples/image_edit_arrow.md) · [image_edit_json](samples/image_edit_json.md) | sampled: 2 |
| world_model/ContextWorld-action-strength-32k-v1 | [context_action-strength-32k-v1](samples/context_action-strength-32k-v1.md) | sampled: 1 |
| world_model/ContextWorld-action-strength-8k-v1 | [context_action-strength-8k-v1](samples/context_action-strength-8k-v1.md) | sampled: 1 |
| world_model/ContextWorld-benchmark-v1-hf | [context_benchmark-v1-hf](samples/context_benchmark-v1-hf.md) | sampled: 1 |
| world_model/ContextWorld-contact-friction-32k-v1 | [context_contact-friction-32k-v1](samples/context_contact-friction-32k-v1.md) | sampled: 1 |
| world_model/ContextWorld-cube-gripper-carry-10k-independent-v2 | [context_cube-gripper-carry-10k-independent-v2](samples/context_cube-gripper-carry-10k-independent-v2.md) | sampled: 1 |
| world_model/ContextWorld-cube-gripper-carry-32k-v1 | [context_cube-gripper-carry-32k-v1](samples/context_cube-gripper-carry-32k-v1.md) | sampled: 1 |
| world_model/ContextWorld-expanded-training-v1-hf | [context_expanded-training-v1-hf](samples/context_expanded-training-v1-hf.md) | sampled: 1 |
| world_model/ContextWorld-expanded-training-v1-hf-rc2 | [context_expanded-training-v1-hf-rc2](samples/context_expanded-training-v1-hf-rc2.md) | sampled: 1 |
| world_model/ContextWorld-motion-damping-32k-v1 | [context_motion-damping-32k-v1](samples/context_motion-damping-32k-v1.md) | sampled: 1 |
| world_model/ContextWorld-portal-exit-32k-coverage-v2 | [context_portal-exit-32k-coverage-v2](samples/context_portal-exit-32k-coverage-v2.md) | sampled: 1 |
| world_model/ContextWorld-portal-exit-32k-v1 | [context_portal-exit-32k-v1](samples/context_portal-exit-32k-v1.md) | sampled: 1 |
| world_model/ContextWorld-robot-arm-mass-32k-v1 | [context_robot-arm-mass-32k-v1](samples/context_robot-arm-mass-32k-v1.md) | sampled: 1 |
| world_model/ContextWorld-v1 | [context_v1](samples/context_v1.md) | sampled: 1 |
| world_model/ContextWorld-v1-full | [context_v1-full](samples/context_v1-full.md) · [context_npz](samples/context_npz.md) | sampled: 2 |
| world_model/ContextWorld-v3-hf | [context_v3-hf](samples/context_v3-hf.md) | sampled: 1 |
| nvidia/AceReason-1.1-SFT | [ace_arrow](samples/ace_arrow.md) | sampled: 1 |
| nvidia/Nemotron-Post-Training-v3 | [nemotron_3-nano-rl-training-blend](samples/nemotron_3-nano-rl-training-blend.md) · [nemotron_agentic-v1](samples/nemotron_agentic-v1.md) · [nemotron_instruction-following-chat-v1](samples/nemotron_instruction-following-chat-v1.md) · [nemotron_math-proofs-v1](samples/nemotron_math-proofs-v1.md) · [nemotron_math-v2](samples/nemotron_math-v2.md) · [nemotron_rl-agentic-conversational-tool-use-pivot-v1](samples/nemotron_rl-agentic-conversational-tool-use-pivot-v1.md) · [nemotron_rl-agentic-function-calling-pivot-v1](samples/nemotron_rl-agentic-function-calling-pivot-v1.md) · [nemotron_rl-agentic-swe-pivot-v1](samples/nemotron_rl-agentic-swe-pivot-v1.md) · [nemotron_rl-identity-following-v1](samples/nemotron_rl-identity-following-v1.md) · [nemotron_rl-instruction-following-adversarial-v1](samples/nemotron_rl-instruction-following-adversarial-v1.md) · [nemotron_rl-instruction-following-calendar-v2](samples/nemotron_rl-instruction-following-calendar-v2.md) · [nemotron_rl-instruction-following-multiturnchat-v1](samples/nemotron_rl-instruction-following-multiturnchat-v1.md) · [nemotron_rl-reasoninggym-v1](samples/nemotron_rl-reasoninggym-v1.md) · [nemotron_rl-safety-v1](samples/nemotron_rl-safety-v1.md) · [nemotron_rl-super-training-blends](samples/nemotron_rl-super-training-blends.md) · [nemotron_rlhf-genrm-v1](samples/nemotron_rlhf-genrm-v1.md) · [nemotron_sft-agentic-v2](samples/nemotron_sft-agentic-v2.md) · [nemotron_sft-competitive-programming-v2](samples/nemotron_sft-competitive-programming-v2.md) · [nemotron_sft-instruction-following-chat-v2](samples/nemotron_sft-instruction-following-chat-v2.md) · [nemotron_sft-math-v3](samples/nemotron_sft-math-v3.md) · [nemotron_sft-multilingual-v1](samples/nemotron_sft-multilingual-v1.md) · [nemotron_sft-opencode-v1](samples/nemotron_sft-opencode-v1.md) · [nemotron_sft-swe-v2](samples/nemotron_sft-swe-v2.md) · [nemotron_sft-safety-v1](samples/nemotron_sft-safety-v1.md) · [nemotron_swe-v1](samples/nemotron_swe-v1.md) · [nemotron_science-v1](samples/nemotron_science-v1.md) · [nemotron_specializeddomains-finance-v1](samples/nemotron_specializeddomains-finance-v1.md) | sampled: 27 |
| nvidia/Nemotron-RL-coding-competitive_coding | [coding_parquet](samples/coding_parquet.md) | sampled: 1 |

## 按格式/语义找样本

| 格式与语义 | 实际样本 |
| --- | --- |
| LeRobot v3 · Parquet 状态/动作 + MP4 | [fineart](samples/fineart.md) |
| LeRobot v3 · Franka 分量状态 + MP4 | [droid_failure](samples/droid_failure.md) · [droid_success](samples/droid_success.md) |
| LeRobot v3 · WidowX XYZ/RPY + MP4 | [bridge](samples/bridge.md) |
| Lance · 双臂状态 + 内嵌三视角图像 | [hy_lance](samples/hy_lance.md) |
| SPAR BIN + DATA + NPY · 帧偏移/打包 token | [spar_cpt](samples/spar_cpt.md) |
| JSONL 多轮控制 · supervise 字段 + BIN 图像 | [spar_sft](samples/spar_sft.md) |
| Parquet · JSON 字符串多轮对话 + 内嵌图像 | [cosft_calvin](samples/cosft_calvin.md) · [cosft_libero](samples/cosft_libero.md) · [cosft_robocasa](samples/cosft_robocasa.md) · [cosft_robodojo](samples/cosft_robodojo.md) · [cosft_robotwin2_clean](samples/cosft_robotwin2_clean.md) · [cosft_robotwin2_rand](samples/cosft_robotwin2_rand.md) |
| JSONL 工具调用 + TAR 图像包 | [fast_rua](samples/fast_rua.md) · [fast_rua_reason](samples/fast_rua_reason.md) |
| JSONL robot_controller 多轮工具记录 + TAR 引用 | [robot_use](samples/robot_use.md) |
| JSONL 多模态问答/控制 + PNG 路径 | [captain](samples/captain.md) |
| Parquet · 实际前后证据 + 工具执行轨迹 | [agent_policy](samples/agent_policy.md) |
| LeRobot v3 · 仿真机器人轨迹 + MP4 | [robocasa](samples/robocasa.md) |
| LeRobot · Parquet 内嵌 PNG + 数值状态/动作 | [metaworld](samples/metaworld.md) |
| LeRobot v2 · 每集 Parquet + 每集 MP4 | [libero_10](samples/libero_10.md) · [libero_90](samples/libero_90.md) · [libero_goal](samples/libero_goal.md) · [libero_object](samples/libero_object.md) · [libero_spatial](samples/libero_spatial.md) |
| Lance · 单帧 pixels/action/observation | [lewm_lance_cube](samples/lewm_lance_cube.md) · [lewm_lance_pusht](samples/lewm_lance_pusht.md) · [lewm_lance_reacher](samples/lewm_lance_reacher.md) · [lewm_lance_tworoom](samples/lewm_lance_tworoom.md) |
| HDF5 · 连续轨迹数组 + episode offsets + RGB | [hdf5_pusht](samples/hdf5_pusht.md) · [hdf5_reacher](samples/hdf5_reacher.md) · [hdf5_tworoom](samples/hdf5_tworoom.md) · [hdf5_cube](samples/hdf5_cube.md) |
| 空数据目录/占位目录 | [empty_world_datasets](samples/empty_world_datasets.md) · [empty_lewm_pusht](samples/empty_lewm_pusht.md) · [empty_lewm_datasets](samples/empty_lewm_datasets.md) |
| Parquet · 分组 VQA/多份推理 + 内嵌 WebP | [honey](samples/honey.md) |
| Parquet · 视觉选择题 + 内嵌图像 | [vqa_cv_bench](samples/vqa_cv_bench.md) · [vqa_erqa](samples/vqa_erqa.md) · [vqa_mmmu](samples/vqa_mmmu.md) |
| Parquet · 编程题/多解/测试 | [taco](samples/taco.md) |
| JSONL · 编程问题/输入输出测试 | [apps](samples/apps.md) |
| Parquet · 数学题与答案 | [gsm8k](samples/gsm8k.md) |
| JSONL · 过程步骤/候选/rating | [prm800k](samples/prm800k.md) |
| JSONL · 数学题/解答 | [math500](samples/math500.md) |
| JSONL · 编程题/公开与压缩私有测试 | [livecodebench](samples/livecodebench.md) |
| Arrow IPC stream · 编辑指令 + 内嵌输入图 | [image_edit_arrow](samples/image_edit_arrow.md) |
| JSON 列表 · 多参考图路径与编辑指令 | [image_edit_json](samples/image_edit_json.md) |
| Arrow IPC · Hugging Face save_to_disk 推理数据 | [ace_arrow](samples/ace_arrow.md) |
| Parquet · RL 编程监督与测试 | [coding_parquet](samples/coding_parquet.md) |
| ContextWorld manifest → Lance · 隐变量/动作块/配对证据 | [context_action-strength-32k-v1](samples/context_action-strength-32k-v1.md) · [context_action-strength-8k-v1](samples/context_action-strength-8k-v1.md) · [context_benchmark-v1-hf](samples/context_benchmark-v1-hf.md) · [context_contact-friction-32k-v1](samples/context_contact-friction-32k-v1.md) · [context_cube-gripper-carry-10k-independent-v2](samples/context_cube-gripper-carry-10k-independent-v2.md) · [context_cube-gripper-carry-32k-v1](samples/context_cube-gripper-carry-32k-v1.md) · [context_expanded-training-v1-hf](samples/context_expanded-training-v1-hf.md) · [context_expanded-training-v1-hf-rc2](samples/context_expanded-training-v1-hf-rc2.md) · [context_motion-damping-32k-v1](samples/context_motion-damping-32k-v1.md) · [context_portal-exit-32k-coverage-v2](samples/context_portal-exit-32k-coverage-v2.md) · [context_portal-exit-32k-v1](samples/context_portal-exit-32k-v1.md) · [context_robot-arm-mass-32k-v1](samples/context_robot-arm-mass-32k-v1.md) · [context_v1](samples/context_v1.md) · [context_v1-full](samples/context_v1-full.md) · [context_v3-hf](samples/context_v3-hf.md) |
| JSONL/Parquet · 后训练/工具/偏好任务（按原字段） | [nemotron_3-nano-rl-training-blend](samples/nemotron_3-nano-rl-training-blend.md) · [nemotron_agentic-v1](samples/nemotron_agentic-v1.md) · [nemotron_instruction-following-chat-v1](samples/nemotron_instruction-following-chat-v1.md) · [nemotron_math-proofs-v1](samples/nemotron_math-proofs-v1.md) · [nemotron_math-v2](samples/nemotron_math-v2.md) · [nemotron_rl-agentic-conversational-tool-use-pivot-v1](samples/nemotron_rl-agentic-conversational-tool-use-pivot-v1.md) · [nemotron_rl-agentic-function-calling-pivot-v1](samples/nemotron_rl-agentic-function-calling-pivot-v1.md) · [nemotron_rl-agentic-swe-pivot-v1](samples/nemotron_rl-agentic-swe-pivot-v1.md) · [nemotron_rl-identity-following-v1](samples/nemotron_rl-identity-following-v1.md) · [nemotron_rl-instruction-following-adversarial-v1](samples/nemotron_rl-instruction-following-adversarial-v1.md) · [nemotron_rl-instruction-following-calendar-v2](samples/nemotron_rl-instruction-following-calendar-v2.md) · [nemotron_rl-instruction-following-multiturnchat-v1](samples/nemotron_rl-instruction-following-multiturnchat-v1.md) · [nemotron_rl-reasoninggym-v1](samples/nemotron_rl-reasoninggym-v1.md) · [nemotron_rl-safety-v1](samples/nemotron_rl-safety-v1.md) · [nemotron_rl-super-training-blends](samples/nemotron_rl-super-training-blends.md) · [nemotron_rlhf-genrm-v1](samples/nemotron_rlhf-genrm-v1.md) · [nemotron_sft-agentic-v2](samples/nemotron_sft-agentic-v2.md) · [nemotron_sft-competitive-programming-v2](samples/nemotron_sft-competitive-programming-v2.md) · [nemotron_sft-instruction-following-chat-v2](samples/nemotron_sft-instruction-following-chat-v2.md) · [nemotron_sft-math-v3](samples/nemotron_sft-math-v3.md) · [nemotron_sft-multilingual-v1](samples/nemotron_sft-multilingual-v1.md) · [nemotron_sft-opencode-v1](samples/nemotron_sft-opencode-v1.md) · [nemotron_sft-swe-v2](samples/nemotron_sft-swe-v2.md) · [nemotron_sft-safety-v1](samples/nemotron_sft-safety-v1.md) · [nemotron_swe-v1](samples/nemotron_swe-v1.md) · [nemotron_science-v1](samples/nemotron_science-v1.md) · [nemotron_specializeddomains-finance-v1](samples/nemotron_specializeddomains-finance-v1.md) |
| 本地派生格式 · 原生监督/事件/轨迹记录 | [processed_bimanual_causal_v1](samples/processed_bimanual_causal_v1.md) · [processed_bimanual_causal_v2](samples/processed_bimanual_causal_v2.md) · [processed_dual_bin_sort_v1](samples/processed_dual_bin_sort_v1.md) · [processed_fineart_aligned](samples/processed_fineart_aligned.md) · [processed_fineart_arm_frame](samples/processed_fineart_arm_frame.md) · [processed_fineart_closed_loop](samples/processed_fineart_closed_loop.md) · [processed_fineart_events](samples/processed_fineart_events.md) · [processed_fineart_fast](samples/processed_fineart_fast.md) · [processed_fineart_recovery](samples/processed_fineart_recovery.md) · [processed_fineart_semantic](samples/processed_fineart_semantic.md) · [processed_fineart_transitions](samples/processed_fineart_transitions.md) · [processed_hy_umi](samples/processed_hy_umi.md) · [processed_hy_umi_aligned](samples/processed_hy_umi_aligned.md) · [processed_hy_umi_events](samples/processed_hy_umi_events.md) · [processed_hy_umi_transitions](samples/processed_hy_umi_transitions.md) |
| JSON TaskSpec · 本地重放场景描述 | [processed_fineart_ep08691_twin](samples/processed_fineart_ep08691_twin.md) |
| JSON/TXT · 数据分组索引（非训练样本） | [processed_fineart_file_groups_7](samples/processed_fineart_file_groups_7.md) |
| NPZ · 轨迹/动作/观测数组 | [context_npz](samples/context_npz.md) |
| JSONL 视觉 QA · 原始失效图片引用示例 | [captain_broken_refs](samples/captain_broken_refs.md) |
| CSV · 图像裁剪与映射标注表 | [agent_csv](samples/agent_csv.md) |

## 所有检查点（包括本地派生数据）

| 来源/变体 | 状态 | 图像数 | 原始样本及字段 |
| --- | --- | ---: | --- |
| lerobot/FineART | sampled | 4 | [查看 Markdown](samples/fineart.md) |
| nvidia/Cosmos3-DROID/failure | sampled | 3 | [查看 Markdown](samples/droid_failure.md) |
| nvidia/Cosmos3-DROID/success | sampled | 3 | [查看 Markdown](samples/droid_success.md) |
| nvidia/BridgeData2_LeRobot_v3 | sampled | 4 | [查看 Markdown](samples/bridge.md) |
| tencent/Hy-Embodied-0.5-VLA-Data | sampled | 3 | [查看 Markdown](samples/hy_lance.md) |
| SPAR-CPT-RoboDesk | sampled | 3 | [查看 Markdown](samples/spar_cpt.md) |
| SPAR-SFT-RoboDesk | sampled | 3 | [查看 Markdown](samples/spar_sft.md) |
| SPAR-CoSFT-Sim/calvin | sampled | 6 | [查看 Markdown](samples/cosft_calvin.md) |
| SPAR-CoSFT-Sim/libero | sampled | 6 | [查看 Markdown](samples/cosft_libero.md) |
| SPAR-CoSFT-Sim/robocasa | sampled | 6 | [查看 Markdown](samples/cosft_robocasa.md) |
| SPAR-CoSFT-Sim/robodojo | sampled | 6 | [查看 Markdown](samples/cosft_robodojo.md) |
| SPAR-CoSFT-Sim/robotwin2_clean | sampled | 6 | [查看 Markdown](samples/cosft_robotwin2_clean.md) |
| SPAR-CoSFT-Sim/robotwin2_rand | sampled | 6 | [查看 Markdown](samples/cosft_robotwin2_rand.md) |
| Fast-RUA-SFT-Action | sampled | 3 | [查看 Markdown](samples/fast_rua.md) |
| Fast-RUA-SFT-Action-Reasoning | sampled | 2 | [查看 Markdown](samples/fast_rua_reason.md) |
| Robot-Use-Agent-SFTData | quality_blocked | 0 | [查看 Markdown](samples/robot_use.md) |
| CaPtain-SFT-Data | sampled | 6 | [查看 Markdown](samples/captain.md) |
| Agent-as-Policy/agent-as-policy | sampled | 2 | [查看 Markdown](samples/agent_policy.md) |
| OpenMOSS-Team/robocasa365-lerobot-v3.0 | sampled | 3 | [查看 Markdown](samples/robocasa.md) |
| world_model/lerobot/metaworld_mt50 | sampled | 1 | [查看 Markdown](samples/metaworld.md) |
| world_model/libero_no_noops/libero_10_no_noops_1.0.0_lerobot | sampled | 2 | [查看 Markdown](samples/libero_10.md) |
| world_model/libero_no_noops/libero_90_no_noops_lerobot | sampled | 2 | [查看 Markdown](samples/libero_90.md) |
| world_model/libero_no_noops/libero_goal_no_noops_1.0.0_lerobot | sampled | 2 | [查看 Markdown](samples/libero_goal.md) |
| world_model/libero_no_noops/libero_object_no_noops_1.0.0_lerobot | sampled | 2 | [查看 Markdown](samples/libero_object.md) |
| world_model/libero_no_noops/libero_spatial_no_noops_1.0.0_lerobot | sampled | 2 | [查看 Markdown](samples/libero_spatial.md) |
| world_model/lance-format/LeWorldModel/lewm_cube | sampled | 1 | [查看 Markdown](samples/lewm_lance_cube.md) |
| world_model/lance-format/LeWorldModel/lewm_pusht | sampled | 1 | [查看 Markdown](samples/lewm_lance_pusht.md) |
| world_model/lance-format/LeWorldModel/lewm_reacher | sampled | 1 | [查看 Markdown](samples/lewm_lance_reacher.md) |
| world_model/lance-format/LeWorldModel/lewm_tworoom | sampled | 1 | [查看 Markdown](samples/lewm_lance_tworoom.md) |
| world_model/quentinll/pusht | sampled | 1 | [查看 Markdown](samples/hdf5_pusht.md) |
| world_model/quentinll/reacher | sampled | 1 | [查看 Markdown](samples/hdf5_reacher.md) |
| world_model/quentinll/tworoom | sampled | 1 | [查看 Markdown](samples/hdf5_tworoom.md) |
| world_model/quentinll/cube | sampled | 1 | [查看 Markdown](samples/hdf5_cube.md) |
| world_model/datasets | empty_directory | 0 | [查看 Markdown](samples/empty_world_datasets.md) |
| datasets/lewm-pusht | empty_directory | 0 | [查看 Markdown](samples/empty_lewm_pusht.md) |
| lewm/datasets | empty_directory | 0 | [查看 Markdown](samples/empty_lewm_datasets.md) |
| HoneyDataV2 | sampled | 1 | [查看 Markdown](samples/honey.md) |
| vqa_benchmarks/cv_bench | sampled | 1 | [查看 Markdown](samples/vqa_cv_bench.md) |
| vqa_benchmarks/erqa | sampled | 1 | [查看 Markdown](samples/vqa_erqa.md) |
| vqa_benchmarks/mmmu | sampled | 1 | [查看 Markdown](samples/vqa_mmmu.md) |
| BAAI/TACO | sampled | 0 | [查看 Markdown](samples/taco.md) |
| codeparrot/apps | sampled | 0 | [查看 Markdown](samples/apps.md) |
| gsm8k | sampled | 0 | [查看 Markdown](samples/gsm8k.md) |
| openai/prm800k-main | sampled | 0 | [查看 Markdown](samples/prm800k.md) |
| HuggingFaceH4/MATH-500 | sampled | 0 | [查看 Markdown](samples/math500.md) |
| livecodebench | sampled | 0 | [查看 Markdown](samples/livecodebench.md) |
| image_editing/omnicontext | sampled | 1 | [查看 Markdown](samples/image_edit_arrow.md) |
| image_editing/multiref | sampled | 1 | [查看 Markdown](samples/image_edit_json.md) |
| nvidia/AceReason-1.1-SFT | sampled | 0 | [查看 Markdown](samples/ace_arrow.md) |
| nvidia/Nemotron-RL-coding-competitive_coding | sampled | 0 | [查看 Markdown](samples/coding_parquet.md) |
| world_model/ContextWorld-action-strength-32k-v1 | sampled | 1 | [查看 Markdown](samples/context_action-strength-32k-v1.md) |
| world_model/ContextWorld-action-strength-8k-v1 | sampled | 1 | [查看 Markdown](samples/context_action-strength-8k-v1.md) |
| world_model/ContextWorld-benchmark-v1-hf | sampled | 1 | [查看 Markdown](samples/context_benchmark-v1-hf.md) |
| world_model/ContextWorld-contact-friction-32k-v1 | sampled | 1 | [查看 Markdown](samples/context_contact-friction-32k-v1.md) |
| world_model/ContextWorld-cube-gripper-carry-10k-independent-v2 | sampled | 1 | [查看 Markdown](samples/context_cube-gripper-carry-10k-independent-v2.md) |
| world_model/ContextWorld-cube-gripper-carry-32k-v1 | sampled | 1 | [查看 Markdown](samples/context_cube-gripper-carry-32k-v1.md) |
| world_model/ContextWorld-expanded-training-v1-hf | sampled | 1 | [查看 Markdown](samples/context_expanded-training-v1-hf.md) |
| world_model/ContextWorld-expanded-training-v1-hf-rc2 | sampled | 1 | [查看 Markdown](samples/context_expanded-training-v1-hf-rc2.md) |
| world_model/ContextWorld-motion-damping-32k-v1 | sampled | 1 | [查看 Markdown](samples/context_motion-damping-32k-v1.md) |
| world_model/ContextWorld-portal-exit-32k-coverage-v2 | sampled | 1 | [查看 Markdown](samples/context_portal-exit-32k-coverage-v2.md) |
| world_model/ContextWorld-portal-exit-32k-v1 | sampled | 1 | [查看 Markdown](samples/context_portal-exit-32k-v1.md) |
| world_model/ContextWorld-robot-arm-mass-32k-v1 | sampled | 1 | [查看 Markdown](samples/context_robot-arm-mass-32k-v1.md) |
| world_model/ContextWorld-v1 | sampled | 1 | [查看 Markdown](samples/context_v1.md) |
| world_model/ContextWorld-v1-full | sampled | 1 | [查看 Markdown](samples/context_v1-full.md) |
| world_model/ContextWorld-v3-hf | sampled | 1 | [查看 Markdown](samples/context_v3-hf.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-3-Nano-RL-Training-Blend | sampled | 0 | [查看 Markdown](samples/nemotron_3-nano-rl-training-blend.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-Agentic-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_agentic-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-Instruction-Following-Chat-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_instruction-following-chat-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-Math-Proofs-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_math-proofs-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-Math-v2 | sampled | 0 | [查看 Markdown](samples/nemotron_math-v2.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-agentic-conversational-tool-use-pivot-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Agentic-Function-Calling-Pivot-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-agentic-function-calling-pivot-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Agentic-SWE-Pivot-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-agentic-swe-pivot-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Identity-Following-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-identity-following-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Instruction-Following-Adversarial-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-instruction-following-adversarial-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Instruction-Following-Calendar-v2 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-instruction-following-calendar-v2.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Instruction-Following-MultiTurnChat-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-instruction-following-multiturnchat-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-ReasoningGym-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-reasoninggym-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Safety-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rl-safety-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RL-Super-Training-Blends | sampled | 0 | [查看 Markdown](samples/nemotron_rl-super-training-blends.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-RLHF-GenRM-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_rlhf-genrm-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Agentic-v2 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-agentic-v2.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Competitive-Programming-v2 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-competitive-programming-v2.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Instruction-Following-Chat-v2 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-instruction-following-chat-v2.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Math-v3 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-math-v3.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Multilingual-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-multilingual-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-OpenCode-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-opencode-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-SWE-v2 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-swe-v2.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Safety-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_sft-safety-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SWE-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_swe-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-Science-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_science-v1.md) |
| nvidia/Nemotron-Post-Training-v3/Nemotron-SpecializedDomains-Finance-v1 | sampled | 0 | [查看 Markdown](samples/nemotron_specializeddomains-finance-v1.md) |
| processed/llm_wm/bimanual_causal_v1 | sampled | 4 | [查看 Markdown](samples/processed_bimanual_causal_v1.md) |
| processed/llm_wm/bimanual_causal_v2 | sampled | 4 | [查看 Markdown](samples/processed_bimanual_causal_v2.md) |
| processed/llm_wm/dual_bin_sort_v1 | sampled | 4 | [查看 Markdown](samples/processed_dual_bin_sort_v1.md) |
| processed/llm_wm/fineart_aligned | sampled | 2 | [查看 Markdown](samples/processed_fineart_aligned.md) |
| processed/llm_wm/fineart_arm_frame | sampled | 3 | [查看 Markdown](samples/processed_fineart_arm_frame.md) |
| processed/llm_wm/fineart_closed_loop | sampled | 4 | [查看 Markdown](samples/processed_fineart_closed_loop.md) |
| processed/llm_wm/fineart_ep08691_twin | sampled | 0 | [查看 Markdown](samples/processed_fineart_ep08691_twin.md) |
| processed/llm_wm/fineart_events | sampled | 2 | [查看 Markdown](samples/processed_fineart_events.md) |
| processed/llm_wm/fineart_fast | sampled | 4 | [查看 Markdown](samples/processed_fineart_fast.md) |
| processed/llm_wm/fineart_file_groups_7 | metadata_only | 0 | [查看 Markdown](samples/processed_fineart_file_groups_7.md) |
| processed/llm_wm/fineart_recovery | sampled | 2 | [查看 Markdown](samples/processed_fineart_recovery.md) |
| processed/llm_wm/fineart_semantic | sampled | 4 | [查看 Markdown](samples/processed_fineart_semantic.md) |
| processed/llm_wm/fineart_transitions | sampled | 2 | [查看 Markdown](samples/processed_fineart_transitions.md) |
| processed/llm_wm/hy_umi | sampled | 3 | [查看 Markdown](samples/processed_hy_umi.md) |
| processed/llm_wm/hy_umi_aligned | sampled | 3 | [查看 Markdown](samples/processed_hy_umi_aligned.md) |
| processed/llm_wm/hy_umi_events | sampled | 3 | [查看 Markdown](samples/processed_hy_umi_events.md) |
| processed/llm_wm/hy_umi_transitions | sampled | 3 | [查看 Markdown](samples/processed_hy_umi_transitions.md) |
| world_model/ContextWorld-v1-full/trajectory_payload | sampled | 1 | [查看 Markdown](samples/context_npz.md) |
| CaPtain-SFT-Data/first_row_missing_media | sampled | 0 | [查看 Markdown](samples/captain_broken_refs.md) |
| Agent-as-Policy/agent-as-policy/crops | sampled | 0 | [查看 Markdown](samples/agent_csv.md) |

## 必须关注的质量边界

- `Robot-Use-Agent-SFTData` 的 robot_controller 标签记录混入项目讨论/协作日志，标为 `quality_blocked`；未重新公开无关工作对话。
- `empty_directory` 是实际存在但未发现 payload 的占位目录，不能假称抽到了样本。
- 图像路径失效、文件缺失或读取失败在各页和 coverage.json 明确记录；`sampled` 仅表示记录读取成功，不等于图片、动作语义或物理质量已验收。
- tool_calls、tool 返回、loss/supervised 字段、过程 rating、ground_truth 和隐藏物理参数各有不同语义，不能统一拼成可见模型输入；原始源码/工具内容仅展示，不执行。
- 原始测试/benchmark 分区及隐藏状态只作此次格式检查，不据此导出训练。机器人来源仍须核对对象、坐标、时钟、动作语义和可恢复共同起点，才可设计对应反事实。

当前有 3 个检查点存在原样本图片引用未解析，见以下入口。

[agent_policy](samples/agent_policy.md) · [image_edit_json](samples/image_edit_json.md) · [captain_broken_refs](samples/captain_broken_refs.md)

## 典型格式的实际图像

### lerobot/FineART

[原始字段、时间定位和适配检查](samples/fineart.md)

![该条真实样本](assets/ff8bdaf5159aaa6a30ad90cc3b5cce5d2dbb34453b7360434b4ab9f7e3905508.png)

### tencent/Hy-Embodied-0.5-VLA-Data

[原始字段、时间定位和适配检查](samples/hy_lance.md)

![该条真实样本](assets/ba5ece486136d227747d16af5f7a7577981e84357dc1a758407b031606a1ea40.jpg)

### SPAR-CPT-RoboDesk

[原始字段、时间定位和适配检查](samples/spar_cpt.md)

![该条真实样本](assets/9af947e7d9277016731a47b6245d9384aa39b74374ce5e9395144b6cecc919d3.jpg)

### SPAR-SFT-RoboDesk

[原始字段、时间定位和适配检查](samples/spar_sft.md)

![该条真实样本](assets/9af947e7d9277016731a47b6245d9384aa39b74374ce5e9395144b6cecc919d3.jpg)

### Fast-RUA-SFT-Action

[原始字段、时间定位和适配检查](samples/fast_rua.md)

![该条真实样本](assets/21ce1c3c974c2f55676cc6a56e8428824ea74faeb3f90ef242094ca5a680292d.jpg)

### SPAR-CoSFT-Sim/calvin

[原始字段、时间定位和适配检查](samples/cosft_calvin.md)

![该条真实样本](assets/a961d21652cd4e268ce7248affb3bacff7a72ebb9d0b1dd2490710a254868988.jpg)

### world_model/lerobot/metaworld_mt50

[原始字段、时间定位和适配检查](samples/metaworld.md)

![该条真实样本](assets/eeb71581068877bbaac4ca4c08439c3884f3e586cb8c8c6c96339876e3ebc242.png)

### world_model/lance-format/LeWorldModel/lewm_cube

[原始字段、时间定位和适配检查](samples/lewm_lance_cube.md)

![该条真实样本](assets/f3f98de711a8250622f8057a9e1276d67e125f7d7a379f9c45251026a1911980.jpg)

### world_model/quentinll/pusht

[原始字段、时间定位和适配检查](samples/hdf5_pusht.md)

![该条真实样本](assets/3d1ac4f36790ba83cf94741820c5ce50e9ede36391ed4be1951eabba5b344cb5.png)

### world_model/ContextWorld-action-strength-8k-v1

[原始字段、时间定位和适配检查](samples/context_action-strength-8k-v1.md)

![该条真实样本](assets/623f409eaef1feac5ca1c7c8e88c3b923193f8c14d6998fd9a5c7997c54ca829.jpg)

### HoneyDataV2

[原始字段、时间定位和适配检查](samples/honey.md)

![该条真实样本](assets/ec4922d50b53165b59593dd1131fc9193e172443be3805405e712ffb0c7d19e9.webp)

### image_editing/omnicontext

[原始字段、时间定位和适配检查](samples/image_edit_arrow.md)

![该条真实样本](assets/a063515caacb2be84e1085ab25df319f52c9625590547a661cdb70c15d1e4ce4.png)

## 再生成与核对

```bash
# 依赖见 requirements.txt，数据根目录可通过 WM_DATA_DIR 设置
python extract.py --resume
python build_index.py
python verify.py
```

媒体保留上游来源归属，不为不同数据源新增统一许可。二进制图片保持原字节；视频抽帧和 HDF5 RGB 数组编码为 PNG 并记录来源。没有下载整套数据或执行样本内命令。
