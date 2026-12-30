#!/usr/bin/env python3
"""Audit visible FineART file coverage and Parquet row counts, without copying data."""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import os

import pyarrow.parquet as pq


def namespace(root: Path, suffix: str) -> set[str]:
    result = set()
    for directory, _, files in os.walk(root):
        for name in files:
            if name.endswith(suffix):
                result.add(str((Path(directory)/name).relative_to(root)))
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset-root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    root, out = args.dataset_root.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    info = json.loads((root/'meta/info.json').read_text())
    cameras = [key for key,value in info['features'].items() if value['dtype']=='video']
    columns = ['episode_index','tasks','length','data/chunk_index','data/file_index',
               'stats/timestamp/min','stats/timestamp/max']
    for camera in cameras:
        columns.extend(f'videos/{camera}/{field}' for field in ('chunk_index','file_index'))
    rows = []
    for path in sorted((root/'meta/episodes').glob('*/*.parquet')):
        rows.extend(pq.read_table(path, columns=columns).to_pylist())
    data_files = namespace(root/'data','.parquet')
    video_files = namespace(root/'videos','.mp4')
    def footer(relative: str) -> dict:
        try:
            metadata = pq.ParquetFile(root/'data'/relative).metadata
            return {'file':relative,'rows':metadata.num_rows,'row_groups':metadata.num_row_groups,'error':None}
        except Exception as error:
            return {'file':relative,'rows':None,'error':str(error)}
    with ThreadPoolExecutor(max_workers=8) as pool:
        footers = list(pool.map(footer,sorted(data_files)))
    declared_by_file = Counter()
    audited, required_videos = [], set()
    for row in sorted(rows,key=lambda r:r['episode_index']):
        relative_data = info['data_path'].format(chunk_index=row['data/chunk_index'],file_index=row['data/file_index'])
        declared_by_file[relative_data.removeprefix('data/')] += row['length']
        paths = [info['video_path'].format(video_key=camera,
                 chunk_index=row[f'videos/{camera}/chunk_index'],file_index=row[f'videos/{camera}/file_index'])
                 .removeprefix('videos/') for camera in cameras]
        required_videos.update(paths)
        available = sum(path in video_files for path in paths)
        span = row['stats/timestamp/max'][0]-row['stats/timestamp/min'][0]
        estimated_rate = (row['length']-1)/span if span>0 else None
        audited.append({'episode_index':row['episode_index'],'task':row['tasks'][0],
            'frames':row['length'],'data_file_visible':relative_data.removeprefix('data/') in data_files,
            'video_views_visible':available,'expected_views':len(cameras),
            'rate_estimate_from_metadata_span_hz':estimated_rate,
            'cadence_span_mismatch_candidate':estimated_rate is None or abs(estimated_rate/info['fps']-1)>.03,
            'real_task_success':'unreviewed','sim_task_success':'unverified'})
    mismatches = [f for f in footers if f['error'] or f['rows']!=declared_by_file[f['file']]]
    with (out/'episode_coverage.csv').open('w') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(audited[0]));writer.writeheader();writer.writerows(audited)
    summary={
        'schema_version':'fineart_inventory_audit_v1','dataset_root':str(root),
        'metadata_episodes':len(rows),'metadata_frames':sum(r['length'] for r in rows),
        'task_counts':dict(Counter(r['tasks'][0] for r in rows)),
        'visible_data_files':len(data_files),'readable_data_footers':sum(f['error'] is None for f in footers),
        'footer_rows':sum(f['rows'] or 0 for f in footers),'per_file_row_count_mismatches':mismatches,
        'visible_videos':len(video_files),'required_video_files':len(required_videos),
        'missing_video_files':sorted(required_videos-video_files),
        'episodes_with_all_views_and_data_visible':sum(r['data_file_visible'] and r['video_views_visible']==len(cameras) for r in audited),
        'cadence_span_mismatch_candidates':sum(r['cadence_span_mismatch_candidate'] for r in audited),
        'metadata_span_estimated_rate_histogram':dict(Counter(str(round(r['rate_estimate_from_metadata_span_hz'])) if r['rate_estimate_from_metadata_span_hz'] is not None else 'unknown' for r in audited)),
        'limitations':['namespace presence and Parquet footers checked; full video decoding/checksums not performed',
                      'task outcomes not inferred from task text; unreviewed is not success',
                      'not a full row-value/finite-number/cadence audit; multi-episode sample audited separately'],
        'data_footers':footers,
    }
    (out/'inventory.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ('task_counts','data_footers','missing_video_files')},ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
