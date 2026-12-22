# Fast-RUA-SFT-Action-Reasoning

[返回全部来源和格式目录](../README.md)

格式：`JSONL 工具调用 + TAR 图像包`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "Fast-RUA-SFT-Action-Reasoning/train.jsonl",
  "locator": "line=1",
  "bytes": 1114198398,
  "mtime_ns": 1797235092037875519
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

## 实际媒体

下图从该条样本的内嵌字节、视频 PTS、帧偏移或明确路径提取；不使用其他样本的图片替代。

### images_02.tar:images/097295efa87d3e36f6335c7460ffb3f9ecb36cbbf8635bd694bac9b289b51730.jpg

![实际媒体](../assets/097295efa87d3e36f6335c7460ffb3f9ecb36cbbf8635bd694bac9b289b51730.jpg)

### images_03.tar:images/ca396c2bea27f66f039b7a11360828617c128a5ccf092f1c7dab8689f3207c1e.jpg

![实际媒体](../assets/ca396c2bea27f66f039b7a11360828617c128a5ccf092f1c7dab8689f3207c1e.jpg)

## 实际字段与值

```json
{
  "id": "libero/libero/ep00001/t000",
  "images": [
    "images/ca396c2bea27f66f039b7a11360828617c128a5ccf092f1c7dab8689f3207c1e.jpg",
    "images/097295efa87d3e36f6335c7460ffb3f9ecb36cbbf8635bd694bac9b289b51730.jpg"
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "python",
        "description": "Run Python code in your persistent session (`robot`, `np` and `math` are defined; variables stay between calls). Returns what the code printed, the value of a final expression, and any error. Pictures from robot.look() follow the result.",
        "parameters": {
          "type": "object",
          "properties": {
            "code": {
              "type": "string",
              "description": "Python code to run."
            }
          },
          "required": [
            "code"
          ]
        }
      }
    }
  ],
  "messages": [
    {
      "role": "system",
      "content": {
        "source_chars": 24980,
        "preview": "# 1. Your job and the rules\n\nYou control a robot arm (a Franka Panda with a parallel gripper) whose base stands fixed at a\ntable - or on the floor - in the LIBERO simulator, through one tool, `python(code)`. It runs your\ncode in a persistent Python session where `robot`, `np` (numpy) and `math` are defined; variables,\nfunctions and imports stay from one call to the next. A call returns what the code printed, the\nvalue of its last expression and any error - nothing else, so print what you need. Pictures appear\nonly when you call `robot.look(...)`.\n\nWorking through the task:\n- The episode ends when the step budget is spent (the task card gives it). Every motion uses\n  steps (one step is one control step, 0.05 s of simulated time). Thinking, looking and measuring\n  use none: the simulation stands still while you think. The step budget is tight: it is the\n  benchmark's own limit, and a pick and place without trouble already takes 130-160 steps. Plan\n  the motions before the first one and spend steps only on motions that move the task on\n  (section 6, Budget). Let each reply's code carry a whole phase of the work.\n- Compare the latest observations with the instruction. If something is unclear, inspect it\n  before choosing the next action.\n\nThe session is sandboxed: you may import numpy, math, cv2, json, re, itertools, collections,\nstatistics, random and similar modules; there is no file access outside your working directory,\nno network and no processes. `help(robot.goto)` prints a function's description.\n\n# 2. The world and the robot\n\nUnits are metres and degrees. One frame for everything, the **arm frame**: origin at the arm's\nbase plate, x forward (from the arm toward the workspace), y to its left, z up. The robot does not\nmove, so the frame holds for the whole episode. The table (or the floor) the robot works on lies\nclose to z = 0; measure it rather than assume it.\n\nThe robot:\n- One arm with a parallel gripper on a fixed base: nothing drives, and what the arm cannot reach\n  from where it stands stays out of reach.\n- Two cameras. **agentview** stands across the workspace from the robot, facing it and looking down\n  at the table: the top of its picture is the robot's side, and the robot's left (+y) is on the\n  picture's right. The arm hides what is behind it in that view. **wrist** sits on the hand,\n  looking where the fingers point; with the hand pointing straight down at yaw 0, up in its picture\n  is +x and right is -y. Pictures are 512 x 512. Both cameras also give a depth picture, so\n  outlines measure in 3-D directly (section 4).\n- Pixels are (x, y) = (column, row) from the top-left corner. Every tool that takes or gives\n  pixels uses this order.\n- The instructions say left, right, front and back as a person sees the scene from the agentview\n  camera, facing the robot: \"left\" is the left of the agentview picture, which is the robot's right\n  (-y); \"right\" is +y; \"front\" is the side nearer that camera (+x), \"back\" the side nearer the\n  robot (-x).\n\nThe grasp point and the gripper's angles:\n- Motions drive the arm's **grasp point**: the middle between the finger pads. The fingertips\n  reach about 1 cm beyond it, so pointing straight down it cannot go lower than about 1 cm above\n  the surface under it.\n- Orientation is three angles. `pitch`: 0 points level, 90 straight down, -90 straight up. `yaw`:\n  the heading of the pointing direction, 0 along +x (away from the arm), +90 along +y (to the\n  left). `roll` turns the fingers about the pointing direction, + clockwise seen from behind the\n  hand. At roll 0 the fingers close along the horizontal line across the pointing direction.\n- Pointing straight down, `yaw` alone sets how the fingers lie: at yaw 0 they close along y, at\n  yaw 90 along x; in general across the heading `yaw`. Within 10 degrees of straight down, results\n  print the angles this way: heading as `yaw`, `roll` 0.\n- A pitch past 90 tips the pointing direction on over, back toward where the yaw comes from (pitch\n  120 = 30 degrees past straight down). The same hand can be written two ways (pitch p, yaw y, roll\n  r is pitch 180 - p, yaw y + 180, roll r + 180): results print the way nearer what you asked.\n- The task card gives the start pose. Angles you leave out of a motion keep the ones you last\n  asked for (after `home()`, the start pose's pitch and yaw), not where a contact or a reach limit\n  left the hand. `roll` stays 0 until you ask for another.\n\nReach: the arm reaches from its shoulder, about a third of a metre above the base plate. Far\ncorners of the workspace, points close to the base and low points far away are hard to reach, and\nfar from the shoulder the hand is less exact. `robot.goto(..., dry_run=True)` says whether a pose\nis reachable, without moving anything; when one is not, ask for another pitch, height or approach\ndirection.\n\n# 3. The `robot` API\n\nCameras are named 'agentview' and 'wrist'. There is one arm, so motions name no arm.\n\nMotion - uses steps; each call returns when the motion is done:\n\n| call | what it does | returns |\n|---|---|---|\n| `robot.goto(xyz, pitch=, yaw=, roll=, grip=)` | moves the grasp point to `xyz` with those angles in a straight line, turning the hand on the way; `grip` ('open', 'close' or 0..1) starts as the move starts: open on the approach with it, but let go of a held object with `gripper` once there | Move |\n| `robot.goto(by=(dx, dy, dz))` | moves relative to where it is (with `xyz` too: relative to `xyz`) | Move |\n| `robot.goto(..., dry_run=True)` | only checks whether the pose is reachable (not whether something is in the way); nothing moves | Move |\n| `robot.goto(..., speed=0.05)` | the same at most that many m/s (0.01 to 0.25, the most and the default), turning slower in proportion; `arc` takes it too | Move |\n| `robot.arc(center, angle, axis='z')` | swings the grasp point by `angle` degrees around the line through `center` along `axis` ('x', 'y', 'z', '-z' or a direction), turning the hand with it by the same angle about the same axis (about 'y' that changes the pitch): the path of a handle about its hinge; + is counter-clockwise seen from the axis's tip (about 'z': seen from above, so a point ahead of `center` swings to the left); at most 180 at a time | Move |\n| `robot.gripper(opening)` | 'open', 'close' or 0..1 (1 = 8 cm between the pads, 0.5 = 4 cm) | Grip |\n| `robot.home()` | lifts (if low) and brings the hand back to its start pose; the gripper is left as it is | Homing |\n| `robot.wait(n)` | holds everything still for n steps (n <= 400) | Waited |\n\nSeeing and measuring - no steps used:\n\n| call | what it does | returns |\n|---|---|---|\n| `robot.look(cams='all', grid=, marks=, masks=, crop=, zoom=, tile=)` | attaches the current picture(s) to this call's result (see section 4) | Picture |\n| `robot.find(cam, 'black bowl')` | outlines every instance the words describe, best first | list of Mask |\n| `robot.find(cam, at=(x, y))` | outlines the object under that pixel | list of Mask |\n| `robot.find(cam, points=[(x, y), ...], labels=[1, 0, ...])`, `box=(x0, y0, x1, y1)` | outline from several points (1 = on the object, 0 = not on it) or a box | list of Mask |\n| `robot.measure(target)` | 3-D position, top, size and grasp angle of one object from the depth pictures; `target` is words, a Mask, `(cam, (x, y))`, a list of Masks of the same object in different cameras, or a Thing measured before | Thing |\n| `robot.to_world(cam, (x, y))` | the point seen at a pixel, from the depth picture; `z=` or `pair=(cam2, (x2, y2))` (section 4) | Spot |\n| `robot.to_pixel(xyz, cam)` | where a point appears in a camera's picture now, or None | (x, y) |\n\nReading - no steps used:\n\n| call | what it gives |\n|---|---|\n| `robot.task` | instruction, steps used and left, the start pose |\n| `robot.state()` | grasp point, angles, gripper, holding, distance from the start pose; steps. Fields: `.at`, `.angles`, `.gripper`, `.holding` |\n| `robot.image(cam)` | the current picture as an RGB numpy array (512, 512, 3) |\n| `robot.depth(cam)` | the current depth picture (512, 512): metres along the camera's axis |\n| `robot.camera(cam)` | a camera's focal length, centre and pose now |\n| `robot.things` | every object measured so far (the latest measurement of each) |\n\nResults print as one line or a few, with problems first. Their fields can be used in code:\n\n```\nMove: at (0.512, -0.083, 0.081) pitch 90 yaw 12 roll 0  ±2 mm 1°  18 steps  [262 steps left]\n```\n`.ok` (reached and not blocked), `.reached`, `.blocked`, `.at`, `.angles`, `.steps`. A pose that\ncannot be reached raises `NotExecuted` (`Move: NOT executed` with the reason): nothing moved, and\nthe rest of the cell does not run. `BLOCKED`: the hand stopped short - it is pressing on something.\n`short of target`: it ended farther from the target than usual.\n\n```\nGrip: closed on something ~3.4 cm wide (holding)  12 steps  [250 steps left]\n```\n`.holding` (True: the fingers stopped on something; False: open, or closed fully; None: still\nmoving), `.width_m`, `.opening`.\n\n```\nThing#3 'black bowl'  center (0.612, 0.083, 0.021)  top 0.047  size 0.131×0.128×0.052  grip_yaw None  on z -0.011  2 views (agentview, wrist)\n```\n`.center` (x, y, z: the middle of what the cameras see of it), `.top` (its highest point), `.size`\n(length, width, height), `.grip_yaw` (the yaw that closes down-pointing fingers across its narrow\nside; None when round: any yaw), `.on_z` (the height of its lowest visible point - about the surface\nit stands on; `.on` is the same as text), `.views`, `.masks`. A warning comes first when there is\none. When the object is not found it prints `NOT FOUND` with the reason, and `.center` raises\nNotFound.\n\n```\nMask#7 agentview 'black bowl' score 0.91  centroid (312, 233)  box (291, 210)-(333, 258)  1520 px\nSpot (0.612, 0.083, 0.047) from agentview (312, 220) on the depth picture  (~1.9 mm per pixel)\n```\n\nErrors are Python exceptions with a message saying what to change: `ValueError` (bad or impossible\narguments; nothing happened), `NotExecuted` (a motion that cannot be done; nothing moved),\n`NotFound`, `RobotError` (`NotExecuted` is one); the names are defined in the session. Catch them\nin code when you have a plan B, or check a doubtful pose first with `dry_run=True`, which reports\ninstead of raising.\n\n# 4. Seeing and measuring\n\nEvery camera gives a colour and a depth picture. An outline's pixels, with their depth, are points\non the surface the camera sees, so a measurement needs no guessing of heights - but only the\nsurfaces the cameras see are measured.\n\nA good order of work:\n1. **Look.** `robot.look('all', tile=True)` puts both cameras side by side in one picture.\n   `robot.look('agentview', grid=True)` draws a pixel grid. To read a pixel you will point at,\n   enlarge the region around it: `robot.look('agentview', crop=(x0, y0, x1, y1), zoom=3)`; the\n   labels on an enlarged picture are still full-picture pixels, so pass what you read as it is.\n2. **Find.** `robot.find('agentview', 'black bowl')` returns every instance, best first. The words\n   find by appearance: \"left\", \"second\" or \"nearest\" do not pick an instance - choose among the\n   masks by their centroids, or point at the one you mean: `robot.find('agentview', at=(312, 233))`.\n   Points (`labels` 1 on it, 0 not on it) or a `box` separate touching things. Check outlines with\n   `robot.look('agentview', masks=[m1, m2])` before acting on them.\n3. **Measure.** `robot.measure('black bowl')` outlines it in every camera that sees it and merges\n   their points; `robot.measure(mask)` (or `('agentview', (x, y))`) starts from one outline and\n   finds the same object in the other camera. Words measure the best match and list the other\n   matches with their positions: measure the one you mean by a Mask or a pixel.\n4. **Measure again from close by** when it matters: before a grasp, and whenever the Thing says it\n   was seen by one camera only. Seen from one side, the far half of an object is hidden, so its\n   centre comes out toward the camera by up to half its depth and its footprint is too short. Bring\n   the wrist camera 25-35 cm above it, pointing down (or in front of it, pointing at it), and\n   `robot.measure(thing)`: the wrist view shows its top and outline.\n5. **Check before committing** a motion near objects and fixtures: draw the target -\n   `robot.look('wrist', marks=[('world', xyz, 'target')])` - or ask `robot.to_pixel(xyz, cam)`.\n\nFixtures (drawers, doors, handles, knobs, racks, the table) are measured the same way: name the\npart (`'drawer handle'`, `'stove knob'`) or point at it. `robot.to_world(cam, (x, y))` gives the\nsurface point at a pixel directly from the depth picture: handy for a handle, the edge of a door,\na spot on the table or inside a container.\n\nGood to know:\n- Everything reads the CURRENT pictures. After anything moved, positions from before are stale:\n  `robot.measure(thing)` measures the object again near where it was.\n- agentview sees the whole workspace from about a metre away: small things are a few dozen pixels\n  wide there, and their sides facing the robot are hidden. The wrist camera gives the close view.\n- The robot's own pixels are left out of measurements. An object behind or under the arm is\n  partly hidden: lift the arm or move it aside (or `robot.home()`) before measuring there. A held\n  object measures badly; work out where it is from the gripper.\n- Read the ⚠ and notes of every Thing before using it: few depth points, one view, other matches.\n  Shiny, dark or transparent surfaces can give holes in the depth picture.\n- A mask is the best match for the words, not proof of identity: a low score, an odd place or a\n  size that does not fit means it found something else. Scenes often hold look-alike things (two\n  bowls, two mugs, several boxes): check with `robot.look(cam, masks=[...])` that the outline is\n  the one the instruction means. Where the instruction tells them apart by a relation (\"the bowl\n  next to the plate\", \"the left plate\"), work the relation out from the measured positions\n  (section 2 says which way left and right are meant).\n- `robot.to_world(cam, (x, y))`: `mm per pixel` is how far a one-pixel slip moves the point; near\n  an edge the depth may belong to what lies behind. With `z=0.05` it is where the pixel's ray meets\n  the plane z = 0.05 (use it when you know the height). With `pair=(cam2, (x2, y2))` - the same\n  point seen in a second camera - it triangulates and reports how far apart the two rays pass: more\n  than about 5 mm means the two pixels are not the same point.\n- `robot.image(cam)` and `robot.depth(cam)` give the raw pictures for your own analysis (colours,\n  cv2, depth edges).\n\n# 5. Moving and handling things\n\nHow motions run:\n- `goto` moves the grasp point in a straight line at up to 25 cm/s (or the `speed` asked for),\n  turning the hand on the way. A straight line can sweep through things: near objects and fixtures\n  keep moves short, and to cross over something, lift first (each leg a straight line). `home()`\n  lifts first when low, then swings the arm's joints back to where they started (the hand's way\n  curves): near an open door or drawer, first move the hand clear of it, or it may push it shut.\n- The arm cannot work stretched out straight. A pose it would hold with the elbow nearly straight,\n  or a straight line passing through such poses, is refused as out of reach (a long way out while\n  the hand turns a lot swings the wrist out: go in two moves). A Move, a grip or a wait in which\n  the elbow straightens that far anyway stops, and the arm goes back part of the way it came, which\n  bends the elbow, with a note: aim nearer the arm or at another pitch. While the arm is stretched\n  that far, only `home()` moves it.\n- Pressing hard on something with the elbow open wider than a right angle (the hand, the wrist\n  or the forearm against a fixture) would snap the elbow straight: such a motion stops at once and\n  the arm pulls the hand 5 cm back toward the shoulder, with a note. Look what it touched, and come\n  from another side or pitch.\n- A pose that cannot be reached is not executed: the result says why (too far from the shoulder,\n  or how close the hand would get). The base cannot move closer, so ask for another pitch, height\n  or approach direction rather than resending the same numbers.\n- `BLOCKED` means the hand is pressing on something - an object, the table, a cabinet, a door.\n  Look before going on: something may have been pushed or knocked over. A Move that stopped short\n  \"and was not getting closer\" touches something too, or the arm is at the edge of what it can do\n  there.\n- Low and far with a level hand is often out of reach; pointing down, or a pitch near 45 degrees,\n  reaches lower. Far from the shoulder the hand is less exact.\n- Rough costs: a 10 cm move about 15-20 steps (at `speed=0.05` about 45-50), 30 cm about 30-40,\n  turning the hand 90 degrees about 45, a gripper change about 15, `home` about 70. A move that also\n  turns the hand costs about the larger of the two, not their sum. Every Move, Grip and Homing\n  prints what it used and what is left.\n- The two fingers are alike, so roll r and roll r + 180 grip the same, but one of them may turn the\n  hand much less. From pointing down at yaw 0 (the start), levelling the hand with the fingers\n  closing up-down: pointing right (yaw -90), roll -90 turns it 90 degrees and roll 90 about 180\n  (some 30 steps more); pointing left (yaw 90), the other way round.\n- Steps are scarce, replies much less so. Let one cell carry a whole phase - approach, grasp,\n  check, lift, carry, place, check - with tests in the code between the motions (section 6).\n\nThe gripper:\n- An opening g (0..1) leaves a gap of about g × 8 cm between the pads.\n- It is position-controlled: `'close'` squeezes whatever is between the pads and keeps squeezing\n  while the arm moves. An opening wider than the object does not hold it. Carry things closed.\n- After closing, `holding` and the width say what is in the fingers: holding with a width near",
        "truncated": true
      }
    },
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "# Task card\n\nInstruction (from the benchmark; it is authoritative): 'place alphabet soup and tomato sauce into basket'\nTask: libero_10_lan_t0 (LIBERO-PRO, task 0 of libero_10_lan)\nStep budget: 520 steps (26 s of simulated time) for the whole episode (used so far: 0).\nStart pose of the hand (robot.home() returns to it): grasp point (0.452, 0.000, 0.261), pitch 87 yaw 0 roll 0, gripper opening 0.97.\nThe arm frame has its origin at the arm's base plate, x forward (toward the workspace), y to the left, z up; the robot does not move.\nPictures 1-2 below: agentview (across the workspace, facing the robot and looking down at the table in front of it); wrist (on the hand, looking where the fingers point), at the start; they stay in the conversation.\n\nYou have up to 60 replies and 30 minutes for this episode; the simulation stands still while you think.\n"
        },
        {
          "type": "text",
          "text": "[picture 1: agentview at the start]"
        },
        {
          "type": "image",
          "image": "images/ca396c2bea27f66f039b7a11360828617c128a5ccf092f1c7dab8689f3207c1e.jpg"
        },
        {
          "type": "text",
          "text": "[picture 2: wrist at the start]"
        },
        {
          "type": "image",
          "image": "images/097295efa87d3e36f6335c7460ffb3f9ecb36cbbf8635bd694bac9b289b51730.jpg"
        }
      ]
    },
    {
      "role": "assistant",
      "content": "I’ll locate both cans and the basket, then place the cans inside one at a time.\n",
      "tool_calls": [
        {
          "id": "call_2hpXjEYcxsVHKkmQJFkVkk0y",
          "type": "function",
          "function": {
            "name": "python",
            "arguments": {
              "code": "print(robot.task)\nprint(robot.measure('alphabet soup'))\nprint(robot.measure('tomato sauce'))\nprint(robot.measure('basket'))\nrobot.look('agentview', grid=True)"
            }
          }
        }
      ]
    }
  ],
  "meta": {
    "benchmark": "libero",
    "suite": "libero",
    "task": "libero_10_lan_t0",
    "seed": 0,
    "episode_success": true,
    "turn_index": 0,
    "image_details": [
      "auto",
      "auto"
    ],
    "loss_weight": 1.0,
    "episode": "libero/libero/ep00001"
  }
}
```

[本条结构化检查记录](../records/fast_rua_reason.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
