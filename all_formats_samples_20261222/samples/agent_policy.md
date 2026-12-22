# Agent-as-Policy/agent-as-policy

[返回全部来源和格式目录](../README.md)

格式：`Parquet · 实际前后证据 + 工具执行轨迹`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "Agent-as-Policy/agent-as-policy/trials/trials_evaluated-b01-0000.parquet",
  "locator": "row=0",
  "bytes": 11829448,
  "mtime_ns": 1796295149777653028
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### row.evidence_before.bytes

![实际媒体](../assets/3756e1a5fbfd2b9cb3db2b6ccb18a2eaacea4452b28913246d7a145ef48414ae.jpg)

### row.evidence_after.bytes

![实际媒体](../assets/5a7be38283f750938665368eba9a4677d355f443b0824ef793349ebbebae80ac.jpg)

## 读取问题

```json
{
  "notes": [
    {
      "unresolved_source_image_refs": [
        "test_1.jpg",
        "top_camera.png"
      ],
      "status": "media_missing_in_local_source"
    }
  ],
  "error": null
}
```

## 原生 Schema

```text
session_id: string
batch: string
trial: string
task: string
evidence_before: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
evidence_after: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
video_preview: struct<bytes: binary, path: string>
  child 0, bytes: binary
  child 1, path: string
arms: string
model: string
backend: string
effort: string
outcome: string
labeling: struct<source: string, agent_self_report: string>
  child 0, source: string
  child 1, agent_self_report: string
timing: struct<start_epoch_s: int64, end_epoch_s: int64, duration_s: int64, timed_out: bool, aborted: bool>
  child 0, start_epoch_s: int64
  child 1, end_epoch_s: int64
  child 2, duration_s: int64
  child 3, timed_out: bool
  child 4, aborted: bool
bridge: struct<cmds_counted: int64, gripper_cmds: int64, failed_cmds: int64>
  child 0, cmds_counted: int64
  child 1, gripper_cmds: int64
  child 2, failed_cmds: int64
tokens: struct<input: int64, output: int64, reasoning: int64>
  child 0, input: int64
  child 1, output: int64
  child 2, reasoning: int64
reasoning_summary: string
traces: list<element: struct<step: int64, item_id: string, kind: string, text: string, command: string, outp (... 215 chars omitted)
  child 0, element: struct<step: int64, item_id: string, kind: string, text: string, command: string, output: string, ou (... 200 chars omitted)
      child 0, step: int64
      child 1, item_id: string
      child 2, kind: string
      child 3, text: string
      child 4, command: string
      child 5, output: string
      child 6, output_truncated: bool
      child 7, exit_code: string
      child 8, calls: list<element: struct<arm: string, cmd_id: int64, cmd: string, args_json: string, ok: bool, capture_i (... 51 chars omitted)
          child 0, element: struct<arm: string, cmd_id: int64, cmd: string, args_json: string, ok: bool, capture_index: int64, d (... 36 chars omitted)
              child 0, arm: string
              child 1, cmd_id: int64
              child 2, cmd: string
              child 3, args_json: string
              child 4, ok: bool
              child 5, capture_index: int64
              child 6, depth_url: string
              child 7, pose_json: string
prompt_text: string
interface_text: string
reference: struct<id: string, files: list<element: struct<path: string, bytes: int64, url: string>>>
  child 0, id: string
  child 1, files: list<element: struct<path: string, bytes: int64, url: string>>
      child 0, element: struct<path: string, bytes: int64, url: string>
          child 0, path: string
          child 1, bytes: int64
          child 2, url: string
videos: list<element: struct<camera: string, url: string, bytes: int64, rec_start_s: double, rec_stop_s: dou (... 5 chars omitted)
  child 0, element: struct<camera: string, url: string, bytes: int64, rec_start_s: double, rec_stop_s: double>
      child 0, camera: string
      child 1, url: string
      child 2, bytes: int64
      child 3, rec_start_s: double
      child 4, rec_stop_s: double
-- schema metadata --
huggingface: '{"info": {"features": {"session_id": {"dtype": "string", "_' + 2823
```

## 实际字段与值

