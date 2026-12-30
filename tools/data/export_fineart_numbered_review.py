#!/usr/bin/env python3
"""Render a whole source episode and two executed simulations with identical cut IDs."""
from __future__ import annotations

import argparse
import bisect
import csv
import json
from pathlib import Path
import sys

import mujoco
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'simulation'))
from replay_fineart_episode import decode_frames, sha256
from read_fineart_segment import episode_arrays, validate_roundtrip

PROFILES = ('endpoint_hold', 'midpoint_velocity_feedforward_fast_carriage')
WIDTH, PANEL_HEIGHT, HEADER, FOOTER = 384, 216, 104, 64


def save_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + '\n')


def fonts() -> tuple:
    font = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    bold = font.with_name('DejaVuSans-Bold.ttf')
    if font.exists() and bold.exists():
        return tuple(ImageFont.truetype(str(p), s) for p, s in ((bold, 34), (font, 18), (font, 14)))
    return tuple(ImageFont.load_default() for _ in range(3))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--segments', type=Path, required=True)
    parser.add_argument('--simulation', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--preview-hz', type=float, default=3.)
    args = parser.parse_args()
    if not 0 < args.preview_hz <= 15:
        raise ValueError('preview-hz must be in (0, 15]')
    out = args.out.resolve(); out.mkdir(parents=True, exist_ok=True)
    if (out / 'numbered_real_vs_sim.gif').exists():
        raise ValueError('Use a new output directory to preserve reviewed previews')
    segments = [json.loads(line) for line in args.segments.read_text().splitlines()]
    roundtrip = validate_roundtrip(args.segments)
    source = episode_arrays(segments[0]['source_actions']['path'], segments[0]['source_episode'])
    times = source['timestamp']; last = len(times) - 1
    bounds = [s['frame_start'] for s in segments] + [last]
    assert bounds[0] == 0 and np.all(np.diff(bounds) > 0)
    groups = list(dict.fromkeys(s['group_id'] for s in segments))
    fps = 1 / np.median(np.diff(times))
    indices = sorted(set(range(0, len(times), max(1, round(fps / args.preview_hz))))
                     | set(bounds) | {b - 1 for b in bounds if b > 0})
    stage_ids = [min(len(segments), bisect.bisect_right(bounds, f)) for f in indices]
    assert set(stage_ids) == set(range(1, len(segments) + 1))
    # GIF stores centiseconds. Round absolute time, rather than accumulating rounded intervals.
    end = float(times[-1] + np.median(np.diff(times)))
    ticks = np.round((np.r_[times[indices], end] - times[0]) * 100).astype(int)
    durations = np.diff(ticks) * 10
    if not np.all(durations > 0):
        raise ValueError('Duplicate GIF time ticks; lower preview frequency')
    model_path = args.simulation / 'model/four_dice.mjb'
    model = mujoco.MjModel.from_binary_path(str(model_path))
    streams = []
    for profile in PROFILES:
        with np.load(args.simulation / f'{profile}_states.npz', allow_pickle=False) as sim:
            if not np.array_equal(sim['source_timestamps_s'], times):
                raise ValueError('Source and simulated clocks do not match exactly')
            stream = {k: sim[k].copy() for k in ('qpos', 'qvel')}
        if any(not np.isfinite(a).all() or len(a) != len(times) for a in stream.values()):
            raise ValueError('Invalid/incomplete simulated state stream')
        streams.append(stream)
    data = mujoco.MjData(model)
    renderer = mujoco.Renderer(model, height=PANEL_HEIGHT, width=WIDTH)
    big, normal, small = fonts()
    labels = ('REAL | source cam_high', 'SIM A | endpoint hold', 'SIM B | feedforward + fast gripper')
    view = segments[0]['source_video']
    origin = view['from_pts_s'] - float(times[0])
    overview_indices = set(indices[int(i)] for i in np.linspace(0, len(indices) - 1, 12))
    overview = []; gif_frames = []; alignment = []; rendered = []
    for frame, stage, (rgb, pts, error) in zip(indices, stage_ids, decode_frames(Path(view['path']), times[indices], origin, fps)):
        segment = segments[stage - 1]
        a, b = segment['frame_start'], segment['action_end_exclusive']
        is_boundary = frame in bounds[:-1]
        fresh = float(times[frame] - times[a]) <= .35 and frame != last
        accent = '#fbbf24' if fresh else '#60a5fa'
        canvas = Image.new('RGB', (3 * WIDTH, HEADER + PANEL_HEIGHT + FOOTER), '#111827')
        draw = ImageDraw.Draw(canvas)
        draw.text((12, 4), f'STAGE {stage} / {len(segments)}', font=big, fill=accent)
        group = groups.index(segment['group_id']) + 1
        draw.text((450, 12), f'ep{segment["source_episode"]} | t={times[frame]:.2f}s | frame {frame}/{last}', font=normal, fill='white')
        draw.text((12, 47), f'Group {group}/{len(groups)} | stage interval {times[a]:.2f} - {times[b]:.2f}s', font=normal, fill='white')
        draw.text((670, 47), 'NEW STAGE' if fresh else ('TERMINAL OBSERVATION' if frame == last else 'Candidate motion stage'), font=normal, fill=accent)
        images = [Image.fromarray(rgb).resize((WIDTH, PANEL_HEIGHT))]
        for stream in streams:
            data.qpos[:] = stream['qpos'][frame]; data.qvel[:] = stream['qvel'][frame]
            mujoco.mj_forward(model, data)
            renderer.update_scene(data, camera='cam_high')
            images.append(Image.fromarray(renderer.render().copy()))
        for col, image in enumerate(images):
            draw.text((col * WIDTH + 8, 82), labels[col], font=small, fill='white')
            canvas.paste(image, (col * WIDTH, HEADER))
            draw.rectangle((col * WIDTH, HEADER, (col + 1) * WIDTH - 1, HEADER + PANEL_HEIGHT - 1), outline=accent, width=3 if fresh else 1)
        y = HEADER + PANEL_HEIGHT
        hint = (segment.get('source_task_hint') or 'Unannotated preparation').replace('\n', ' ')
        draw.text((12, y + 4), 'Source hint (unverified): ' + hint[:132], font=small, fill='white')
        draw.text((12, y + 23), 'Cuts: motion/keyframe candidates | SIM: approximate scene, physical task success NOT verified', font=small, fill='#fbbf24')
        left, right = 12, 3 * WIDTH - 12
        draw.rectangle((left, y + 46, right, y + 54), fill='#334155')
        duration = float(times[-1] - times[0])
        for boundary in bounds:
            x = left + int((times[boundary] - times[0]) / duration * (right - left))
            draw.line((x, y + 43, x, y + 57), fill='#64748b')
        x0 = left + int((times[a] - times[0]) / duration * (right - left))
        x1 = left + int((times[b] - times[0]) / duration * (right - left))
        draw.rectangle((x0, y + 46, x1, y + 54), fill=accent)
        cursor = left + int((times[frame] - times[0]) / duration * (right - left))
        draw.line((cursor, y + 41, cursor, y + 59), fill='white', width=2)
        if frame in overview_indices:
            overview.append(canvas.resize((864, 288)))
        gif_frames.append(canvas.quantize(colors=256, method=Image.Quantize.FASTOCTREE))
        alignment.append(float(error))
        rendered.append({'source_frame': frame, 'source_time_s': float(times[frame]), 'stage': stage,
                         'group': group, 'stage_boundary': is_boundary, 'duration_ms': int(durations[len(rendered)])})
    renderer.close()
    gif_path = out / 'numbered_real_vs_sim.gif'
    gif_frames[0].save(gif_path, save_all=True, append_images=gif_frames[1:], duration=durations.tolist(),
                       loop=0, optimize=False, disposal=2)
    del gif_frames
    sheet = Image.new('RGB', (864, 288 * len(overview)), '#111827')
    for row, image in enumerate(overview):
        sheet.paste(image, (0, 288 * row))
    sheet.save(out / 'overview.jpg', quality=90)
    with Image.open(gif_path) as gif:
        count = gif.n_frames; actual_ms = 0
        for i in range(count):
            gif.seek(i); actual_ms += gif.info['duration']
    if count != len(indices) or abs(actual_ms - (end - times[0]) * 1000) > 20:
        raise ValueError('Encoded GIF lost frames or changed full episode duration')
    columns = ['stage', 'group', 'segment_id', 'start_frame', 'end_observation_frame', 'start_s', 'end_s',
               'source_hint', 'motion_primitives', 'cut_quality', 'corrected_start_s', 'corrected_end_s',
               'verified_semantic_phase', 'sim_a_matches_real', 'sim_b_matches_real', 'notes']
    with (out / 'stage_review.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns); writer.writeheader()
        for i, segment in enumerate(segments):
            writer.writerow({'stage': i + 1, 'group': groups.index(segment['group_id']) + 1,
                'segment_id': segment['segment_id'], 'start_frame': segment['frame_start'],
                'end_observation_frame': segment['observation_end_inclusive'], 'start_s': segment['timestamp_start_s'],
                'end_s': segment['timestamp_end_s'], 'source_hint': segment['source_task_hint'],
                'motion_primitives': ';'.join(segment['motion_primitives'])})
    audit = json.loads((args.simulation / 'audit.json').read_text())
    manifest = {'schema_version': 'fineart_numbered_full_episode_review_v1',
        'source_episode': segments[0]['source_episode'], 'source_frame_count': len(times),
        'source_duration_s': float(times[-1] - times[0]), 'stages': len(segments), 'groups': len(groups),
        'all_stages_displayed': True, 'all_internal_boundaries_and_previous_frames_displayed': all(b in indices and b - 1 in indices for b in bounds[1:-1]),
        'gif_frame_count': count, 'gif_duration_ms': actual_ms, 'preview_hz': args.preview_hz,
        'max_real_video_alignment_error_s': max(alignment), 'simulated_clocks_exactly_match_source': True,
        'roundtrip_validation': roundtrip, 'stage_numbering': '1-based, source candidate motion cuts; final observation belongs to last stage',
        'source_segment_index': str(args.segments.resolve()), 'simulation_directory': str(args.simulation.resolve()),
        'sim_profiles': list(PROFILES), 'physical_scene_status': audit['scene_status'],
        'physical_proxy_results': {r['controller_profile']: r['objects_stable_in_bin'] for r in audit['profiles']},
        'original_task_success': None, 'human_review': 'pending', 'training_run': False,
        'provenance': {'generator_sha256': sha256(Path(__file__)), 'segment_index_sha256': sha256(args.segments),
            'source_parquet_sha256': sha256(Path(segments[0]['source_actions']['path'])),
            'source_video_sha256': sha256(Path(view['path'])), 'model_sha256': sha256(model_path),
            'simulation_audit_sha256': sha256(args.simulation / 'audit.json'), 'mujoco_version': mujoco.__version__,
            'sim_state_sha256': {p: sha256(args.simulation / f'{p}_states.npz') for p in PROFILES}},
        'artifact_sha256': {name: sha256(out / name) for name in ('numbered_real_vs_sim.gif', 'overview.jpg', 'stage_review.csv')}}
    save_json(out / 'rendered_frames.json', rendered)
    save_json(out / 'manifest.json', manifest)
    print(json.dumps({k: manifest[k] for k in ('source_episode', 'source_duration_s', 'stages', 'gif_frame_count', 'gif_duration_ms', 'physical_proxy_results')}, indent=2), flush=True)


if __name__ == '__main__':
    main()
