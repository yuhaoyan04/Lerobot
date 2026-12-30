#!/usr/bin/env python3
"""Read an indexed segment without duplicating source chunks or shared endpoints."""
from __future__ import annotations

import argparse
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq


@lru_cache(maxsize=2)
def episode_arrays(path: str, episode: int) -> dict[str,np.ndarray]:
    table=pq.read_table(path,filters=[('episode_index','=',episode)],
                        columns=['frame_index','timestamp','observation.state','action'])
    frames=table['frame_index'].to_numpy()
    if not np.array_equal(frames,np.arange(len(frames))):raise ValueError('Source frames are not complete and ordered')
    arrays={'frame_index':frames,'timestamp':table['timestamp'].to_numpy(),
            'state':np.asarray(table['observation.state'].to_pylist()),
            'action':np.asarray(table['action'].to_pylist())}
    for value in arrays.values():value.setflags(write=False)
    return arrays


def load_segment(segment: dict) -> dict[str,np.ndarray]:
    a,b=segment['frame_start'],segment['action_end_exclusive']
    if not 0<=a<b or segment['observation_end_inclusive']!=b:raise ValueError('Invalid action/observation interval')
    arrays=episode_arrays(segment['source_actions']['path'],segment['source_episode'])
    if b>=len(arrays['state']):raise ValueError('Source endpoint observation missing')
    result={'frame_index':arrays['frame_index'][a:b+1],
            'timestamp':arrays['timestamp'][a:b+1],
            'state':arrays['state'][a:b+1],'action':arrays['action'][a:b]}
    if result['state'].shape!=(b-a+1,14) or result['action'].shape!=(b-a,14):raise ValueError('Unexpected state/action shape')
    return result


def iter_rgb_frames(segment: dict, camera: str='cam_high', offsets: list[int] | None=None):
    """Decode requested observation offsets for offline review; yields no copies on disk."""
    import av
    block=load_segment(segment)
    selected=np.arange(len(block['state'])) if offsets is None else np.asarray(offsets,dtype=int)
    if np.any(selected<0) or np.any(selected>=len(block['state'])) or np.any(np.diff(selected)<=0):
        raise ValueError('Offsets must be increasing, unique and within the observation interval')
    views=segment.get('source_videos',{'cam_high':segment['source_video']})
    view=views[camera];origin=view['from_pts_s']-float(block['timestamp'][0])
    with av.open(view['path']) as container:
        stream=container.streams.video[0];stream.codec_context.thread_count=1
        rate=float(stream.average_rate or 30)
        if not len(selected):return
        target=origin+float(block['timestamp'][selected[0]])
        container.seek(max(0,int(target/float(stream.time_base))),stream=stream,backward=True)
        decoded=iter(container.decode(stream));previous=None;following=next(decoded,None)
        for offset in selected:
            target=origin+float(block['timestamp'][offset])
            while following is not None and following.time is not None and following.time<target:
                previous,following=following,next(decoded,None)
            choices=[frame for frame in (previous,following) if frame is not None and frame.time is not None]
            if not choices:raise ValueError('Video ended before selected observation')
            frame=min(choices,key=lambda f:abs(f.time-target));error=abs(frame.time-target)
            if error>.51/rate:raise ValueError('Video/observation timestamp mismatch')
            yield {'source_frame_index':int(block['frame_index'][offset]),
                   'source_time_s':float(block['timestamp'][offset]),'video_pts_s':float(frame.time),
                   'alignment_error_s':error,'rgb':frame.to_ndarray(format='rgb24')}


def load_simulated_segment(segment: dict, controller_profile: str) -> dict:
    """Read matching simulated states; validity remains explicitly unverified."""
    ref=next((r for r in segment['simulated_replay_refs'] if r['controller_profile']==controller_profile),None)
    if ref is None:raise ValueError('Simulated controller profile not found')
    a,b=segment['frame_start'],segment['observation_end_inclusive']
    with np.load(ref['states_path'],allow_pickle=False) as data:
        result={'source_frame_index':np.arange(a,b+1),'source_timestamp_s':data['source_timestamps_s'][a:b+1],
            'simulated_robot_state':data['qpos'][a:b+1][:,ref['robot_qpos_indices']],
            'simulated_world_qpos':data['qpos'][a:b+1],'simulated_world_qvel':data['qvel'][a:b+1],
            'validation_status':ref['status']}
    if result['simulated_robot_state'].shape!=(b-a+1,14):raise ValueError('Unexpected simulated state shape')
    return result


def validate_roundtrip(index: Path) -> dict:
    segments=[json.loads(row) for row in index.read_text().splitlines()]
    if not segments:raise ValueError('Empty index')
    original=episode_arrays(segments[0]['source_actions']['path'],segments[0]['source_episode'])
    blocks=[load_segment(segment) for segment in segments]
    joined_states=np.concatenate([b['state'][:-1] for b in blocks]+[blocks[-1]['state'][-1:]])
    joined_times=np.concatenate([b['timestamp'][:-1] for b in blocks]+[blocks[-1]['timestamp'][-1:]])
    joined_actions=np.concatenate([b['action'] for b in blocks])
    if not np.array_equal(joined_states,original['state']):raise ValueError('States do not reconstruct exactly')
    if not np.array_equal(joined_times,original['timestamp']):raise ValueError('Timestamps do not reconstruct exactly')
    if not np.array_equal(joined_actions,original['action'][:-1]):raise ValueError('Actions do not reconstruct exactly')
    return {'status':'passed','segments':len(segments),'reconstructed_states':len(joined_states),
            'reconstructed_actions':len(joined_actions),'exact_float_value_match':True,
            'source_files_written':0,'shared_endpoint_handling':'deduplicated only when concatenating observations'}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--index',type=Path,required=True)
    parser.add_argument('--segment-id')
    parser.add_argument('--validate-roundtrip',action='store_true')
    args=parser.parse_args()
    if args.validate_roundtrip:
        result=validate_roundtrip(args.index)
        (args.index.parent/'roundtrip_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    else:
        rows=[json.loads(row) for row in args.index.read_text().splitlines()]
        selected=next((row for row in rows if row['segment_id']==args.segment_id),rows[0] if args.segment_id is None else None)
        if selected is None:raise ValueError('Segment ID not found')
        arrays=load_segment(selected)
        result={'segment_id':selected['segment_id'],'frame_range':arrays['frame_index'][[0,-1]].tolist(),
                'state_shape':list(arrays['state'].shape),'action_shape':list(arrays['action'].shape),
                'source_video':selected['source_video']}
    print(json.dumps(result,ensure_ascii=False,indent=2))