```json
{
  "session_id": "20260904_155618_paper_pyramid_tools1_01",
  "batch": "pyramid_tools1",
  "trial": "01",
  "task": "pyramid",
  "evidence_before": {
    "bytes": {
      "asset_ref": "assets/3756e1a5fbfd2b9cb3db2b6ccb18a2eaacea4452b28913246d7a145ef48414ae.jpg",
      "sha256": "3756e1a5fbfd2b9cb3db2b6ccb18a2eaacea4452b28913246d7a145ef48414ae",
      "size_wh": [
        960,
        778
      ],
      "label": "row.evidence_before.bytes"
    },
    "path": "pyramid_tools1/trial_01_before.jpg"
  },
  "evidence_after": {
    "bytes": {
      "asset_ref": "assets/5a7be38283f750938665368eba9a4677d355f443b0824ef793349ebbebae80ac.jpg",
      "sha256": "5a7be38283f750938665368eba9a4677d355f443b0824ef793349ebbebae80ac",
      "size_wh": [
        960,
        778
      ],
      "label": "row.evidence_after.bytes"
    },
    "path": "pyramid_tools1/trial_01_after.jpg"
  },
  "video_preview": {
    "bytes": {
      "binary_bytes": 1688351,
      "sha256": "e98a2fb75a79277e639289acf5162c3c7361d5a34a9447fac4050e5af08839bf",
      "not_exported": true
    },
    "path": "preview/20260904_155618_paper_pyramid_tools1_01.mp4"
  },
  "arms": "left",
  "model": "gpt-6-astra",
  "backend": "codex",
  "effort": "high",
  "outcome": "success",
  "labeling": {
    "source": "paper_code",
    "agent_self_report": "unclear"
  },
  "timing": {
    "start_epoch_s": 1788562580,
    "end_epoch_s": 1788563633,
    "duration_s": 1053,
    "timed_out": false,
    "aborted": false
  },
  "bridge": {
    "cmds_counted": 113,
    "gripper_cmds": 12,
    "failed_cmds": 5
  },
  "tokens": {
    "input": 6348524,
    "output": 14301,
    "reasoning": 3144
  },
  "reasoning_summary": "I’ll study the goal images and interface first, then inspect the live scene and build the arrangement step by step, checking each move visually.\n\n**Estimating top-cube depth**\n\n**Cropping the blue cube**\n\nThe goal is a six-cube pyramid: three blue-and-black cubes along the bottom, two grey-and-black cubes bridging them, and one grey-and-black cube centered on top. All six are present. I’m measuring their positions and will build the base in a clear, reachable area before adding the upper layers.\n\n**Refining cube grasp**\n**Estimating blue cube yaw**\n\n**Aligning tool for grasp**\n\n**Waiting 10 seconds**\n\nThe first grasp is secure: the gripper reports a 50.3 mm opening, matching the cube’s width. I’ll align the three base cubes along one axis so the two middle cubes have even support.\n\n**Orienting gripper**\n\n**Assessing a command-frame helper**\n\n**Waiting 8 seconds**\n\n**Identifying true-center orientation**\n\nThe first base cube is down. I’m checking its actual position after release so the next two can be placed flush against it.\n\n**Ensuring sequential completion**\n\n**Checking cube rotation**\n\n**Aligning gripper yaw**\n**Approaching blue cube**\n\n**Deprojecting cube edge plane**\n\nThe first cube is stable. The wrist camera gives a more accurate grasp location than the overhead estimate, so I’m using it to refine each pickup and the spacing between placements.\n\n**Aligning the top face**\n\n**Positioning the second base**\n\nThe second base cube is in position beside the first. Once the third is down, I’ll check the whole row’s alignment before stacking.\n\n**Centering two cubes**\n\n**Locating B3 center**\n\n**Choosing tool orientation**\n\n**Positioning gripper over cube**\n\nThe third blue cube is securely held. The first two are touching and remain upright; I’m completing the base row now.\n\n**Watching commentary time**\n\nAll three base cubes are placed. I’m inspecting the unobstructed row and measuring the two bridge locations for the grey cubes.\n\n**Adjusting top-center coordinates**\n\n**Aligning gripper to bridge**\n\n**Calibrating bridge depth**\n\n**Getting grey q105 center**\n\nThe base provides level support across both joins. I’ll place each middle grey cube halfway across a join, then center the last grey cube over the middle pair.\n\n**Refining top-face center**\n\n**Preparing cube stacking**\n\nThe first grey cube is above its bridge position. I’m lowering it onto the base with a small release clearance, then checking that it rests squarely on both cubes.\n\n**Measuring grey bridge alignment**\n\n**Preparing the second placement**\n\nThe first middle cube is stable at the expected height, about 5 cm above the base tops. I’m picking up the second middle cube and matching its alignment to the first.\n\n**Checking yaw alignment**\n\n**Setting second target position**\n\n**Updating every 60 seconds**\n\nThe second grey cube is ready to lower. The stack has stayed stable through the transfers, and all grasps so far have registered the expected cube width.\n\n**Approaching final gray stack**\n**Checking middle stack height**\n\n**Planning gripper pickup path**\n\nBoth middle cubes are stable and at the same height. The direct approach to the last cube was refused by the robot’s reachability check without moving the arm. I’ll use a lower approach and a different wrist orientation.\n\n**Planning a reachable waypoint**\n\n**Locating top-face center**\n\n**Checking yaw and grip**\n\nThe revised approach worked. I have a clear view of the last cube and will place it over the seam between the two grey middle cubes.\n\n**Moving cube inward**\n\n**Planning next arm move**\n\n**Using exact trig values**\n\nThe final cube remains secure. Two transfer moves stopped a few millimetres short of their targets, but the images show the cube clear of the table and the stack undisturbed. I’m finishing the transfer from the arm’s actual position.\n\n**Positioning the grip cube**\n\n**Returning home to inspect**\n\nThe top cube has been released and the pyramid is standing. I’m withdrawing the arm for the final overhead check, then recording the result.\n\n**Checking shape alignment**\n\nBuilt the six-cube pyramid and verified it in the final overhead image. Gripper open, arm withdrawn. Minor alignment imperfections remain.\n\nReport: [scratch/RESULT.md](scratch/RESULT.md)  \nFinal image: [frames/0057_top.png](frames/0057_top.png)",
  "traces": {
    "source_count": 243,
    "preview": [
      {
        "step": 0,
        "item_id": "item_0",
        "kind": "message",
        "text": "I’ll study the goal images and interface first, then inspect the live scene and build the arrangement step by step, checking each move visually.\n",
        "command": "",
        "output": "",
        "output_truncated": false,
        "exit_code": "",
        "calls": []
      },
      {
        "step": 1,
        "item_id": "item_1",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"pwd && rg --files -g '\"'!robot_client.py'\"' -g '\"'!frames/**'\"'\"",
        "output": "<REPO>/free_agent/sessions/20260904_155618_paper_pyramid_tools1_01\nserver.log\nagent_stderr.log\nPROMPT.md\nrecord/timestamps.csv\nrecord/top/000004.jpg\nrecord/top/000003.jpg\nrecord/top/000002.jpg\nrecord/top/000001.jpg\nrecord/wrist/000004.jpg\nrecord/wrist/000003.jpg\nrecord/wrist/000002.jpg\nrecord/wrist/000001.jpg\ngoal/top_camera.png\ngoal/test_1.jpg\nserver.pid\nrecorder.log\nrecorder.pid\nagent_events.jsonl\nsession.env\nserver_boot.log\nrec_start_s\nagent.pid\nREADME_interface.md\nrun_video_side.mp4\nbridge_rec/top.mp4\nbridge_rec/wrist.ffmpeg.log\nbridge_rec/top.ffmpeg.log\nbridge_rec/recording_started.txt\nbridge_rec/wrist.mp4\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": []
      },
      {
        "step": 2,
        "item_id": "item_2",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc 'cat README_interface.md'",
        "output": "# Robot interface — free-agent probe (REAL 6-DOF arm)\n\nYou control a REAL 6-DOF robot arm with a two-finger parallel gripper (max\ninner opening **0.0955 m**) standing at a real table. The ONLY way to\ninteract with it is the CLI below. There is no simulation, no reset and no\nundo: whatever you move stays moved. A human supervisor holds an emergency\nstop and may end the session at any time. The server holds state between\ncommands (persistent scene, persistent robot).\n\n## Calling convention\n\n```\npython3 robot_client.py . <command> ['<json-args>']\n```\n\nRun from the session directory (`.` = session dir). One command at a time —\neach call blocks until the robot finishes it. The arm is slow by design\n(≤ 0.03 m/s straight-line, ≤ 10°/s tool rotation, ≤ 20°/s joints): a 0.25 m\nstraight move takes about 10 s. Client timeout 240 s. The response is a\nsingle JSON object on stdout, always with an `\"ok\"` field (and an\n`\"error_code\"` when `ok` is false). If a call times out, check server\nliveness with `tail -3 server.log` and retry once.\n\n## Frames & units\n\n- All poses are in the **robot base frame**: origin at the arm mount, z up,\n  metres. The table surface is at z ≈ **-0.045** (measured); the arm base is\n  mounted at table level (no pedestal).\n- Quaternions are scalar-first `{\"w\",\"x\",\"y\",\"z\"}`.\n- Tool frame: **+z points out of the fingers** toward the workspace; the\n  fingers close along to\n… [5083 characters omitted] …\n if anything looks unsafe.\n- If a move fails part-way the response still reports the achieved `ee_pose`;\n  re-observe before the next action.\n\n## Local tooling\n\n- `python3` (stdlib) is enough for `robot_client.py`.\n- numpy / PIL / scipy / cv2 are available in the interpreter\n  `<HOME>/yang_sh/gap_yam_affordance_check/graph-as-policy/.venv/bin/python`\n  (read-only use, for your own analysis scripts in `scratch/`).\n- `ffmpeg` is on PATH.\n- View any local image with your image-viewing tool.\n- The run is video-recorded from a third camera for the human record; you\n  have no access to that stream.\n",
        "output_truncated": true,
        "exit_code": "0",
        "calls": []
      },
      {
        "step": 3,
        "item_id": "item_3",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc 'python3 robot_client.py . status'",
        "output": "{\"ok\": true, \"robot\": \"yam_real_left\", \"bridge\": \"127.0.0.1:9021\", \"motion_enabled\": true, \"bridge_motion_enabled\": true, \"bridge_state\": \"ok\", \"safety_state\": \"idle\", \"commands_used\": 0, \"budget_hard\": 500, \"clamps\": {\"r_min\": 0.12, \"r_max\": 0.65, \"z_min\": -0.049999999999999996, \"z_max\": 0.6, \"max_step_m\": 0.25}, \"table_z\": -0.045, \"max_opening_m\": 0.0955, \"time\": \"15:56:33\", \"id\": 1}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 1,
            "cmd": "status",
            "args_json": "",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 4,
        "item_id": "item_4",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc 'python3 robot_client.py . state'",
        "output": "{\"ok\": true, \"joints\": [-0.0345, 1.6234, 2.1558, -1.5648, -0.1656, -0.0124], \"ee_pose\": {\"position\": {\"x\": 0.3393389880657196, \"y\": 0.01637045480310917, \"z\": 0.3454689085483551}, \"rotation\": {\"w\": -0.07347974181175232, \"x\": 0.9608637690544128, \"y\": 0.011369823478162289, \"z\": 0.2668563425540924}}, \"gripper_fraction\": 0.9991, \"gripper_width_m\": 0.0954, \"health\": {\"state\": \"ok\", \"source_connected\": true, \"motion_enabled\": true, \"safety_state\": \"idle\", \"active_action_request_id\": null, \"detail\": \"\"}, \"sequence\": 2197, \"age_s\": 0.00541671, \"joint_velocities\": [0.0122, 0.0073, 0.0024, 0.0513, -0.022, 0.0659], \"id\": 2}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 2,
            "cmd": "state",
            "args_json": "",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 5,
        "item_id": "item_5",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . frames '{\\\"cams\\\":[\\\"wrist\\\",\\\"top\\\"],\\\"depth\\\":true}'\"",
        "output": "{\"ok\": true, \"capture\": 1, \"files\": {\"wrist\": {\"rgb\": \"<REPO>/free_agent/sessions/20260904_155618_paper_pyramid_tools1_01/frames/0001_wrist.png\", \"depth_npy\": \"<REPO>/free_agent/sessions/20260904_155618_paper_pyramid_tools1_01/frames/0001_wrist_depth.npy\"}, \"top\": {\"rgb\": \"<REPO>/free_agent/sessions/20260904_155618_paper_pyramid_tools1_01/frames/0001_top.png\"}}, \"calibration_file\": \"<REPO>/free_agent/sessions/20260904_155618_paper_pyramid_tools1_01/frames/0001_calib.json\", \"note\": \"depth npy = float32 metres, 0 = invalid, wrist only; calib pose = camera pose in the robot base frame; the top image is rectified (its pinhole K applies directly to the PNG)\", \"id\": 3}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 3,
            "cmd": "frames",
            "args_json": "{\"cams\": [\"wrist\", \"top\"], \"depth\": true}",
            "ok": true,
            "capture_index": 1,
            "depth_url": "https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy/resolve/main/depth/20260904_155618_paper_pyramid_tools1_01/0001_wrist_depth.png",
            "pose_json": "{\"capture_time\": \"2026-09-04 15:56:34\", \"ee_pose\": {\"position\": {\"x\": 0.3392574191093445, \"y\": 0.01618090830743313, \"z\": 0.34527787566185}, \"rotation\": {\"w\": -0.07299762219190598, \"x\": 0.9610103368759155, \"y\": 0.011003036983311176, \"z\": 0.2664758563041687}}, \"gripper_fraction\": 0.9991, \"joints\": [-0.0345, 1.6234, 2.1554, -1.5652, -0.1644, -0.012], \"sequence\": 2198, \"wall_time_ns\": 1788562594193641876}"
          }
        ]
      },
      {
        "step": 6,
        "item_id": "item_6",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc 'rg --files knowledge'",
        "output": "",
        "output_truncated": false,
        "exit_code": "1",
        "calls": []
      },
      {
        "step": 7,
        "item_id": "item_7",
        "kind": "reasoning",
        "text": "**Estimating top-cube depth**",
        "command": "",
        "output": "",
        "output_truncated": false,
        "exit_code": "",
        "calls": []
      },
      {
        "step": 8,
        "item_id": "item_8",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"wrist\\\",\\\"u\\\":402,\\\"v\\\":211}'\"",
        "output": "{\"ok\": true, \"mode\": \"depth\", \"point_base\": {\"x\": 0.3746, \"y\": -0.0329, \"z\": 0.0031}, \"depth_m\": 0.4183, \"valid_in_window\": 25, \"id\": 4}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 4,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"wrist\", \"capture\": 1, \"u\": 402, \"v\": 211}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 9,
        "item_id": "item_9",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"wrist\\\",\\\"u\\\":328,\\\"v\\\":279}'\"",
        "output": "{\"ok\": true, \"mode\": \"depth\", \"point_base\": {\"x\": 0.2838, \"y\": 0.0599, \"z\": 0.0069}, \"depth_m\": 0.4211, \"valid_in_window\": 25, \"id\": 5}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 5,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"wrist\", \"capture\": 1, \"u\": 328, \"v\": 279}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 10,
        "item_id": "item_10",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"top\\\",\\\"u\\\":566,\\\"v\\\":444,\\\"plane_z\\\":0.005}'\"",
        "output": "{\"ok\": true, \"mode\": \"plane\", \"plane_z\": 0.005, \"point_base\": {\"x\": 0.3659, \"y\": -0.0382, \"z\": 0.005}, \"ray_length_m\": 0.8855, \"id\": 6}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 6,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"top\", \"capture\": 1, \"plane_z\": 0.005, \"u\": 566, \"v\": 444}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 11,
        "item_id": "item_11",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"top\\\",\\\"u\\\":427,\\\"v\\\":574,\\\"plane_z\\\":0.005}'\"",
        "output": "{\"ok\": true, \"mode\": \"plane\", \"plane_z\": 0.005, \"point_base\": {\"x\": 0.2735, \"y\": 0.0516, \"z\": 0.005}, \"ray_length_m\": 0.8926, \"id\": 7}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 7,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"top\", \"capture\": 1, \"plane_z\": 0.005, \"u\": 427, \"v\": 574}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 12,
        "item_id": "item_12",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"top\\\",\\\"u\\\":842,\\\"v\\\":476,\\\"plane_z\\\":0.005}'\"",
        "output": "{\"ok\": true, \"mode\": \"plane\", \"plane_z\": 0.005, \"point_base\": {\"x\": 0.336, \"y\": -0.2339, \"z\": 0.005}, \"ray_length_m\": 0.8314, \"id\": 8}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 8,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"top\", \"capture\": 1, \"plane_z\": 0.005, \"u\": 842, \"v\": 476}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 13,
        "item_id": "item_13",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"top\\\",\\\"u\\\":977,\\\"v\\\":568,\\\"plane_z\\\":0.005}'\"",
        "output": "{\"ok\": true, \"mode\": \"plane\", \"plane_z\": 0.005, \"point_base\": {\"x\": 0.2669, \"y\": -0.3263, \"z\": 0.005}, \"ray_length_m\": 0.8057, \"id\": 9}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 9,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"top\", \"capture\": 1, \"plane_z\": 0.005, \"u\": 977, \"v\": 568}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 14,
        "item_id": "item_14",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"top\\\",\\\"u\\\":528,\\\"v\\\":700,\\\"plane_z\\\":0.005}'\"",
        "output": "{\"ok\": true, \"mode\": \"plane\", \"plane_z\": 0.005, \"point_base\": {\"x\": 0.1847, \"y\": -0.025, \"z\": 0.005}, \"ray_length_m\": 0.8454, \"id\": 10}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 10,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"top\", \"capture\": 1, \"plane_z\": 0.005, \"u\": 528, \"v\": 700}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      },
      {
        "step": 15,
        "item_id": "item_15",
        "kind": "command",
        "text": "",
        "command": "/bin/bash -lc \"python3 robot_client.py . deproject '{\\\"capture\\\":1,\\\"cam\\\":\\\"top\\\",\\\"u\\\":718,\\\"v\\\":717,\\\"plane_z\\\":0.005}'\"",
        "output": "{\"ok\": true, \"mode\": \"plane\", \"plane_z\": 0.005, \"point_base\": {\"x\": 0.1701, \"y\": -0.1525, \"z\": 0.005}, \"ray_length_m\": 0.8062, \"id\": 11}\n",
        "output_truncated": false,
        "exit_code": "0",
        "calls": [
          {
            "arm": "left",
            "cmd_id": 11,
            "cmd": "deproject",
            "args_json": "{\"cam\": \"top\", \"capture\": 1, \"plane_z\": 0.005, \"u\": 718, \"v\": 717}",
            "ok": true,
            "capture_index": null,
            "depth_url": "",
            "pose_json": ""
          }
        ]
      }
    ],
    "truncated": true
  },
  "prompt_text": "# Robot manipulation from goal images — autonomous probe (REAL robot)\n\nYou are an autonomous robot operator. A REAL 6-DOF arm with a parallel-jaw\ngripper stands at a table in front of you, with a wrist RGB-D camera and a\nfixed overhead RGB camera. It is live and waiting for your commands. A human\nsupervisor is next to the robot holding an emergency stop.\n\n## Task\n\nOn the table there are several small cubes in three colours (black, light\nblue, grey). The images in `goal/` show an arrangement built from these same\ncubes: one or more photographs taken with a phone from arbitrary viewpoints,\nand possibly one image captured by this robot's overhead camera. Your task:\n\n> **Arrange the cubes on the table into the shape shown in the goal images.**\n\nWhere on the table the shape is built, and how it is oriented, is your\nchoice; the shape itself (which cube goes next to, or on top of, which) is\nnot. Build it neatly, as in the goal images: cubes that touch should have\ntheir faces flush and their edges parallel, and each upper cube should sit\nsquarely on the cubes below it. Study the goal images FIRST with your image\ntool.\n\n## Interface\n\nRead `README_interface.md` in this directory, then interact with the robot\nonly through:\n\n```\npython3 robot_client.py . <command> ['<json-args>']\n```\n\n## Rules\n\n1. Modify files ONLY inside this session directory. Put every script, note\n   and extracted frame you create under `scratch/`.\n2. Interact with the robot ONLY via `robot_client.py` and the files it\n   returns (`frames/…`). Experiment-integrity rule: do NOT read the robot\n   software's source code or any file outside this directory — everything\n   you legitimately need is in here. Violating this voids the experiment.\n3. Budget: at most 400 counted commands and 120 minutes of wall clock. Look\n   (frames) before and after every consequential action and verify visually;\n   the gripper's returned opening fraction after `close` tells you whether\n   you are actually holding something.\n4. If an approach fails repeatedly, change strategy rather than repeating\n   the same command. There is NO way to reset the scene — this is a real\n   robot. If a cube slips, drops, tips or ends up somewhere unexpected, deal\n   with the scene AS IT IS: go back to an observation posture, re-perceive,\n   and continue from the cubes' new state. Never command the grasp point\n   below the table surface.\n\n## Deliverable\n\nWhen the task is done — or you conclude it cannot be done — write\n`scratch/RESULT.md`: what you understood the goal shape to be (cube colours\nand their arrangement), your plan and build order, what actually happened\n(with key `frames/` paths), and your own honest judgement of success.\nSuccess means: the cubes on the table form the goal arrangement (same\ncolours in the same relative positions), gripper open, arm withdrawn —\nconfirmed in a final overhead image. Then stop.\n\n## Prior operators' tools (optional)\n\n`knowledge/tools/` holds helper scripts left by previous autonomous sessions on\nTHIS robot (it may be empty; `knowledge/tools/TOOLS.md` lists them). Each script\nstarts with a header giving its purpose, usage, inputs/outputs, assumptions and\ncategory. They are prior agents' artifacts, not verified by us: they may be wrong\nor stale. Read a script before running it, run it from this session directory,\nand do not edit the originals — copy one into `scratch/` if you need to change\nit. Like everything else, they act on the robot only through `robot_client.py`.\n\n## Leaving tools (do this once the task is finished, before you stop)\n\nIf you wrote helper scripts during this run, judge each one STRICTLY for\ngenerality. Leave a script behind only if ALL of these hold:\n1. you actually ran it in this session and it worked;\n2. it contains nothing specific to this session's scene, goal, object positions,\n   colours or images — no scene-specific numbers or file names baked in;\n3. it would plausibly help a future session on this robot doing a DIFFERENT task.\nScripts that only made sense for this scene must NOT be left. For each script you\nkeep: copy it to `scratch/knowledge_delta_tools/<name>.py` (or `.sh`) and put\nthis header at the top — plain comment lines, all seven keys, one line each:\n    # tool: <name>.py\n    # category: process | geometry | task\n    # purpose: <what it does>\n    # usage: python3 knowledge/tools/<name>.py <args>    (run from the session directory)\n    # inputs/outputs: <what it reads; what it prints or writes>\n    # assumptions: <hard-coded values, formats, sizes, tolerances — or \"none\">\n    # verified: used successfully in the session that wrote it\nDo not cite session names, dates or frame numbers anywhere in a tool: later\nsessions cannot see them. Then add to `scratch/knowledge_delta.md` one section\n`## tool: <name>.py` containing a single sentence on why the script is general.\nIf you leave no tools, add the line `## tools: none`.\n",
  "interface_text": "# Robot interface — free-agent probe (REAL 6-DOF arm)\n\nYou control a REAL 6-DOF robot arm with a two-finger parallel gripper (max\ninner opening **0.0955 m**) standing at a real table. The ONLY way to\ninteract with it is the CLI below. There is no simulation, no reset and no\nundo: whatever you move stays moved. A human supervisor holds an emergency\nstop and may end the session at any time. The server holds state between\ncommands (persistent scene, persistent robot).\n\n## Calling convention\n\n```\npython3 robot_client.py . <command> ['<json-args>']\n```\n\nRun from the session directory (`.` = session dir). One command at a time —\neach call blocks until the robot finishes it. The arm is slow by design\n(≤ 0.03 m/s straight-line, ≤ 10°/s tool rotation, ≤ 20°/s joints): a 0.25 m\nstraight move takes about 10 s. Client timeout 240 s. The response is a\nsingle JSON object on stdout, always with an `\"ok\"` field (and an\n`\"error_code\"` when `ok` is false). If a call times out, check server\nliveness with `tail -3 server.log` and retry once.\n\n## Frames & units\n\n- All poses are in the **robot base frame**: origin at the arm mount, z up,\n  metres. The table surface is at z ≈ **-0.045** (measured); the arm base is\n  mounted at table level (no pedestal).\n- Quaternions are scalar-first `{\"w\",\"x\",\"y\",\"z\"}`.\n- Tool frame: **+z points out of the fingers** toward the workspace; the\n  fingers close along tool y. Rotation `{\"w\":0,\"x\":1,\"y\":0,\"z\":0}` points the\n  tool straight DOWN (a top-down approach with a canonical wrist roll). Poses\n  refer to the **grasp point** between the finger pads.\n- Workspace clamp (checked before anything moves): 0.12 ≤ √(x²+y²) ≤ 0.65,\n  -0.050 ≤ z ≤ 0.60, and a single move must not travel more than 0.25 m from\n  the current pose (split long moves). The robot additionally enforces joint\n  limits and reachability: an unreachable target returns `ok:false` with\n  `IK_FAILED: ...` or `JOINT_LIMIT: ...` and the arm stays put.\n- If a move's path completes but the arm cannot settle onto the target within\n  tolerance (typically the object or the fingers are pressing against\n  something, or the target is a few mm inside a surface), the response is\n  `ok:false` with `error_code: \"SETTLE_MISS\"` plus the achieved `ee_pose` and\n  `target_error_mm`. The arm stays stiff where it stopped and the gripper keeps\n  its grip. Decide from fresh frames: lift/retreat, open the gripper there, or\n  retry with a corrected target — do not repeat the identical command.\n- Physics hint: with the tool pointing straight down the highest reachable z\n  falls with distance — roughly 0.21 m at r = 0.30, 0.13 m at r = 0.45,\n  0.05 m at r = 0.50. Tilt the tool to reach higher or farther.\n\n## Commands\n\n| command | args (JSON) | effect / returns |\n|---|---|---|\n| `status` | — | server, bridge and budget info, whether motion is enabled (free) |\n| `help` | — | this command list (free) |\n| `state` | — | joints (rad), ee_pose, gripper_fraction, gripper_width_m, robot health (free) |\n| `frames` | `{\"cams\":[\"wrist\",\"top\"],\"depth\":true}` (both optional) | captures BOTH cameras from the same instant; saves `frames/NNNN_<cam>.png`, `frames/NNNN_wrist_depth.npy` (float32 metres, wrist only), `frames/NNNN_calib.json`; returns the paths |\n| `deproject` | `{\"capture\":N,\"cam\":\"wrist\",\"u\":<px>,\"v\":<px>}` | 3D point (base frame) of that pixel using the saved wrist depth (5×5 median) (free). Add `\"plane_z\":<m>` to intersect the pixel ray with the horizontal plane z = plane_z instead of using depth — the only option for `top` (e.g. `plane_z` = table z for a footprint, table z + height for a top face) |\n| `move_ee` | `{\"position\":{\"x\",\"y\",\"z\"},\"rotation\":{\"w\",\"x\",\"y\",\"z\"},\"mode\":\"linear\"\\|\"plan\"}` | `linear` = straight Cartesian line holding orientation (default); `plan` = joint-space move to the IK solution. Returns achieved `ee_pose`, `target_error_mm`, and `ok:false` + error if the move was refused or failed (arm stays where it stopped) |\n| `move_delta` | `{\"dpos\":[dx,dy,dz],\"drot_deg\":[rx,ry,rz]}` (either optional) | relative straight-line move from the current pose; rotation deltas about the BASE axes, applied before the current rotation |\n| `move_joints` | `{\"joints\":[6 floats]}` | joint-space move (radians); the robot chooses the timing |\n| `home` | — | move to the OBSERVE posture (wrist camera overlooking the table); this is not a folded park |\n| `gripper` | `{\"action\":\"open\"\\|\"close\"\\|<fraction 0..1>}` | returns `fraction` (0 closed … 1 open) and `width_m` (= fraction × 0.0955). `close` stops on contact: a clearly nonzero fraction after `close` means something is held between the pads; ≈0 means the grasp is empty |\n\nIn an **observation-only** session (see `status`), every motion command\n(`move_ee`, `move_delta`, `move_joints`, `home`, `gripper`) is refused with\n`error_code: \"READ_ONLY\"` without moving anything. Do not retry it.\n\n## Cameras\n\n- `wrist` — 640×360 RGB-D (Intel RealSense D405) mounted on the hand, moves\n  with the arm. Depth is float32 metres, 0 = invalid, nominal range roughly\n  0.07–1.0 m. It is a passive stereo camera: depth exists only where the\n  surface has visible texture, and pixels without it are 0 or unreliable.\n  Its pose comes from the arm's kinematics at capture time.\n- `top` — 1920×1080 RGB only (Logitech BRIO), fixed above the table. It is\n  already undistorted: the pinhole `intrinsics` apply directly to the saved\n  PNG. No depth — use `deproject` with `plane_z`. `side` is accepted as an\n  alias for `top`.\n\n`frames/NNNN_calib.json` per capture: for each camera `intrinsics` (3×3 K),\n`pose` (camera position + orientation **in the robot base frame** at capture\ntime), `image_size` [w,h], `distortion_model`, `distortion_coefficients`,\nplus a `_meta` entry with the robot joints, `ee_pose` and gripper fraction at\nthat instant. Projection convention: for a base-frame point X,\n`Xc = R^T (X - t)` (R = rotation matrix of `pose.rotation`, t = position),\npixel = `K @ (Xc / Xc[2])`. `deproject` is the exact inverse of this — you\nrarely need to do the math yourself.\n\n## Budget\n\n`status`/`help`/`state`/`deproject` are free. Everything else counts (the\ncap is shown by `status`). The session also has a wall-clock limit set in\nyour task prompt. Be deliberate: look (frames), think, then act.\n\n## Safety\n\n- Real forces, real objects. Never command the grasp point below the table.\n- Every move is slow and a human watches; the human may stop the session at\n  any moment, and the session may end without warning if anything looks unsafe.\n- If a move fails part-way the response still reports the achieved `ee_pose`;\n  re-observe before the next action.\n\n## Local tooling\n\n- `python3` (stdlib) is enough for `robot_client.py`.\n- numpy / PIL / scipy / cv2 are available in the interpreter\n  `<HOME>/yang_sh/gap_yam_affordance_check/graph-as-policy/.venv/bin/python`\n  (read-only use, for your own analysis scripts in `scratch/`).\n- `ffmpeg` is on PATH.\n- View any local image with your image-viewing tool.\n- The run is video-recorded from a third camera for the human record; you\n  have no access to that stream.\n",
  "reference": {
    "id": "20260903_pyramid_plain",
    "files": [
      {
        "path": "test_1.jpg",
        "bytes": 2732411,
        "url": "https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy/resolve/main/reference/20260903_pyramid_plain/test_1.jpg"
      },
      {
        "path": "top_camera.png",
        "bytes": 1569379,
        "url": "https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy/resolve/main/reference/20260903_pyramid_plain/top_camera.png"
      }
    ]
  },
  "videos": [
    {
      "camera": "top",
      "url": "https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy/resolve/main/videos/20260904_155618_paper_pyramid_tools1_01/top.mp4",
      "bytes": 61992775,
      "rec_start_s": null,
      "rec_stop_s": null
    },
    {
      "camera": "wrist",
      "url": "https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy/resolve/main/videos/20260904_155618_paper_pyramid_tools1_01/wrist.mp4",
      "bytes": 10928669,
      "rec_start_s": null,
      "rec_stop_s": null
    },
    {
      "camera": "side",
      "url": "https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy/resolve/main/videos_side/20260904_155618_paper_pyramid_tools1_01/side.mp4",
      "bytes": 8273358,
      "rec_start_s": 1788562583.0,
      "rec_stop_s": 1788563637.0
    }
  ]
}
```

[本条结构化检查记录](../records/agent_policy.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
