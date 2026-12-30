#!/usr/bin/env python3
"""Export continuous and per-object review GIFs from saved adapted-simulation states.

This exporter only reads a completed run. It never advances the simulator or
copies/chunks its state arrays into review artifacts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import mujoco
import numpy as np
from PIL import Image, ImageDraw

from export_fineart_numbered_review import fonts

WIDTH, HEIGHT = 480, 270
CANVAS = (960, 420)
MICRO = {1: (1, 'approach'), 2: (2, 'grasp-carry'), 3: (2, 'grasp-carry'),
         4: (3, 'release-withdraw'), 5: (3, 'release-withdraw'), 6: (3, 'release-withdraw')}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def save_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n')


def sampled_indices(start: int, stop: int, stride: int) -> list[int]:
    """Indices in [start, stop), retaining both ends of a nonempty interval."""
    if stop <= start:
        raise ValueError('Cannot render an empty interval')
    result = list(range(start, stop, stride))
    if result[-1] != stop - 1:
        result.append(stop - 1)
    return result


def gif_durations(times: np.ndarray, indices: list[int], end_time: float | None = None) -> tuple[list[int], float]:
    dt = float(np.median(np.diff(times)))
    end_time = float(times[-1] + dt) if end_time is None else float(end_time)
    ticks = np.round((np.r_[times[indices], end_time] - float(times[0])) * 100).astype(np.int64)
    durations = (np.diff(ticks) * 10).astype(int).tolist()
    if not durations or min(durations) <= 0:
        raise ValueError('Requested FPS exceeds GIF centisecond time resolution')
    return durations, end_time


def render_frame(model: mujoco.MjModel, data: mujoco.MjData, renderer: mujoco.Renderer,
                 qpos: np.ndarray, qvel: np.ndarray, time_s: float, task: int, micro: int,
                 task_count: int, main_step: int, main_name: str, wrist_camera: str, gate: str, quality: bool,
                 big, normal, small) -> Image.Image:
    data.qpos[:] = qpos
    data.qvel[:] = qvel
    mujoco.mj_forward(model, data)
    images = []
    for camera in ('cam_high', wrist_camera):
        renderer.update_scene(data, camera=camera)
        images.append(Image.fromarray(renderer.render().copy()))

    canvas = Image.new('RGB', CANVAS, '#111827')
    draw = ImageDraw.Draw(canvas)
    draw.text((10, 2), 'NEW ADAPTED SIM CONTROLS | NOT SOURCE REPLAY', font=big, fill='#fbbf24')
    draw.text((10, 43), f'MAIN PHASE {task}/{task_count}: {main_name} | sim t={time_s:.3f}s', font=normal, fill='white')
    micro_name = {0: 'settling', **{k: v[1] for k, v in MICRO.items()}}.get(micro, f'unknown microphase {micro}')
    draw.text((10, 70), f'ACTION STEP {main_step}/3: {("settling", "approach", "grasp-carry", "release-withdraw")[main_step]} | {micro_name}', font=small, fill='white')
    for column, (image, camera) in enumerate(zip(images, ('cam_high | overhead', wrist_camera))):
        x = column * WIDTH
        draw.text((x + 8, 96), camera, font=small, fill='#cbd5e1')
        canvas.paste(image, (x, 116))
    draw.text((10, 390), f'PHYSICAL QUALITY: {gate} | independent validation', font=small,
              fill='#4ade80' if quality else '#f87171')
    return canvas


def write_gif(path: Path, frames: list[Image.Image], durations: list[int], expected_ms: float) -> int:
    quantized = [frame.quantize(colors=256, method=Image.Quantize.FASTOCTREE) for frame in frames]
    quantized[0].save(path, save_all=True, append_images=quantized[1:], duration=durations,
                      loop=0, disposal=2, optimize=False)
    actual = 0
    with Image.open(path) as gif:
        if gif.n_frames != len(frames):
            raise ValueError(f'GIF encoded {gif.n_frames} frames, expected {len(frames)}')
        for i in range(gif.n_frames):
            gif.seek(i)
            actual += int(gif.info['duration'])
    if abs(actual - expected_ms) > 20:
        raise ValueError(f'GIF duration changed: {actual}ms vs {expected_ms:.1f}ms')
    return actual


def contact_sheet(path: Path, frames: list[Image.Image], records: list[dict], title: str,
                  normal, small) -> None:
    chosen = sorted(set((0, len(frames) // 2, len(frames) - 1)))
    sheet = Image.new('RGB', (960, 352 * len(chosen)), '#111827')
    draw = ImageDraw.Draw(sheet)
    for row, index in enumerate(chosen):
        y = row * 352
        r = records[index]
        draw.text((8, y + 4), f'{title} | t={r["simulation_time_s"]:.3f}s | frame {r["frame_index"]}',
                  font=normal, fill='white')
        sheet.paste(frames[index].crop((0, 96, 960, 420)), (0, y + 28))
    sheet.save(path, quality=93)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True, help='Saved run with model.mjb, states.npz, audit.json')
    parser.add_argument('--out', type=Path, required=True, help='Fresh output directory')
    parser.add_argument('--prepared', type=Path, help='Matching preparation directory with preparation.json provenance')
    parser.add_argument('--fps', type=float, default=4., help='Review playback sample rate (default: 4 fps)')
    args = parser.parse_args()
    run, out = args.run.resolve(), args.out.resolve()
    if not 0 < args.fps <= 15:
        raise ValueError('--fps must be in (0, 15]')
    if not run.is_dir():
        raise ValueError(f'Run directory does not exist: {run}')
    required = [run / 'model.mjb', run / 'states.npz', run / 'audit.json', run / 'independent_validation.json']
    missing = [str(p) for p in required if not p.is_file()]
    if missing:
        raise ValueError(f'Missing saved-run inputs: {missing}')
    if out.exists() and any(out.iterdir()):
        raise ValueError('Output directory must be fresh and empty')
    out.mkdir(parents=True, exist_ok=True)

    audit = json.loads((run / 'audit.json').read_text())
    validation = json.loads((run / 'independent_validation.json').read_text())
    object_rows = audit.get('objects')
    if not isinstance(object_rows, list) or not object_rows:
        raise ValueError('audit.json must contain the task-ordered objects list')
    object_names = [str(obj['name']) for obj in object_rows]
    task_object_order = audit.get('task_object_order', object_names)
    if (not isinstance(task_object_order, list) or len(task_object_order) != len(object_names)
            or set(task_object_order) != set(object_names)):
        raise ValueError('audit.task_object_order must list each audited object exactly once')
    objects = {i + 1: str(name) for i, name in enumerate(task_object_order)}
    task_count = len(objects)
    arm_plan = audit.get('arm_plan')
    if arm_plan is None and audit.get('source_episode') == 36743 and task_count == 4:
        arm_plan = 'RLRR'
    if isinstance(arm_plan, str):
        arm_plan = arm_plan.upper().replace(',', '').replace(' ', '')
        if len(arm_plan) != task_count or any(arm not in 'LR' for arm in arm_plan):
            raise ValueError('audit.arm_plan must encode one L/R wrist assignment per task')
        task_wrist_cameras = {task: ('cam_left_wrist' if arm == 'L' else 'cam_right_wrist')
                              for task, arm in enumerate(arm_plan, start=1)}
    else:
        task_wrist_cameras = {}
    integration_path = run / 'integration_validation.json'
    integration = json.loads(integration_path.read_text()) if integration_path.is_file() else None
    prepared = args.prepared.resolve() if args.prepared else None
    preparation_path = (prepared / 'preparation.json') if prepared else None
    preparation = json.loads(preparation_path.read_text()) if preparation_path and preparation_path.is_file() else None
    if prepared and preparation is None:
        raise ValueError(f'Prepared directory lacks preparation.json: {prepared}')
    if preparation and preparation.get('scope', {}).get('episode') != audit.get('source_episode'):
        raise ValueError('Preparation episode does not match the saved run source episode')
    with np.load(run / 'states.npz', allow_pickle=False) as archive:
        needed = {'qpos', 'qvel', 'simulation_times_s', 'task_and_phase'}
        if not needed.issubset(archive.files):
            raise ValueError(f'State archive missing {sorted(needed - set(archive.files))}')
        qpos, qvel = archive['qpos'].copy(), archive['qvel'].copy()
        times, labels = archive['simulation_times_s'].copy(), archive['task_and_phase'].copy()
    if qpos.ndim != 2 or qvel.ndim != 2 or len(qpos) != len(qvel) or len(times) != len(qpos):
        raise ValueError('State arrays have inconsistent frame counts')
    if labels.shape != (len(times), 2) or len(times) < 2:
        raise ValueError('task_and_phase must have shape [frames, 2]')
    if not all(np.isfinite(a).all() for a in (qpos, qvel, times)) or not np.all(np.diff(times) > 0):
        raise ValueError('Saved states/timestamps must be finite with strictly increasing simulation time')
    if np.any(np.diff(labels[:, 0]) < 0):
        raise ValueError('Task labels are discontinuous or move backwards')
    pairs = {tuple(map(int, row)) for row in labels}
    if not all((task, micro) in pairs for task in objects for micro in range(1, 6)):
        raise ValueError(f'Expected tasks 1..{task_count} and microphases 1..5 in saved state labels')
    if any((task == 0 and micro != 0) or (task != 0 and micro not in MICRO) for task, micro in pairs):
        raise ValueError('Unknown microphase value in saved state labels')

    model = mujoco.MjModel.from_binary_path(str(run / 'model.mjb'))
    camera_names = {mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_CAMERA, i) for i in range(model.ncam)}
    if not {'cam_high', 'cam_right_wrist', 'cam_left_wrist'}.issubset(camera_names):
        raise ValueError(f'Model is missing required review cameras: {camera_names}')
    data = mujoco.MjData(model)
    renderer = mujoco.Renderer(model, width=WIDTH, height=HEIGHT)
    integration_pass = (integration or {}).get('integration_contact_gate_passed')
    required_integration_checks = ('integration_contact_gate_passed', 'deterministic_control_replay_passed',
                                   'all_checkpoints_continuation_passed')
    integration_checks_pass = integration is not None and all(integration.get(key) is True for key in required_integration_checks)
    gate_checks_pass = (bool(validation.get('task_proxy_passed'))
                        and bool(validation.get('sampled_rigid_contact_quality_passed'))
                        and integration_checks_pass)
    gate_pass = bool(gate_checks_pass)
    gate_label = 'PENDING' if integration is None else ('PASS' if gate_pass else 'FAIL')
    big, normal, small = fonts()
    rate = 1. / float(np.median(np.diff(times)))
    stride = max(1, int(round(rate / args.fps)))
    all_indices = set(sampled_indices(0, len(times), stride))
    transition_indices = set()
    for boundary in np.flatnonzero(np.any(labels[1:] != labels[:-1], axis=1)) + 1:
        transition_indices.update((int(boundary), int(boundary - 1)))
    all_indices.update(transition_indices)
    all_indices = sorted(all_indices)
    task_intervals = {}
    render_indices = set(all_indices)
    for task in objects:
        task_rows = np.flatnonzero(labels[:, 0] == task)
        start, stop = int(task_rows[0]), int(task_rows[-1]) + 1
        task_indices = sorted(({i for i in all_indices if start <= i < stop}
                               | {start, stop - 1}
                               | {i for i in transition_indices if start <= i < stop}))
        task_intervals[task] = (start, stop, task_indices)
        render_indices.update(task_indices)
    render_indices = sorted(render_indices)
    durations, gif_end = gif_durations(times, all_indices)
    frame_cache: dict[int, Image.Image] = {}
    all_records = []
    try:
        for n, frame_index in enumerate(render_indices):
            task, micro = map(int, labels[frame_index])
            if task == 0:
                step, main_name = 0, 'initial settling'
            else:
                step, _ = MICRO.get(micro, (-1, 'unknown'))
                main_name = objects.get(task, 'unknown object')
            wrist_map = audit.get('task_wrist_cameras', {})
            wrist_camera = wrist_map.get(str(task), wrist_map.get(task)) if isinstance(wrist_map, dict) else None
            wrist_camera = wrist_camera or task_wrist_cameras.get(task)
            if wrist_camera not in ('cam_left_wrist', 'cam_right_wrist'):
                wrist_camera = 'cam_left_wrist' if 'violet' in main_name.lower() else 'cam_right_wrist'
            frame = render_frame(model, data, renderer, qpos[frame_index], qvel[frame_index],
                                 float(times[frame_index]), task, micro, task_count, step, main_name, wrist_camera,
                                 gate_label, gate_pass, big, normal, small)
            frame_cache[frame_index] = frame
            all_records.append({'frame_index': frame_index, 'simulation_time_s': float(times[frame_index]),
                                'task': task, 'object': objects.get(task), 'microphase': micro,
                                'main_phase_number': task if task else None,
                                'action_step_number': step if task else None,
                                'action_step_name': MICRO.get(micro, (None, 'initial settling'))[1] if task else 'initial settling',
                                'post_step_state': True})
            if n % 30 == 0:
                print(f'full review: {n}/{len(render_indices)}', flush=True)
    finally:
        renderer.close()

    full_ms = write_gif(out / 'complete_run.gif', [frame_cache[i] for i in all_indices], durations,
                        (gif_end - float(times[0])) * 1000)
    records_by_frame = {record['frame_index']: record for record in all_records}
    complete_records = [records_by_frame[i] for i in all_indices]
    save_json(out / 'complete_run_frames.json', complete_records)
    contact_sheet(out / 'complete_run_contact_sheet.jpg', [frame_cache[i] for i in all_indices],
                  complete_records, 'Complete run', normal, small)

    clip_index = []
    for task, name in objects.items():
        start, stop, indices = task_intervals[task]
        clip_end = float(times[stop - 1] + np.median(np.diff(times)))
        clip_durations, _ = gif_durations(times, indices, clip_end)
        frames = [frame_cache[i] for i in indices]
        # Ensure clip labels are still numbered relative to the complete four-object task.
        frame_records = []
        for i in indices:
            micro = int(labels[i, 1])
            step, step_name = MICRO[micro]
            frame_records.append({'frame_index': i, 'simulation_time_s': float(times[i]), 'task': task,
                                  'object': name, 'microphase': micro, 'main_phase_number': task,
                                  'action_step_number': step, 'action_step_name': step_name, 'post_step_state': True})
        clip_dir = out / f'task_{task}_{name}'
        clip_dir.mkdir()
        duration_ms = write_gif(clip_dir / 'clip.gif', frames, clip_durations,
                                (clip_end - float(times[start])) * 1000)
        contact_sheet(clip_dir / 'contact_sheet.jpg', frames, frame_records,
                      f'MAIN PHASE {task}/{task_count}: {name}', normal, small)
        clip_meta = {'schema_version': 'fineart_saved_adapted_sim_clip_v1', 'source_episode': audit.get('source_episode'),
                     'source_run': str(run), 'object': name, 'main_phase_number': task,
                     'clip_frame_indices': [start, stop], 'frame_index_semantics': '[start, stop), post-step saved states',
                     'simulation_time_interval_s': [float(times[start]), float(times[stop - 1])],
                     'gif_frame_indices': indices, 'gif_frame_count': len(indices), 'gif_duration_ms': duration_ms,
                     'fps_requested': args.fps, 'sample_stride': stride,
                     'microphase_to_action_step': {'1': {'number': 1, 'name': 'approach'},
                                                   '2': {'number': 2, 'name': 'grasp-carry'},
                                                   '3': {'number': 2, 'name': 'grasp-carry'},
                                                   '4': {'number': 3, 'name': 'release-withdraw'},
                                                   '5': {'number': 3, 'name': 'release-withdraw'},
                                                   '6': {'number': 3, 'name': 'release-withdraw'}},
                     'physical_quality': {'status': gate_label, 'passed': gate_pass if integration is not None else None,
                                          'sources': ['independent_validation.json', 'integration_validation.json'],
                                          'task_proxy_passed': bool(validation.get('task_proxy_passed')),
                                          'sampled_contact_passed': bool(validation['sampled_rigid_contact_quality_passed']),
                                          'integration_checks_passed': integration_checks_pass,
                                          'integration_checks': {key: (integration or {}).get(key) for key in required_integration_checks}},
                     'native_adapted_simulation': True, 'source_replay': False, 'training_approved': False}
        save_json(clip_dir / 'clip.json', clip_meta)
        clip_index.append({'directory': clip_dir.name, **clip_meta})

    # Preserve the source audit and independent gate records alongside the derived review.
    (out / 'source_audit.json').write_bytes((run / 'audit.json').read_bytes())
    (out / 'independent_validation.json').write_bytes((run / 'independent_validation.json').read_bytes())
    if integration_path.is_file():
        (out / 'integration_validation.json').write_bytes(integration_path.read_bytes())
    prepared_hashes = {}
    if preparation_path:
        (out / 'preparation.json').write_bytes(preparation_path.read_bytes())
        prepared_hashes['preparation.json'] = sha256(preparation_path)
        source_manifest = Path(preparation['source_manifest'])
        if source_manifest.is_file():
            (out / 'source_manifest.json').write_bytes(source_manifest.read_bytes())
            prepared_hashes['source_manifest.json'] = sha256(source_manifest)
    input_hashes = {p.name: sha256(p) for p in required}
    if integration_path.is_file():
        input_hashes[integration_path.name] = sha256(integration_path)
    (out / 'README.md').write_text(
        '# FineART adapted simulation review\n\n'
        f'Source episode: {audit.get("source_episode")}  \n'
        'This is a native adapted simulation using newly generated controls. It is task-related review material, not a source trajectory replay and not real-world aligned evidence. The fitted scene geometry is an estimate and has not been validated as a complete real-scene reconstruction.\n\n'
        f'Physical quality: **{gate_label}** according to the saved independent validation and integration checks. '
        'This verdict describes the stated simulation gates only. Individual object operations remain visible in the clips even when a gate fails.\n\n'
        'Files: `complete_run.gif` is the continuous simulation clock; `task_N_*/clip.gif` contains each object operation; each clip directory has a contact sheet and JSON frame-index map. State rows are post-step. The simulation states were rendered as saved, with no new rollout.\n'
    )
    manifest = {'schema_version': 'fineart_saved_adapted_sim_complete_review_v1',
                'status': 'review_export_not_training_dataset', 'source_episode': audit.get('source_episode'),
                'run_directory': str(run), 'native_adapted_simulation': True, 'source_replay': False,
                'simulation_states_only': True, 'new_rollout': False, 'raw_state_chunks_copied': False,
                'post_step_state_semantics': True, 'fps_requested': args.fps, 'sample_stride': stride,
                'simulation_clock_s': [float(times[0]), float(times[-1])], 'full_gif_frames': len(all_indices),
                'full_gif_duration_ms': full_ms, 'physical_quality': {'status': gate_label,
                    'passed': gate_pass if integration is not None else None,
                    'sources': ['independent_validation.json', 'integration_validation.json'],
                    'task_proxy_passed': bool(validation.get('task_proxy_passed')),
                    'sampled_contact_passed': bool(validation['sampled_rigid_contact_quality_passed']),
                    'integration_checks_passed': integration_checks_pass,
                    'integration_checks': {key: (integration or {}).get(key) for key in required_integration_checks}},
                'tasks_preserved_even_on_quality_failure': True, 'clips': clip_index,
                'provenance': {'source_audit': 'source_audit.json', 'independent_validation': 'independent_validation.json',
                               'inputs_sha256': input_hashes, 'exporter_sha256': sha256(Path(__file__)),
                               'preparation_files_sha256': prepared_hashes,
                               'mujoco_version': mujoco.__version__},
                'artifacts_sha256': {str(p.relative_to(out)): sha256(p) for p in sorted(out.rglob('*')) if p.is_file()}}
    save_json(out / 'manifest.json', manifest)
    print(json.dumps({'output': str(out), 'full_gif_frames': len(all_indices), 'full_gif_duration_ms': full_ms,
                      'clips': len(clip_index), 'physical_quality': gate_label}, indent=2), flush=True)


if __name__ == '__main__':
    main()
