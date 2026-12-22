# nvidia/Cosmos3-DROID/success

[返回全部来源和格式目录](../README.md)

格式：`LeRobot v3 · Franka 分量状态 + MP4`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Cosmos3-DROID/success/data/chunk-000/file-000.parquet",
  "locator": "row=min(30, num_rows-1); frame_index=30",
  "bytes": 77129770,
  "mtime_ns": 1795766413106848460
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### observation.image.exterior_image_1_left

![实际媒体](../assets/99e600a641ca4f0d8e5047a795fcb9583c191a9f2b4d15ade84e474c03d02627.png)

### observation.image.exterior_image_2_left

![实际媒体](../assets/d4e6e6f86cda3ba1117132437c8378755bdf418d8572e272486fd9afc0d23c1c.png)

### observation.image.wrist_image_left

![实际媒体](../assets/fff422e98814b251d734dbba61ba6e781188503740d101b4e64fc7b240892a15.png)

## 原生 Schema

```text
observation.state.joint_positions: list<element: float>
  child 0, element: float
observation.state.joint_velocities: list<element: float>
  child 0, element: float
observation.state.joint_torques_computed: list<element: float>
  child 0, element: float
observation.state.motor_torques_measured: list<element: float>
  child 0, element: float
observation.state.cartesian_position: list<element: float>
  child 0, element: float
observation.state.gripper_position: float
action.joint_position: list<element: float>
  child 0, element: float
action.joint_velocity: list<element: float>
  child 0, element: float
action.cartesian_position: list<element: float>
  child 0, element: float
action.cartesian_velocity: list<element: float>
  child 0, element: float
action.gripper_position: float
action.gripper_velocity: float
timestamp: float
frame_index: int64
episode_index: int64
index: int64
task_index: int64
-- schema metadata --
pandas: '{"index_columns": [{"kind": "range", "name": null, "start": 0, "' + 2834
```

## 实际字段与值

```json
{
  "data_row": {
    "observation.state.joint_positions": [
      0.30355966091156006,
      -0.5719608068466187,
      0.2188669592142105,
      -2.6985340118408203,
      0.24931758642196655,
      2.3684322834014893,
      0.051055457442998886
    ],
    "observation.state.joint_velocities": [
      -0.0017037909710779786,
      0.0002441867836751044,
      -0.0006972849369049072,
      0.0013146349228918552,
      -0.000651286100037396,
      -6.390453199855983e-05,
      0.001903568976558745
    ],
    "observation.state.joint_torques_computed": [
      0.1529761254787445,
      -1.8726351261138916,
      -0.018337270244956017,
      2.113560199737549,
      -0.010487787425518036,
      0.6782010197639465,
      -0.04815630614757538
    ],
    "observation.state.motor_torques_measured": [
      0.27116483449935913,
      -11.736015319824219,
      -2.9400315284729004,
      24.392396926879883,
      0.8120448589324951,
      3.0115878582000732,
      0.02166411280632019
    ],
    "observation.state.cartesian_position": [
      0.32947760820388794,
      0.19048084318637848,
      0.4232189357280731,
      -3.034224510192871,
      -0.2263989895582199,
      0.28087347745895386
    ],
    "observation.state.gripper_position": 0.0,
    "action.joint_position": [
      0.3094855844974518,
      -0.5716854929924011,
      0.21262754499912262,
      -2.69706392288208,
      0.24391648173332214,
      2.3663547039031982,
      0.05501718446612358
    ],
    "action.joint_velocity": [
      0.02961604855954647,
      0.0013561598025262356,
      -0.031198080629110336,
      0.007388960104435682,
      -0.027033278718590736,
      -0.010387877002358437,
      0.019796743988990784
    ],
    "action.cartesian_position": [
      0.32947611808776855,
      0.1904807984828949,
      0.42321377992630005,
      -3.0342209339141846,
      -0.2263866513967514,
      0.2808694541454315
    ],
    "action.cartesian_velocity": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ],
    "action.gripper_position": 0.0,
    "action.gripper_velocity": 0.0,
    "timestamp": 2.0,
    "frame_index": 30,
    "episode_index": 0,
    "index": 30,
    "task_index": 0
  },
  "task_metadata": {
    "task_index": 0,
    "task": "Pour the contents of the yellow cup into the bowl | Pour the contents of the yellow cup into the pink bowl | Pour the contents of the yellow cup into the bowl"
  },
  "fps": 15,
  "robot_type": "panda",
  "features": {
    "observation.image.exterior_image_1_left": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 15,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.image.exterior_image_2_left": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 15,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.image.wrist_image_left": {
      "dtype": "video",
      "shape": [
        360,
        640,
        3
      ],
      "info": {
        "video.height": 360,
        "video.width": 640,
        "video.codec": "av1",
        "video.pix_fmt": "yuv420p",
        "video.is_depth_map": false,
        "video.fps": 15,
        "video.channels": 3,
        "has_audio": false
      }
    },
    "observation.state.joint_positions": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.joint_velocities": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.joint_torques_computed": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.motor_torques_measured": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "observation.state.cartesian_position": {
      "dtype": "float32",
      "shape": [
        6
      ]
    },
    "observation.state.gripper_position": {
      "dtype": "float32",
      "shape": [
        1
      ]
    },
    "action.joint_position": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "action.joint_velocity": {
      "dtype": "float32",
      "shape": [
        7
      ]
    },
    "action.cartesian_position": {
      "dtype": "float32",
      "shape": [
        6
      ]
    },
    "action.cartesian_velocity": {
      "dtype": "float32",
      "shape": [
        6
      ]
    },
    "action.gripper_position": {
      "dtype": "float32",
      "shape": [
        1
      ]
    },
    "action.gripper_velocity": {
      "dtype": "float32",
      "shape": [
        1
      ]
    },
    "timestamp": {
      "dtype": "float32",
      "shape": [
        1
      ],
      "names": null
    },
    "frame_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    },
    "episode_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    },
    "index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    },
    "task_index": {
      "dtype": "int64",
      "shape": [
        1
      ],
      "names": null
    }
  }
}
```

[本条结构化检查记录](../records/droid_success.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
