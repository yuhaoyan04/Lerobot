# FineART 36747 人工审核

完整真机源任务有 5814 帧本体记录。此页展示每次物体交互的一个真机动作窗，以及已建模大骰子的抓取与释放仿真分叉。真机视频与仿真画面各自保留时间轴。

[原有真机片段](../../episodes/36747/real_sequence.gif) · [四个物体连续仿真](../../episodes/36747/all_objects_nominal.gif) · [返回总览](../README.md)

## 真机事实动作

| 源帧 | 当前任务 | 高位实拍 | 其余视角 |
| --- | --- | --- | --- |
| f00138 | Put the large red die into the blue bin | ![高位](images/real_f00138_cam_high.jpg) | [低位](images/real_f00138_cam_low.jpg) · [左腕](images/real_f00138_cam_left_wrist.jpg) · [右腕](images/real_f00138_cam_right_wrist.jpg) |
| f00720 | Put the bottom large purple die into the blue bin | ![高位](images/real_f00720_cam_high.jpg) | [低位](images/real_f00720_cam_low.jpg) · [左腕](images/real_f00720_cam_left_wrist.jpg) · [右腕](images/real_f00720_cam_right_wrist.jpg) |
| f01080 | Put the large purple die into the blue bin | ![高位](images/real_f01080_cam_high.jpg) | [低位](images/real_f01080_cam_low.jpg) · [左腕](images/real_f01080_cam_left_wrist.jpg) · [右腕](images/real_f01080_cam_right_wrist.jpg) |
| f01983 | Put the large orange die into the blue bin | ![高位](images/real_f01983_cam_high.jpg) | [低位](images/real_f01983_cam_low.jpg) · [左腕](images/real_f01983_cam_left_wrist.jpg) · [右腕](images/real_f01983_cam_right_wrist.jpg) |
| f04074 | Put the small yellow die into the blue bin | ![高位](images/real_f04074_cam_high.jpg) | [低位](images/real_f04074_cam_low.jpg) · [左腕](images/real_f04074_cam_left_wrist.jpg) · [右腕](images/real_f04074_cam_right_wrist.jpg) |
| f04386 | Put the small dark green die into the blue bin | ![高位](images/real_f04386_cam_high.jpg) | [低位](images/real_f04386_cam_low.jpg) · [左腕](images/real_f04386_cam_left_wrist.jpg) · [右腕](images/real_f04386_cam_right_wrist.jpg) |
| f04701 | Put the small red die into the blue bin | ![高位](images/real_f04701_cam_high.jpg) | [低位](images/real_f04701_cam_low.jpg) · [左腕](images/real_f04701_cam_left_wrist.jpg) · [右腕](images/real_f04701_cam_right_wrist.jpg) |
| f05013 | Put the small light green die into the blue bin | ![高位](images/real_f05013_cam_high.jpg) | [低位](images/real_f05013_cam_low.jpg) · [左腕](images/real_f05013_cam_left_wrist.jpg) · [右腕](images/real_f05013_cam_right_wrist.jpg) |

## 仿真阶段分叉

正负起点相同，恢复从负例的实际末态开始。上排比较直接结果，下排展示恢复和回位。每组的 JSON 包含完整模型输入、动作和四视角末帧路径。

### 物体 1 · 抓取

large red die，使用右臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36747_t1_grasp_v1.jpg)

正常 `grip -13.95 → move z +41.0`  ·  错误 `wait → move z +41.0`  ·  恢复 `move z -40.0 → grip -13.95 → move z +41.0`

[本组四条完整样本与末帧路径](ep36747_t1_grasp_v1.json)

### 物体 1 · 释放

large red die，使用右臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36747_t1_release_v1.jpg)

正常 `grip +9.31 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -58.2 → grip +9.31 → move z +60.0`

[本组四条完整样本与末帧路径](ep36747_t1_release_v1.json)

### 物体 2 · 抓取

lower large violet die，使用右臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36747_t2_grasp_v1.jpg)

正常 `grip -17.67 → move z +41.0`  ·  错误 `wait → move z +41.0`  ·  恢复 `move z -40.0 → grip -17.67 → move z +41.0`

[本组四条完整样本与末帧路径](ep36747_t2_grasp_v1.json)

### 物体 2 · 释放

lower large violet die，使用右臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36747_t2_release_v1.jpg)

正常 `grip +13.03 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -58.0 → grip +13.03 → move z +60.0`

[本组四条完整样本与末帧路径](ep36747_t2_release_v1.json)

### 物体 3 · 抓取

other large violet die，使用左臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36747_t3_grasp_v1.jpg)

正常 `grip -18.69 → move z +41.0`  ·  错误 `wait → move z +41.0`  ·  恢复 `move z -40.1 → grip -18.69 → move z +41.0`

[本组四条完整样本与末帧路径](ep36747_t3_grasp_v1.json)

### 物体 3 · 释放

other large violet die，使用左臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36747_t3_release_v1.jpg)

正常 `grip +14.05 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -57.7 → grip +14.05 → move z +60.0`

[本组四条完整样本与末帧路径](ep36747_t3_release_v1.json)

### 物体 4 · 抓取

large orange die，使用左臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36747_t4_grasp_v1.jpg)

正常 `grip -12.67 → move z +41.0`  ·  错误 `grip +0.03 → move z +41.0`  ·  恢复 `move z -40.0 → grip -12.70 → move z +41.0`

[本组四条完整样本与末帧路径](ep36747_t4_grasp_v1.json)

### 物体 4 · 释放

large orange die，使用左臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36747_t4_release_v1.jpg)

正常 `grip +8.07 → move z +60.0`  ·  错误 `grip -4.63 → move z +60.0`  ·  恢复 `move z -58.0 → grip +8.07 → move z +60.0`

[本组四条完整样本与末帧路径](ep36747_t4_release_v1.json)
