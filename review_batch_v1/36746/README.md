# FineART 36746 人工审核

完整真机源任务有 5530 帧本体记录。此页展示每次物体交互的一个真机动作窗，以及已建模大骰子的抓取与释放仿真分叉。真机视频与仿真画面各自保留时间轴。

[原有真机片段](../../episodes/36746/real_sequence.gif) · [四个物体连续仿真](../../episodes/36746/all_objects_nominal.gif) · [返回总览](../README.md)

## 真机事实动作

| 源帧 | 当前任务 | 高位实拍 | 其余视角 |
| --- | --- | --- | --- |
| f00063 | Put the big orange dice into the transparent bin | ![高位](images/real_f00063_cam_high.jpg) | [低位](images/real_f00063_cam_low.jpg) · [左腕](images/real_f00063_cam_left_wrist.jpg) · [右腕](images/real_f00063_cam_right_wrist.jpg) |
| f00582 | Put the top big green dice into the transparent bin | ![高位](images/real_f00582_cam_high.jpg) | [低位](images/real_f00582_cam_low.jpg) · [左腕](images/real_f00582_cam_left_wrist.jpg) · [右腕](images/real_f00582_cam_right_wrist.jpg) |
| f01500 | Put the big blue dice into the transparent bin | ![高位](images/real_f01500_cam_high.jpg) | [低位](images/real_f01500_cam_low.jpg) · [左腕](images/real_f01500_cam_left_wrist.jpg) · [右腕](images/real_f01500_cam_right_wrist.jpg) |
| f02265 | Put the big green dice into the transparent bin | ![高位](images/real_f02265_cam_high.jpg) | [低位](images/real_f02265_cam_low.jpg) · [左腕](images/real_f02265_cam_left_wrist.jpg) · [右腕](images/real_f02265_cam_right_wrist.jpg) |
| f03570 | Put the small violet dice into the transparent bin | ![高位](images/real_f03570_cam_high.jpg) | [低位](images/real_f03570_cam_low.jpg) · [左腕](images/real_f03570_cam_left_wrist.jpg) · [右腕](images/real_f03570_cam_right_wrist.jpg) |
| f03978 | Put the small yellow dice into the transparent bin | ![高位](images/real_f03978_cam_high.jpg) | [低位](images/real_f03978_cam_low.jpg) · [左腕](images/real_f03978_cam_left_wrist.jpg) · [右腕](images/real_f03978_cam_right_wrist.jpg) |
| f04167 | Put the top small black dice into the transparent bin | ![高位](images/real_f04167_cam_high.jpg) | [低位](images/real_f04167_cam_low.jpg) · [左腕](images/real_f04167_cam_left_wrist.jpg) · [右腕](images/real_f04167_cam_right_wrist.jpg) |
| f04410 | Put the small blue dice into the transparent bin | ![高位](images/real_f04410_cam_high.jpg) | [低位](images/real_f04410_cam_low.jpg) · [左腕](images/real_f04410_cam_left_wrist.jpg) · [右腕](images/real_f04410_cam_right_wrist.jpg) |
| f04632 | Put the small black dice into the transparent bin | ![高位](images/real_f04632_cam_high.jpg) | [低位](images/real_f04632_cam_low.jpg) · [左腕](images/real_f04632_cam_left_wrist.jpg) · [右腕](images/real_f04632_cam_right_wrist.jpg) |
| f04857 | Put the small red dice into the transparent bin | ![高位](images/real_f04857_cam_high.jpg) | [低位](images/real_f04857_cam_low.jpg) · [左腕](images/real_f04857_cam_left_wrist.jpg) · [右腕](images/real_f04857_cam_right_wrist.jpg) |
| f05118 | Put the small orange dice into the transparent bin | ![高位](images/real_f05118_cam_high.jpg) | [低位](images/real_f05118_cam_low.jpg) · [左腕](images/real_f05118_cam_left_wrist.jpg) · [右腕](images/real_f05118_cam_right_wrist.jpg) |

## 仿真阶段分叉

正负起点相同，恢复从负例的实际末态开始。上排比较直接结果，下排展示恢复和回位。每组的 JSON 包含完整模型输入、动作和四视角末帧路径。

### 物体 1 · 抓取

large red die，使用右臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36746_t1_grasp_v1.jpg)

正常 `grip -13.84 → move z +41.0`  ·  错误 `grip +0.05 → move z +41.0`  ·  恢复 `move z -40.0 → grip -13.89 → move z +41.0`

[本组四条完整样本与末帧路径](ep36746_t1_grasp_v1.json)

### 物体 1 · 释放

large red die，使用右臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36746_t1_release_v1.jpg)

正常 `grip +9.26 → move z +60.0`  ·  错误 `grip -4.63 → move z +60.0`  ·  恢复 `move z -58.0 → grip +9.25 → move z +60.0`

[本组四条完整样本与末帧路径](ep36746_t1_release_v1.json)

### 物体 2 · 抓取

large green die nearer the center，使用左臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36746_t2_grasp_v1.jpg)

正常 `grip -16.35 → move z +41.0`  ·  错误 `grip +0.03 → move z +41.0`  ·  恢复 `move z -39.9 → grip -16.38 → move z +41.0`

[本组四条完整样本与末帧路径](ep36746_t2_grasp_v1.json)

### 物体 2 · 释放

large green die nearer the center，使用左臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36746_t2_release_v1.jpg)

正常 `grip +11.75 → move z +60.0`  ·  错误 `grip -4.63 → move z +60.0`  ·  恢复 `move z -57.8 → grip +11.75 → move z +60.0`

[本组四条完整样本与末帧路径](ep36746_t2_release_v1.json)

### 物体 3 · 抓取

large cyan die，使用左臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36746_t3_grasp_v1.jpg)

正常 `grip -15.11 → move z +41.0`  ·  错误 `wait → move z +41.0`  ·  恢复 `move z -40.1 → grip -15.10 → move z +41.0`

[本组四条完整样本与末帧路径](ep36746_t3_grasp_v1.json)

### 物体 3 · 释放

large cyan die，使用左臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36746_t3_release_v1.jpg)

正常 `grip +10.47 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -58.0 → grip +10.48 → move z +60.0`

[本组四条完整样本与末帧路径](ep36746_t3_release_v1.json)

### 物体 4 · 抓取

large green die nearer the left edge，使用左臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36746_t4_grasp_v1.jpg)

正常 `grip -16.54 → move z +41.0`  ·  错误 `wait → move z +41.0`  ·  恢复 `move z -40.0 → grip -16.53 → move z +41.0`

[本组四条完整样本与末帧路径](ep36746_t4_grasp_v1.json)

### 物体 4 · 释放

large green die nearer the left edge，使用左臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36746_t4_release_v1.jpg)

正常 `grip +11.90 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -57.9 → grip +11.91 → move z +60.0`

[本组四条完整样本与末帧路径](ep36746_t4_release_v1.json)
