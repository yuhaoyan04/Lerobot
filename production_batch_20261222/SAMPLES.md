# 实际样本：Markdown 图文示例

全部数据来源和格式的样本检查请看 [全格式 Markdown 目录](../all_formats_samples_20261222/README.md)。本页仅为首批生产数据。

以下七条均来自已上传的实际记录，直接在 GitHub 的 Markdown 页面查看图片和对话。仅选非封存记录；全批待独立语义审核。仿真属于 `sim_internal`，不声明与 FineART 真机场景等价。

每个详情页包含前后多视角图像、原始 system/user 输入、完整 assistant 监督输出，以及覆盖门控和分支证据。前向任务的 AFTER 只供审核；DROID 比较任务明确以 BEFORE 和 AFTER 两组为输入。

| 示例 | 来源域 | 分区 | 详情 |
| --- | --- | --- | --- |
| FineART 真机 FAST | real | train | [完整图文与对话](examples/real_fast.md) |
| 仿真正常候选预测 | sim | validation | [完整图文与对话](examples/predict_nominal.md) |
| 同一起点的反事实预测 | sim | validation | [完整图文与对话](examples/predict_counterfactual.md) |
| SLOW Free 起始计划 | sim | validation | [完整图文与对话](examples/slow_free.md) |
| 同一动作的 SLOW Sim 计划 | sim | validation | [完整图文与对话](examples/slow_sim.md) |
| 从失败状态执行恢复 | sim | train | [完整图文与对话](examples/recovery.md) |
| DROID 真机前后比较 | real | validation | [完整图文与对话](examples/droid_compare.md) |

## FineART 真机 FAST

[完整输入、输出与证据](examples/real_fast.md) · `real:1f6eb3284325c9a689d7bdda50fcd90cb22c03abfce324cc5e8635640d17eb53`

当前图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/66b1c095215725271f1f0ebe41e3d4473214fdfac0a0d0fb4f75e8e8587e1024.jpg) | ![cam_low](release/assets/b1225066d7d2d4339fe5661a1e5e7f69b6e539bbe91c0695939285108d228038.jpg) | ![cam_left_wrist](release/assets/d5f8e9c40a56d028f63f7670fe7889e1ac9413490e3279df5fa9b672e2017d76.jpg) | ![cam_right_wrist](release/assets/513cda9d863661074f43951123ad4931fd026bd88d9350413eb72c877258f846.jpg) |

执行后图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/3b2d27abccdc56e9d5c414aca58e9fa7980424523075e1a209fdc9f4bdc0ec97.jpg) | ![cam_low](release/assets/45e84f7ff6918b58da4085a0ba9462b4d528d57087ccfdeba40923cdc5250487.jpg) | ![cam_left_wrist](release/assets/59e62be86d7878472f5f1d9c004ac43e1add0a69aff783b3fa28fdbbf11cf6fa.jpg) | ![cam_right_wrist](release/assets/454835fd76915527a85b0fdd8abae54d61a74f977f9aab4abdc0f41ec5c3dce1.jpg) |

```json
{
  "record_id": "real:1f6eb3284325c9a689d7bdda50fcd90cb22c03abfce324cc5e8635640d17eb53",
  "sample_type": "fast_continuation",
  "cot_style": "none",
  "counterfactual": "blocked",
  "task_success": null
}
```

## 仿真正常候选预测

[完整输入、输出与证据](examples/predict_nominal.md) · `sim:fd5d7b0b30d5a808a10830f9448fbd63d50abc83fbd9138670ae85cba12cc152`

当前图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

执行后图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/b47fc9bf69304be3b703eddf9bbf36f0b7085607eea599e603c1f0c489097ee7.jpg) | ![cam_low](release/assets/ac693f72442ebfaaa3db55092124af73fab32a7c9ad1bb50f022567439370227.jpg) | ![cam_left_wrist](release/assets/3d11d59c476b5a9b08cedaeae74da7ca9d7fb72b2eae53a7401594fc6d7539fa.jpg) | ![cam_right_wrist](release/assets/3424fc11f830aff4d20be291d5b701d90ed946460db50c4d64b0b6784c0455fa.jpg) |

