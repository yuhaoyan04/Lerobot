"""Re-execute the four archived Y-offset trials without a renderer or raw dataset."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import mujoco as mj
import numpy as np

ROOT = Path(__file__).resolve().parents[2] / "data/derived/FineART/slow-sft-v0.6/probe40"
MODEL = "9a13076e0ada11c400ec6d242911bcabe3842c0a014ff18fb83781b858bedbc1"
STATE = mj.mjtState.mjSTATE_INTEGRATION


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def bilateral(model: mj.MjModel, data: mj.MjData) -> bool:
    cube = model.geom("cube_geom").id
    sides = set()
    for contact in data.contact:
        if contact.efc_address < 0 or contact.dist > 1e-5 or cube not in contact.geom:
            continue
        other = contact.geom2 if contact.geom1 == cube else contact.geom1
        for side in ("left", "right"):
            if model.geom(other).name.startswith(f"follower_right_gripper_{side}_"):
                sides.add(side)
    return len(sides) == 2


def replay(model: mj.MjModel, arrays: np.lib.npyio.NpzFile, w: dict) -> bool:
    name = w["window_id"]
    clip = w["clip"]
    start = arrays[w["fork_group_id"] + "_shared_start"]
    require(hashlib.sha256(start.tobytes()).hexdigest() == clip["start_sha256"], name)
    controls = arrays[clip["controls_key"]]
    qpos, qvel = arrays[clip["qpos_key"]], arrays[clip["qvel_key"]]
    require(controls.shape == (sum(w["step_ticks"]), 14) and np.isfinite(controls).all(), name)
    actuators = [model.actuator(f"follower_{arm}_{joint}").id for arm in ("left", "right")
                 for joint in [*(f"joint_{j}" for j in range(6)), "gripper"]]
    data = mj.MjData(model)
    mj.mj_setState(model, data, start, STATE)
    offset = model.jnt_qposadr[model.body("cube").jntadr[0]]
    z0 = data.qpos[offset + 2]
    checks = []
    for i, control in enumerate(controls, 1):
        data.ctrl[actuators] = control
        mj.mj_step(model, data, nstep=20)
        if not (np.array_equal(data.qpos, qpos[i]) and np.array_equal(data.qvel, qvel[i])):
            raise ValueError(f"{name}: state drift at tick {i}")
        if i > len(controls) - 3:
            # Refresh contacts on a copy to avoid perturbing the integration state.
            observer = mj.MjData(model)
            observer.qpos[:] = data.qpos
            observer.qvel[:] = data.qvel
            mj.mj_forward(model, observer)
            checks.append(bilateral(model, observer) and data.qpos[offset + 2] - z0 >= .03)
    terminal = np.empty(mj.mj_stateSize(model, STATE))
    mj.mj_getState(model, data, terminal, STATE)
    require(hashlib.sha256(terminal.tobytes()).hexdigest() == clip["end_sha256"], name)
    require(all(checks) == w["goal_met"] == clip["goal"]["passed"], name)
    print(f"{name}  dz={(data.qpos[offset + 2]-z0)*1000:+.2f} mm  grasp={all(checks)}")
    return all(checks)


def main() -> None:
    probe = json.loads((ROOT / "probe.json").read_text())
    require(mj.__version__ == "3.3.7", "Use mujoco==3.3.7 for this compiled model")
    require(hashlib.sha256((ROOT / "model.mjb").read_bytes()).hexdigest() == MODEL, "Model mismatch")
    require(hashlib.sha256((ROOT / "trace.npz").read_bytes()).hexdigest() == probe["trace_sha256"], "Trace drift")
    model = mj.MjModel.from_binary_path(str(ROOT / "model.mjb"))
    require(abs(model.opt.timestep * 600 - 1) < 1e-10, "Clock mismatch")
    with np.load(ROOT / "trace.npz", allow_pickle=False) as arrays:
        outcomes = [replay(model, arrays, w) for w in probe["windows"]]
    require(outcomes == [True, False, False, True], "Expected a choice reversal")


if __name__ == "__main__":
    main()
