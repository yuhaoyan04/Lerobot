#!/usr/bin/env python3
"""Replay controls at integration rate and validate restorable task checkpoints.

This verifies the saved native simulation only; it cannot establish real-world
calibration. Contact distances are measured at each mj_step collision evaluation.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mujoco
import numpy as np

from replay_fineart_episode import install_robot_state, sha256
from replay_fineart_modeled_prefix import robot_indices


def verify(run: Path, prepared: Path) -> dict:
    model = mujoco.MjModel.from_binary_path(str(run / 'model.mjb'))
    data = mujoco.MjData(model)
    prep = json.loads((prepared / 'preparation.json').read_text())
    with np.load(prepared / 'source_references.npz') as source:
        install_robot_state(model, data, source['states'][0])
    mujoco.mj_forward(model, data)
    _, _, _, actuators = robot_indices(model)
    with np.load(run / 'states.npz') as archive:
        arrays = {key: archive[key].copy() for key in archive.files}
    controls, poses, times = (arrays[k] for k in ('executed_references', 'qpos', 'simulation_times_s'))
    tasks = arrays['task_and_phase'][:, 0]
    if not len(times) or not np.isfinite(times).all() or not np.all(np.diff(times) > 0):
        raise ValueError('Invalid saved clock')
    interval = 1 / 30
    substeps = round(interval / model.opt.timestep)
    if abs(substeps * model.opt.timestep - interval) > 1e-10:
        raise ValueError('Control period is not an integer number of integration steps')
    object_geoms = {mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM,
                    'cube_geom' if obj['name'] == 'cube' else obj['name'] + '_geom') for obj in prep['objects']}
    if -1 in object_geoms:
        raise ValueError('Object missing from compiled model')
    state_spec = mujoco.mjtState.mjSTATE_INTEGRATION
    starts = set((np.flatnonzero(np.r_[True, tasks[1:] != tasks[:-1]])).tolist())
    snapshots, snapshot_indices = [], []
    maximum_penetration, maximum_table_penetration, maximum_error, maximum_clock = 0., 0., 0., 0.
    worst = None
    maximum_robot_environment_penetration = 0.
    pair_maxima = {}
    for frame, (control, expected, expected_time) in enumerate(zip(controls, poses, times)):
        if frame in starts:
            snapshot = np.empty(mujoco.mj_stateSize(model, state_spec))
            mujoco.mj_getState(model, data, snapshot, state_spec)
            snapshots.append(snapshot)
            snapshot_indices.append(frame)
        data.ctrl[actuators] = np.clip(control, *model.actuator_ctrlrange[actuators].T)
        for integration_step in range(substeps):
            before_time = float(data.time)
            mujoco.mj_step(model, data)
            if abs(data.time - before_time - model.opt.timestep) > 1e-9 or not np.isfinite(data.qpos).all():
                raise ValueError('Numerical reset or nonfinite integration state')
            for contact in data.contact:
                pair = (contact.geom1, contact.geom2)
                penetration = max(0., -float(contact.dist))
                if object_geoms.intersection(pair):
                    key = tuple(sorted(map(int, pair)))
                    pair_maxima[key] = max(pair_maxima.get(key, 0.), penetration)
                if object_geoms.intersection(pair) and penetration > maximum_penetration:
                    maximum_penetration = penetration
                    worst = {'control_index': frame, 'integration_substep': integration_step,
                             'collision_evaluation_time_s': before_time,
                             'geoms': [mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, g) for g in pair],
                             'geom_ids': list(map(int,pair)),
                             'bodies': [mujoco.mj_id2name(model,mujoco.mjtObj.mjOBJ_BODY,int(model.geom_bodyid[g])) for g in pair]}
                names = [mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, g) or '' for g in pair]
                owners = [mujoco.mj_id2name(model,mujoco.mjtObj.mjOBJ_BODY,int(model.geom_bodyid[g])) or '' for g in pair]
                is_robot = any(b.startswith('follower_') for b in owners)
                is_environment = any(b in ('green_bin_reconstructed','tabletop_link') for b in owners) or 'tabletop' in names
                if is_robot and is_environment:
                    maximum_robot_environment_penetration = max(maximum_robot_environment_penetration, penetration)
                if 'tabletop' in names and any(n.startswith('follower_') for n in names):
                    maximum_table_penetration = max(maximum_table_penetration, penetration)
        maximum_error = max(maximum_error, float(np.max(abs(data.qpos - expected))))
        maximum_clock = max(maximum_clock, abs(data.time - float(expected_time)))
    continuation_checks = []
    for start, snapshot in zip(snapshot_indices, snapshots):
        restored = mujoco.MjData(model)
        mujoco.mj_setState(model, restored, snapshot, state_spec)
        error = 0.
        stop = min(len(controls), start + 60)
        for frame in range(start, stop):
            restored.ctrl[actuators] = np.clip(controls[frame], *model.actuator_ctrlrange[actuators].T)
            mujoco.mj_step(model, restored, nstep=substeps)
            error = max(error, float(np.max(abs(restored.qpos - poses[frame]))))
        continuation_checks.append({'next_control_index': start, 'continuation_end_control_exclusive': stop,
                                    'max_qpos_error_mixed_units': error, 'passed': error < 1e-8})
    np.savez_compressed(run / 'task_checkpoints.npz', integration_states=np.array(snapshots),
                        next_control_indices=np.array(snapshot_indices), state_spec=np.array(int(state_spec)))
    deterministic = maximum_error < 1e-8 and maximum_clock < 1e-8
    result = {'schema_version': 'fineart_integration_replay_v1', 'deterministic_control_replay_passed': deterministic,
              'max_qpos_error_mixed_units': maximum_error, 'max_clock_error_s': maximum_clock,
              'integration_step_s': float(model.opt.timestep), 'integration_contact_evaluations': len(controls) * substeps,
              'max_object_penetration_m_integration_rate': maximum_penetration,
              'max_robot_table_penetration_m_integration_rate': maximum_table_penetration,
              'max_robot_environment_penetration_m_integration_rate': maximum_robot_environment_penetration,
              'penetration_limit_m': .003,
              'integration_contact_gate_passed': max(maximum_penetration,maximum_robot_environment_penetration) <= .003,
              'worst_object_contact': worst,
              'contact_pair_maxima': [{'geom_ids': list(pair), 'max_penetration_m': value,
                  'bodies': [mujoco.mj_id2name(model,mujoco.mjtObj.mjOBJ_BODY,int(model.geom_bodyid[g])) for g in pair]}
                  for pair,value in sorted(pair_maxima.items(),key=lambda item:-item[1])],
              'checkpoint_continuation_checks': continuation_checks,
              'all_checkpoints_continuation_passed': all(c['passed'] for c in continuation_checks),
              'checkpoint_semantics': 'mjSTATE_INTEGRATION immediately BEFORE next_control_index; exact current model only',
              'real_alignment_validated': False, 'training_run': False,
              'provenance': {'model_sha256': sha256(run / 'model.mjb'), 'states_sha256': sha256(run / 'states.npz'),
                             'verifier_sha256': sha256(Path(__file__))}}
    (run / 'integration_validation.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', required=True, type=Path)
    parser.add_argument('--prepared', required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(args.run, args.prepared), indent=2))


if __name__ == '__main__':
    main()