```json
{
  "record_id": "sim:fd5d7b0b30d5a808a10830f9448fbd63d50abc83fbd9138670ae85cba12cc152",
  "sample_type": "counterfactual_predict",
  "cot_style": "none",
  "counterfactual": "allowed",
  "task_success": true
}
```

## 同一起点的反事实预测

[完整输入、输出与证据](examples/predict_counterfactual.md) · `sim:bf524d171994f4762b07690df5f89c289bb2273074d16c4f6e14e878496e30aa`

当前图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

执行后图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/09e24fe2e4372e30f341b4129205a9a55eb6fe2df27aa6095af685b2192b3ec8.jpg) | ![cam_low](release/assets/1b2a095e9e2747174c098c5d02d7dcd332ade3d75db8a43f445853dae89bdf64.jpg) | ![cam_left_wrist](release/assets/9749161008c6061c7ead2a84690f1d065ce34a2ff31a210a982237216c86670d.jpg) | ![cam_right_wrist](release/assets/32362b4c597b73d4402640c56e99f911106c2a9e18332d1aaeae7b241a323d15.jpg) |

```json
{
  "record_id": "sim:bf524d171994f4762b07690df5f89c289bb2273074d16c4f6e14e878496e30aa",
  "sample_type": "counterfactual_predict",
  "cot_style": "none",
  "counterfactual": "allowed",
  "task_success": false
}
```

## SLOW Free 起始计划

[完整输入、输出与证据](examples/slow_free.md) · `sim-action:592fda7507d9d10dde74c58d8483428663c41e6e5b068db723b2536221161889:free`

当前图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

执行后图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/82f868872bab1cef0b4f6508bc029e899900121d2fa383f4dcf0e42e24dc6d5a.jpg) | ![cam_low](release/assets/3f8ab0bfaf6e4229f907c7fb51b4c1b6284d42dc4a832c7c3df05f238d4aec18.jpg) | ![cam_left_wrist](release/assets/714f078f8bd8859e47d47c157a6d47f0403db10d67aacb187b55383e0c6cd275.jpg) | ![cam_right_wrist](release/assets/40b825c908b0af80684f4d2d62275d5c0ee20c1739e6ba55b82249fbaa5ce38d.jpg) |

```json
{
  "record_id": "sim-action:592fda7507d9d10dde74c58d8483428663c41e6e5b068db723b2536221161889:free",
  "sample_type": "slow_start_plan",
  "cot_style": "free",
  "counterfactual": "allowed",
  "task_success": false
}
```

## 同一动作的 SLOW Sim 计划

[完整输入、输出与证据](examples/slow_sim.md) · `sim-action:592fda7507d9d10dde74c58d8483428663c41e6e5b068db723b2536221161889:sim`

当前图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/849c5ef3f2c4254c2839e1bba0bb1a4639291cb2c7da235877869886d5b00889.jpg) | ![cam_low](release/assets/414a96ab052431f19e12076dec2ab125fcce07a4b97783e667941a0a6fb2cad3.jpg) | ![cam_left_wrist](release/assets/36b4ff107938be21043fbd5d66519353232b78744aaf539fa45c1d4d682bb2e0.jpg) | ![cam_right_wrist](release/assets/ef201d3eb92ec9bf1f851538ada90c202e3e277afc0cfaa8875798cd453630f6.jpg) |

执行后图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/82f868872bab1cef0b4f6508bc029e899900121d2fa383f4dcf0e42e24dc6d5a.jpg) | ![cam_low](release/assets/3f8ab0bfaf6e4229f907c7fb51b4c1b6284d42dc4a832c7c3df05f238d4aec18.jpg) | ![cam_left_wrist](release/assets/714f078f8bd8859e47d47c157a6d47f0403db10d67aacb187b55383e0c6cd275.jpg) | ![cam_right_wrist](release/assets/40b825c908b0af80684f4d2d62275d5c0ee20c1739e6ba55b82249fbaa5ce38d.jpg) |

