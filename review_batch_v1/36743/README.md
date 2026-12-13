# FineART 36743 人工审核

完整真机源任务有 4091 帧本体记录。此页展示每次物体交互的一个真机动作窗，以及已建模大骰子的抓取与释放仿真分叉。真机视频与仿真画面各自保留时间轴。

[原有真机片段](../../episodes/36743/real_sequence.gif) · [四个物体连续仿真](../../episodes/36743/all_objects_nominal.gif) · [返回总览](../README.md)

## 真机事实动作

| 源帧 | 当前任务 | 高位实拍 | 其余视角 |
| --- | --- | --- | --- |
| f00159 | Put the right big violet dice into the green bin | ![高位](images/real_f00159_cam_high.jpg) | [低位](images/real_f00159_cam_low.jpg) · [左腕](images/real_f00159_cam_left_wrist.jpg) · [右腕](images/real_f00159_cam_right_wrist.jpg) |
| f00621 | Put the big violet dice into the green bin | ![高位](images/real_f00621_cam_high.jpg) | [低位](images/real_f00621_cam_low.jpg) · [左腕](images/real_f00621_cam_left_wrist.jpg) · [右腕](images/real_f00621_cam_right_wrist.jpg) |
| f01152 | Put the big orange dice into the green bin | ![高位](images/real_f01152_cam_high.jpg) | [低位](images/real_f01152_cam_low.jpg) · [左腕](images/real_f01152_cam_left_wrist.jpg) · [右腕](images/real_f01152_cam_right_wrist.jpg) |
| f01638 | Put the big red dice into the green bin | ![高位](images/real_f01638_cam_high.jpg) | [低位](images/real_f01638_cam_low.jpg) · [左腕](images/real_f01638_cam_left_wrist.jpg) · [右腕](images/real_f01638_cam_right_wrist.jpg) |
| f02094 | Put the green dice into the green bin | ![高位](images/real_f02094_cam_high.jpg) | [低位](images/real_f02094_cam_low.jpg) · [左腕](images/real_f02094_cam_left_wrist.jpg) · [右腕](images/real_f02094_cam_right_wrist.jpg) |
| f02442 | Put the violet dice into the green bin | ![高位](images/real_f02442_cam_high.jpg) | [低位](images/real_f02442_cam_low.jpg) · [左腕](images/real_f02442_cam_left_wrist.jpg) · [右腕](images/real_f02442_cam_right_wrist.jpg) |
| f02646 | Put the red dice into the green bin | ![高位](images/real_f02646_cam_high.jpg) | [低位](images/real_f02646_cam_low.jpg) · [左腕](images/real_f02646_cam_left_wrist.jpg) · [右腕](images/real_f02646_cam_right_wrist.jpg) |
| f02856 | Put the orange dice into the green bin | ![高位](images/real_f02856_cam_high.jpg) | [低位](images/real_f02856_cam_low.jpg) · [左腕](images/real_f02856_cam_left_wrist.jpg) · [右腕](images/real_f02856_cam_right_wrist.jpg) |
| f03087 | Put the yellow dice into the green bin | ![高位](images/real_f03087_cam_high.jpg) | [低位](images/real_f03087_cam_low.jpg) · [左腕](images/real_f03087_cam_left_wrist.jpg) · [右腕](images/real_f03087_cam_right_wrist.jpg) |

## 仿真阶段分叉

正负起点相同，恢复从负例的实际末态开始。上排比较直接结果，下排展示恢复和回位。每组的 JSON 包含完整模型输入、动作和四视角末帧路径。

### 物体 1 · 抓取

large violet die on the right，使用右臂。错误动作是错误横向位移后闭爪。

![共同起点及实际结果](ep36743_t1_grasp_v1.jpg)

正常 `move y +0.1 → grip -16.14 → move z +130.0`  ·  错误 `move y -65.0 → grip -16.14 → move z +130.0`  ·  恢复 `move y +64.8, grip +16.15 → move z -127.7 → grip -16.14 → move z +130.0`

[本组四条完整样本与末帧路径](ep36743_t1_grasp_v1.json)

### 物体 1 · 释放

large violet die on the right，使用右臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36743_t1_release_v1.jpg)

正常 `grip +11.50 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -58.0 → grip +11.51 → move z +60.0`

[本组四条完整样本与末帧路径](ep36743_t1_release_v1.json)

### 物体 2 · 抓取

other large violet die，使用左臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36743_t2_grasp_v1.jpg)

正常 `grip -17.93 → move z +41.0`  ·  错误 `wait → move z +41.0`  ·  恢复 `move z -40.0 → grip -17.93 → move z +41.0`

[本组四条完整样本与末帧路径](ep36743_t2_grasp_v1.json)

### 物体 2 · 释放

other large violet die，使用左臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36743_t2_release_v1.jpg)

正常 `grip +13.30 → move z +60.0`  ·  错误 `grip -4.63 → move z +60.0`  ·  恢复 `move z -58.0 → grip +13.30 → move z +60.0`

[本组四条完整样本与末帧路径](ep36743_t2_release_v1.json)

### 物体 3 · 抓取

large orange die，使用右臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36743_t3_grasp_v1.jpg)

正常 `grip -13.86 → move z +41.0`  ·  错误 `wait → move z +41.0`  ·  恢复 `move z -40.0 → grip -13.86 → move z +41.0`

[本组四条完整样本与末帧路径](ep36743_t3_grasp_v1.json)

### 物体 3 · 释放

large orange die，使用右臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36743_t3_release_v1.jpg)

正常 `grip +9.22 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -58.0 → grip +9.22 → move z +60.0`

[本组四条完整样本与末帧路径](ep36743_t3_release_v1.json)

### 物体 4 · 抓取

large red die，使用左臂。错误动作是张爪直接抬升。

![共同起点及实际结果](ep36743_t4_grasp_v1.jpg)

正常 `grip -14.51 → move z +41.0`  ·  错误 `grip +0.04 → move z +41.0`  ·  恢复 `move z -40.0 → grip -14.55 → move z +41.0`

[本组四条完整样本与末帧路径](ep36743_t4_grasp_v1.json)

### 物体 4 · 释放

large red die，使用左臂。错误动作是闭爪后撤，再次提起骰子。

![共同起点及实际结果](ep36743_t4_release_v1.jpg)

正常 `grip +9.91 → move z +60.0`  ·  错误 `grip -4.64 → move z +60.0`  ·  恢复 `move z -57.9 → grip +9.92 → move z +60.0`

[本组四条完整样本与末帧路径](ep36743_t4_release_v1.json)
