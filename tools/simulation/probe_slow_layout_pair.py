"""Four local rollouts. Match actions and proprioception across two visible die layouts."""
from __future__ import annotations

import argparse
from pathlib import Path

import mujoco
import numpy as np

from build_fineart_atomic_counterfactuals import digest, restore, robot_indices, save_json, sha256, snapshot
from build_fineart_object_forks import execute, store_clip
from fineart_action_protocol import parse_response
from fineart_atomic_observations import PickPlaceEvidence
from fineart_sft_source import require, window
from run_fineart_batch_forks import load_inputs
from run_fineart_guide_grasp import decode_controls, observation, plan, render, world_origin
from slow_sft import VERSION, result


def probe(source: Path, out: Path, offset_mm: int) -> None:
    src, manifest, path, model, poses, home, audit, gate = load_inputs(source)
    op = src["operations"][0]
    stage = next(s for s in op["stages"] if s["stage"] == "grasp")
    require(src["source_episode"] == 36743 and op["object"] == "cube" and op["arm"] == "right"
            and abs(model.opt.timestep * 600 - 1) < 1e-10, "Expected the 36743 first grasp at 600 Hz")
    with np.load(path) as f:
        original = f[stage["checkpoint_key"]]
    require(digest(original) == stage["checkpoint_sha256"] ==
            "b993f79735cfffd39012fb3ca466e6ab219d320ce04df5129cd615a75133f7cb", "Wrong parent state")
    spec = next(s for s in manifest["recipe"]["stages"] if s["id"] == "grasp")
    ev = PickPlaceEvidence(model, "cube", "right", poses[op["nominal_control_interval"][0] - 1],
                           home, audit["kinematic_grasp_plan"][0]["planned_target_cell_m"],
                           gate["bin_interior_xy_bounds_m"])
    qidx, _, _, act = robot_indices(model)
    contacts = np.ones((model.ngeom, model.ngeom), dtype=bool)
    traces, windows = {"parent": original}, []
    pair = f"ep36743_t1_y{offset_mm}"
    ticks = [30, 36, 60]
    with mujoco.Renderer(model, height=360, width=640) as renderer:
        for layout, dy in enumerate((-offset_mm, offset_mm)):
            fork = f"{pair}_{layout}"
            data = restore(model, original)
            data.qpos[ev.qadr + 1] += dy / 1000
            start = snapshot(model, data)
            traces[fork + "_shared_start"] = start
            mujoco.mj_forward(model, data)
            measurement = ev.observe(data.qpos, data.qvel)
            require(not measurement["robot_object_contact"] and all(
                c.dist >= -1e-4 for c in data.contact if ev.geom in (c.geom1, c.geom2)), "Initial contact conflict")
            state = observation(model, start, qidx)
            before = dict(step=0, time=0., state=state, checkpoint=digest(start),
                          images=render(model, start, out, digest(start), renderer),
                          pos_cm=((np.array(measurement["object_xyz_m"]) - world_origin(model))*100).tolist())
            for option, distance in zip("AB", (-offset_mm, offset_mm), strict=True):
                steps = [[f"move y {distance:+.1f}"], ["grip -16.14"], ["move z +130.0"]]
                ctx, text = plan(steps, ticks, state)
                control = decode_controls(model, start, qidx, act, ctx, text)
                run, receipt = execute(model, start, control, act, ev, contacts, spec, 20)
                require(run is not None, f"Physics rejected {fork}/{option}: {receipt}")
                clip = store_clip(traces, fork + "_" + option, model, start, control, run, receipt)
                end = run["terminal_state"]
                m = receipt["terminal_observation"]
                after = dict(step=sum(ticks), time=sum(ticks)/30, state=observation(model, end, qidx),
                             checkpoint=digest(end), images=render(model, end, out, digest(end), renderer),
                             pos_cm=((np.array(m["object_xyz_m"]) - world_origin(model))*100).tolist())
                meta = dict(schema_version=VERSION, source_dataset="lerobot/FineART", environment="sim",
                            source_episode=36743, source_episode_index=36743, episode_id=fork + "/" + option,
                            source_interval=op["source_task_control_interval"], split_group=src["split_group"],
                            source_manifest_sha256=src["source_manifest_sha256"], split="review_only",
                            parent_control_interval=stage["parent_control_interval"], parent_sha256=digest(original),
                            window_id=fork + "/" + option, fork_group_id=fork, layout_pair=pair, layout_dy_mm=dy,
                            intervention={"tick": 0, "arm": "right", "axis": "y", "move_mm": distance},
                            seed=None, simulator_version=mujoco.__version__, model_sha256=src["model_sha256"],
                            initial_state_id=digest(start), shared_start_sha256=digest(start),
                            task="Put the dice into the bin.", subtask="Grasp and lift the large violet die on the right with the right arm.",
                            action_profile=ctx["action_profile"], stage="grasp", option=option, clip=clip,
                            measurement=m, goal_met=receipt["goal"]["passed"], consecutive_ticks=spec["consecutive"])
                w = window(meta, before, after, ticks, parse_response(text))
                outcome = result(w)
                print(fork, option, outcome, flush=True)
                if not w["goal_met"]:
                    require(not m["robot_object_contact"] and np.linalg.norm(
                        np.array(m["object_xyz_m"])-measurement["object_xyz_m"]) < .005, "Ambiguous miss")
                windows.append(w)
    np.savez_compressed(out / "trace.npz", **traces)
    save_json(out / "probe.json", dict(windows=windows, trace_sha256=sha256(out / "trace.npz"),
              builder_sha256=sha256(Path(__file__)), parent_archive_sha256=src["rollouts_sha256"],
              scope="adapted_simulation_grasp_only", raw_real_replay_passed=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--offset-mm", type=int, default=40, choices=range(30, 66))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / "images").mkdir()
    try:
        probe(args.source, args.out, args.offset_mm)
    except Exception as exc:
        (args.out / "FAILED.txt").write_text(str(exc))
        raise