```json
{
  "record_id": "sim-action:592fda7507d9d10dde74c58d8483428663c41e6e5b068db723b2536221161889:sim",
  "sample_type": "slow_start_plan",
  "cot_style": "sim",
  "counterfactual": "allowed",
  "task_success": false
}
```

## 从失败状态执行恢复

[完整输入、输出与证据](examples/recovery.md) · `sim-recovery:3e1be20b45355834c1d53dba60e47fe6185941abb93805484728bdcd90e63819`

当前图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/821522f8a021dfbd2a27744ffc3b03989b6c11ab3fb7bf4bea1a58f8fe70a701.jpg) | ![cam_low](release/assets/d8ca29111ea9c5447b9e3f76171345525425b53b3c9fd5d384cbaaf78bf9de6d.jpg) | ![cam_left_wrist](release/assets/9635c8eb5cb6c9d4d5020d873e0abf91f38c478aa6527366fefb883daad217fe.jpg) | ![cam_right_wrist](release/assets/95a94bc7e6d395b40aaae9fec36257417043af2927d724bca77c551b78ee64c9.jpg) |

执行后图像：

| cam_high | cam_low | cam_left_wrist | cam_right_wrist |
| --- | --- | --- | --- |
| ![cam_high](release/assets/36e349cebad7e9f992ecd954d094f8550d8f529fde24622270394ae4baa9c30d.jpg) | ![cam_low](release/assets/a50fdfe8df2a6fa4bc630faefcc39815bde5097b62ee9695cc83f951580706de.jpg) | ![cam_left_wrist](release/assets/96a10ca2d757d66b4a463388b7c753b66489536ea0c3a77074b9fb7018dcbe62.jpg) | ![cam_right_wrist](release/assets/f162503daf2a52313425c97b02b44659d04b48d46714e95da16a266a7f5bec72.jpg) |

```json
{
  "record_id": "sim-recovery:3e1be20b45355834c1d53dba60e47fe6185941abb93805484728bdcd90e63819",
  "sample_type": "slow_perturbation_replan",
  "cot_style": "free",
  "counterfactual": "allowed",
  "task_success": true
}
```

## DROID 真机前后比较

[完整输入、输出与证据](examples/droid_compare.md) · `real:8ac5e905e8657945f0baed1fd03692f6328ef60fb4fd639236151d835ba70d10`

当前图像：

| exterior_image_1_left | exterior_image_2_left | wrist_image_left |
| --- | --- | --- |
| ![exterior_image_1_left](release/assets/d91e659f700c9e055c3a02374f8c1dab2e2864e880f00ce0f33abb20e2f2ef97.jpg) | ![exterior_image_2_left](release/assets/2cb038b5e03bc0346ab148e69c3c4e2956035ecf7f5638af4267a586b3c9dbae.jpg) | ![wrist_image_left](release/assets/b001e9dce0ad912114ea8e681df3456e955c67269fe4c4e8d5da2ee948f33126.jpg) |

执行后图像：

| exterior_image_1_left | exterior_image_2_left | wrist_image_left |
| --- | --- | --- |
| ![exterior_image_1_left](release/assets/8e5ec1455d11328ee28f44879752caef5e6a53b11143bc87d656d68f35506899.jpg) | ![exterior_image_2_left](release/assets/921c1bee91c02024560919b10601d5881819dc91ed4262a3a544d7b843af28b1.jpg) | ![wrist_image_left](release/assets/1c2f19f9334f372805f5d42eb31ea67d3a1b29fed5c1c64169145c9ba1a889f7.jpg) |

```json
{
  "record_id": "real:8ac5e905e8657945f0baed1fd03692f6328ef60fb4fd639236151d835ba70d10",
  "sample_type": "compare",
  "cot_style": "none",
  "counterfactual": "blocked",
  "task_success": null
}
```

## 同一起点与两种 SLOW 格式

正常预测与反事实预测使用相同四视角起点和同一分支比较组，动作候选不同。SLOW Free 与 SLOW Sim 使用同一图像、状态和动作；Sim 版额外包含实际执行末态的监督探针。上述条件由生成脚本直接校验。

[统一记录](release/records.jsonl) · [训练候选](release/sft_candidates.jsonl) · [验收报告](REPORT.md)
