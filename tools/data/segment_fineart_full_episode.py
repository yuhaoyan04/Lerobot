#!/usr/bin/env python3
"""Hierarchical, timestamp-based whole-episode cuts with bounded-error keyframes.

Language intervals are source hints; motion primitives and pixel changes are not
grasp/success oracles. Full-resolution media remain in the read-only source.
"""
from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import mujoco
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'simulation'))
from replay_fineart_episode import find_episode, install_robot_state, decode_frames

ARM=[0,1,2,3,4,5,7,8,9,10,11,12]
TOLERANCES={'position_m':.02,'joint_angle_rad':.15,'carriage_m':.004}


def write(path: Path, value) -> None:
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n')


def interpolation_scores(features: np.ndarray, times: np.ndarray, a: int, b: int) -> np.ndarray:
    if b-a<=1:return np.array([])
    ratio=(times[a+1:b]-times[a])/(times[b]-times[a])
    delta=features[a+1:b]-(features[a]+ratio[:,None]*(features[b]-features[a]))
    return np.maximum.reduce([np.linalg.norm(delta[:,:3],axis=1),np.linalg.norm(delta[:,3:6],axis=1),
                              np.abs(delta[:,6:18]).max(axis=1),np.abs(delta[:,18:]).max(axis=1)])


def refine(features: np.ndarray, times: np.ndarray, boundaries: set[int]) -> set[int]:
    result=set(boundaries);ordered=sorted(result);pending=list(zip(ordered[:-1],ordered[1:]))
    while pending:
        a,b=pending.pop();scores=interpolation_scores(features,times,a,b)
        if len(scores) and scores.max()>1+1e-9:
            k=a+1+int(np.argmax(scores));result.add(k);pending.extend([(a,k),(k,b)])
    return result


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset-root',type=Path,required=True)
    parser.add_argument('--episode',type=int,required=True)
    parser.add_argument('--robot-xml',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();root,out=args.dataset_root.resolve(),args.out.resolve()
    if out.exists() and any(out.iterdir()):raise ValueError('Choose a new or empty output directory')
    out.mkdir(parents=True,exist_ok=True);key_dir=out/'keyframes';key_dir.mkdir()
    info=json.loads((root/'meta/info.json').read_text());ep=find_episode(root,args.episode)
    path=root/info['data_path'].format(chunk_index=ep['data/chunk_index'],file_index=ep['data/file_index'])
    table=pq.read_table(path,filters=[('episode_index','=',args.episode)],columns=[
        'frame_index','timestamp','observation.state','action','language_persistent'])
    states=np.asarray(table['observation.state'].to_pylist(),dtype=np.float64)
    actions=np.asarray(table['action'].to_pylist(),dtype=np.float64)
    times=np.asarray(table['timestamp'].to_pylist(),dtype=np.float64);n=len(times);last=n-1
    if not np.array_equal(table['frame_index'].to_numpy(),np.arange(n)):raise ValueError('Nonconsecutive frames')
    if not np.isfinite(states).all() or not np.isfinite(actions).all() or not np.all(np.diff(times)>0):raise ValueError('Invalid source stream')
    if not np.allclose(actions[:-1],states[1:],atol=1e-6,rtol=0):raise ValueError('Unrecognized action semantics')
    fps=1/np.median(np.diff(times));timeline=table['language_persistent'][0].as_py() or []
    language=[row for row in timeline if row.get('style')=='subtask' and row.get('content')]
    language.sort(key=lambda row:row['timestamp'])
    model=mujoco.MjModel.from_xml_path(str(args.robot_xml.resolve()));data=mujoco.MjData(model)
    positions=[]
    sites=[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,f'follower_{arm}_ee_site') for arm in ('left','right')]
    for state in states:
        install_robot_state(model,data,state);mujoco.mj_forward(model,data)
        positions.append(np.concatenate([data.site_xpos[site].copy() for site in sites]))
    positions=np.array(positions);smooth=gaussian_filter1d(positions,sigma=max(.5,.10*fps),axis=0)
    velocity=np.gradient(smooth,times,axis=0);speeds=np.column_stack([np.linalg.norm(velocity[:,:3],axis=1),np.linalg.norm(velocity[:,3:],axis=1)])
    grip=states[:,[6,13]];grip_velocity=np.gradient(gaussian_filter1d(grip,sigma=max(.5,.08*fps),axis=0),times,axis=0)
    features=np.column_stack([positions/TOLERANCES['position_m'],states[:,ARM]/TOLERANCES['joint_angle_rad'],grip/TOLERANCES['carriage_m']])
    reasons={0:{'episode_start'},last:{'terminal_observation'}};candidates=[];anchors={0,last}
    def add(frame: int, reason: str, source: str) -> None:
        reasons.setdefault(int(frame),set()).add(reason)
        candidates.append({'frame':int(frame),'timestamp_s':float(times[frame]),'reason':reason,'source':source})
    for row in language:
        frame=int(np.argmin(abs(times-float(row['timestamp']))));anchors.add(frame)
        add(frame,'language_hint','source_annotation_not_completion_oracle')
    def transitions(values: np.ndarray, prefix: str) -> None:
        edges=np.r_[0,np.flatnonzero(values[1:]!=values[:-1])+1,n]
        previous=None
        for a,b in zip(edges[:-1],edges[1:]):
            duration=times[b-1]-times[a]+np.median(np.diff(times))
            if duration<.12:continue
            value=int(values[a])
            if value!=previous:
                add(int(a),f'{prefix}_{value}','derived_proprio_fk');previous=value
    for arm in range(2):
        transitions((speeds[:,arm]>=.025).astype(int),f'{("left","right")[arm]}_moving')
        direction=np.where(abs(grip_velocity[:,arm])>=.002,np.sign(grip_velocity[:,arm]),0).astype(int)
        transitions(direction,f'{("left","right")[arm]}_carriage_direction')
    # Lightweight appearance baseline. No pretrained semantic visual encoder is used.
    video_key='observation.images.cam_high';prefix=f'videos/{video_key}'
    video=root/info['video_path'].format(video_key=video_key,chunk_index=ep[prefix+'/chunk_index'],file_index=ep[prefix+'/file_index'])
    origin=float(ep[prefix+'/from_timestamp']);visual_indices=np.unique(np.r_[np.arange(0,n,max(1,round(fps/5))),last]).astype(int)
    visual_features=[];visual_alignment=[];visual_quality=[]
    for rgb,pts,error in decode_frames(video,times[visual_indices],origin,float(fps)):
        image=Image.fromarray(rgb).crop((70,90,570,360)).resize((32,20))
        visual_features.append(np.asarray(image,dtype=np.float32).reshape(-1)/255.)
        visual_alignment.append(error)
        visual_quality.append('near_black' if float(rgb.mean())<4 and float(rgb.std())<3 else 'usable_preview')
    change=np.r_[0,np.abs(np.diff(np.array(visual_features),axis=0)).mean(axis=1)]
    median=float(np.median(change));mad=max(float(np.median(abs(change-median))),.0005)
    peaks,_=find_peaks(change,height=median+2.5*mad,prominence=1.5*mad,distance=3)
    for peak in peaks:add(int(visual_indices[peak]),'visual_change_peak','workspace_pixel_difference_not_object_semantics')
    geometry=refine(features,times,anchors)
    for frame in sorted(geometry-anchors):reasons.setdefault(frame,set()).add('bounded_interpolation_keyframe')
    selected=set(geometry)
    motion_frames=[c['frame'] for c in candidates if c['source']=='derived_proprio_fk']
    for candidate in candidates:
        frame=candidate['frame']
        if candidate['source']=='source_annotation_not_completion_oracle':continue
        nearest=min(abs(times[frame]-times[b]) for b in selected)
        if candidate['source']=='derived_proprio_fk' and nearest>=.35:selected.add(frame)
        elif candidate['reason']=='visual_change_peak':
            coupled=any(abs(times[frame]-times[b])<=.4 for b in motion_frames)
            if coupled and nearest>=.35:selected.add(frame)
    # Long active stretches receive a duration boundary, explicitly not a semantic label.
    ordered=sorted(selected)
    for a,b in zip(ordered[:-1],ordered[1:]):
        if times[b]-times[a]>4 and np.mean(speeds[a:b].max(axis=1)>.025)>.2:
            for timestamp in np.arange(times[a]+4,times[b],4):
                frame=int(np.argmin(abs(times-timestamp)));selected.add(frame)
                reasons.setdefault(frame,set()).add('active_duration_fallback')
    # Geometric interpolation knots are not necessarily semantic phase changes.
    phase_boundaries=set(anchors)
    ranked=sorted(candidates,key=lambda c: (
        3 if 'carriage' in c['reason'] else 2 if c['source']=='derived_proprio_fk' else 1),reverse=True)
    for candidate in ranked:
        frame=candidate['frame']
        if candidate['source']=='source_annotation_not_completion_oracle':continue
        if candidate['reason']=='visual_change_peak' and not any(abs(times[frame]-times[k])<=.4 for k in motion_frames):continue
        if min(abs(times[frame]-times[k]) for k in phase_boundaries)>=.7:phase_boundaries.add(frame)
    phase_order=sorted(phase_boundaries)
    for a,b in zip(phase_order[:-1],phase_order[1:]):
        if times[b]-times[a]>5 and np.mean(speeds[a:b].max(axis=1)>.025)>.2:
            for timestamp in np.arange(times[a]+5,times[b],5):
                frame=int(np.argmin(abs(times-timestamp)));phase_boundaries.add(frame)
                reasons.setdefault(frame,set()).add('phase_duration_fallback_not_semantic_event')
    selected.update(phase_boundaries)
    old=set(selected);selected=refine(features,times,selected)
    for frame in selected-old:reasons.setdefault(frame,set()).add('interpolation_bound_refinement')
    waypoint_frames=sorted(selected);boundaries=sorted(phase_boundaries);coarse=sorted(anchors)
    groups=[]
    for index,(a,b) in enumerate(zip(coarse[:-1],coarse[1:])):
        active=[row for row in language if float(row['timestamp'])<=times[a]+1e-6]
        groups.append({'group_id':f'group_{index:02d}','frame_start':a,'action_end_exclusive':b,
                       'timestamp_start_s':float(times[a]),'timestamp_end_s':float(times[b]),
                       'source_task_hint':active[-1]['content'] if active else None,
                       'annotation_status':'source_language_hint_not_verified_boundary'})
    segments=[]
    for index,(a,b) in enumerate(zip(boundaries[:-1],boundaries[1:])):
        group=groups[bisect.bisect_right(coarse[:-1],a)-1]
        delta=positions[b]-positions[a];carriage_delta=grip[b]-grip[a]
        primitives=[]
        for arm,name in enumerate(('left','right')):
            if delta[arm*3+2]>.02:primitives.append(name+'_eef_rising_not_verified_lift')
            elif delta[arm*3+2]<-.02:primitives.append(name+'_eef_lowering')
            if carriage_delta[arm]>.002:primitives.append(name+'_carriage_increase')
            elif carriage_delta[arm]<-.002:primitives.append(name+'_carriage_decrease')
        if np.max(speeds[a:b])<.025 and np.max(abs(grip_velocity[a:b]))<.002:primitives=['pause']
        knots=[k for k in waypoint_frames if a<=k<=b]
        piece_scores=[interpolation_scores(features,times,k0,k1) for k0,k1 in zip(knots[:-1],knots[1:])]
        bound_error=max((float(scores.max()) for scores in piece_scores if len(scores)),default=0.)
        endpoint_scores=interpolation_scores(features,times,a,b)
        visual_index=int(np.argmin(abs(times[visual_indices]-times[a])))
        segments.append({'schema_version':'fineart_full_episode_segment_v1','segment_id':f'ep{args.episode}_segment_{index:03d}',
            'group_id':group['group_id'],'source_episode':args.episode,'frame_start':a,'action_end_exclusive':b,
            'observation_end_inclusive':b,'action_count':b-a,'observation_count':b-a+1,
            'timestamp_start_s':float(times[a]),'timestamp_end_s':float(times[b]),
            'start_reasons':sorted(reasons.get(a,{'event_candidate'})),
            'end_reasons':sorted(reasons.get(b,{'event_candidate'})),
            'source_task_hint':group['source_task_hint'],'motion_primitives':primitives or ['motion_other'],
            'semantic_phase':None,'grasp_success':None,'object_motion':None,
            'annotation_status':'candidate_pending_semantic_review','sim_full_task_replay':'not_verified',
            'before_image':f'keyframes/f{a:06d}.jpg','after_image':f'keyframes/f{b:06d}.jpg',
            'motion_waypoint_frames':knots,'max_normalized_interpolation_error':bound_error,
            'bound_applies_to':'internal_waypoint_interpolation_not_phase_endpoints',
            'endpoint_only_normalized_error':float(endpoint_scores.max()) if len(endpoint_scores) else 0.,
            'input_visual_quality_nearest_5hz':visual_quality[visual_index],
            'source_actions':{'path':str(path),'episode_index':args.episode,'frame_range_half_open':[a,b],
                              'semantics':'source position references, not original motor commands'},
            'source_video':{'path':str(video),'from_pts_s':origin+float(times[a]),'to_pts_s_inclusive':origin+float(times[b])}})
    # Decode one union of preview/keyframe timestamps, never one duplicate video per cut.
    gif_indices=set(np.arange(0,n,max(1,round(fps/3))).astype(int))|set(boundaries)|{last}
    sheet_indices=set()
    for group in groups:sheet_indices.update((group['frame_start'],(group['frame_start']+group['action_end_exclusive'])//2,group['action_end_exclusive']))
    needed=sorted(gif_indices|sheet_indices|set(boundaries));pictures={};gif_frames=[];gif_times=[]
    max_error=0.
    for frame,(rgb,pts,error) in zip(needed,decode_frames(video,times[needed],origin,float(fps))):
        max_error=max(max_error,error);image=Image.fromarray(rgb)
        if frame in boundaries:image.resize((384,216)).save(key_dir/f'f{frame:06d}.jpg',quality=90)
        if frame in sheet_indices:pictures[frame]=image.resize((320,180))
        if frame in gif_indices:
            segment_index=min(len(segments)-1,bisect.bisect_right(boundaries,frame)-1)
            group_index=min(len(groups)-1,bisect.bisect_right(coarse,frame)-1)
            canvas=Image.new('RGB',(384,252),'#111827');canvas.paste(image.resize((384,216)),(0,36))
            draw=ImageDraw.Draw(canvas)
            draw.text((6,4),f'FULL REAL ep{args.episode} | t={times[frame]:.2f}s | f{frame}',fill='white')
            draw.text((6,20),f'language group {group_index:02d} | candidate cut {segment_index:03d}',fill='white')
            gif_frames.append(canvas.quantize(colors=128));gif_times.append(float(times[frame]))
    duration_end=float(times[-1]+np.median(np.diff(times)))
    edges=np.array(gif_times+[duration_end]);ticks=np.round((edges-edges[0])*100).astype(int)
    durations=np.maximum(1,np.diff(ticks))*10
    gif_frames[0].save(out/'full_episode_segmented.gif',save_all=True,append_images=gif_frames[1:],
                       duration=durations.tolist(),loop=0,optimize=False,disposal=2)
    sheet=Image.new('RGB',(960,len(groups)*202),'#111827');draw=ImageDraw.Draw(sheet)
    for row,group in enumerate(groups):
        frames=[group['frame_start'],(group['frame_start']+group['action_end_exclusive'])//2,group['action_end_exclusive']]
        for col,frame in enumerate(frames):
            sheet.paste(pictures[frame],(col*320,row*202+22))
            draw.text((col*320+3,row*202+4),f'{group["group_id"]} f{frame} t={times[frame]:.2f}',fill='white')
    sheet.save(out/'language_group_storyboard.jpg',quality=90)
    (out/'language_groups.jsonl').write_text(''.join(json.dumps(g,ensure_ascii=False)+'\n' for g in groups))
    (out/'segments.jsonl').write_text(''.join(json.dumps(s,ensure_ascii=False)+'\n' for s in segments))
    (out/'motion_waypoints.jsonl').write_text(''.join(json.dumps({'frame_index':k,'timestamp_s':float(times[k]),
        'reasons':sorted(reasons.get(k,{'geometric_interpolation_knot'}))})+'\n' for k in waypoint_frames))
    write(out/'boundary_candidates.json',candidates)
    for candidate in candidates:
        candidate['selected_as_phase_boundary']=candidate['frame'] in phase_boundaries
        candidate['selected_as_motion_waypoint']=candidate['frame'] in selected
    write(out/'boundary_candidates.json',candidates)
    feature_rows=[{'frame_index':i,'timestamp_s':float(times[i]),'left_eef_xyz_m':positions[i,:3].tolist(),
                   'right_eef_xyz_m':positions[i,3:].tolist(),'left_speed_m_s':float(speeds[i,0]),
                   'right_speed_m_s':float(speeds[i,1]),'left_carriage_m':float(grip[i,0]),'right_carriage_m':float(grip[i,1])} for i in range(n)]
    pq.write_table(pa.Table.from_pylist(feature_rows),out/'motion_features.parquet')
    pq.write_table(pa.table({'frame_index':visual_indices,'timestamp_s':times[visual_indices],'pixel_change':change,
                            'visual_quality':visual_quality}),out/'visual_change.parquet')
    with (out/'manual_review.csv').open('w') as stream:
        columns=['segment_id','frame_start','action_end_exclusive','source_task_hint','verified_semantic_phase','corrected_start','corrected_end','notes']
        writer=csv.DictWriter(stream,fieldnames=columns);writer.writeheader()
        for s in segments:writer.writerow({k:s.get(k,'') for k in columns})
    fig,axes=plt.subplots(4,1,figsize=(14,9),sharex=True)
    for arm,name in enumerate(('left','right')):
        axes[0].plot(times,positions[:,arm*3+2],label=name)
        axes[1].plot(times,speeds[:,arm],label=name)
        axes[2].plot(times,grip[:,arm]*1000,label=name)
    axes[3].plot(times[visual_indices],change,label='workspace pixel change')
    for ax,label in zip(axes,['EE height (m)','EE speed (m/s)','Carriage (mm)','Visual change']):
        ax.set_ylabel(label);ax.legend(loc='upper right');ax.grid(alpha=.2)
        for frame in boundaries:ax.axvline(times[frame],color='gray',alpha=.10,linewidth=.5)
        for frame in coarse:ax.axvline(times[frame],color='red',alpha=.5,linewidth=1)
    axes[-1].set_xlabel('Source timestamp (s)');fig.tight_layout();fig.savefig(out/'segmentation_timeline.png',dpi=140);plt.close(fig)
    assert segments[0]['frame_start']==0 and segments[-1]['action_end_exclusive']==last
    assert all(a['action_end_exclusive']==b['frame_start'] for a,b in zip(segments,segments[1:]))
    assert sum(s['action_count'] for s in segments)==last
    assert max(s['max_normalized_interpolation_error'] for s in segments)<=1+1e-8
    for segment in segments:
        assert (out/segment['before_image']).is_file() and (out/segment['after_image']).is_file()
    with Image.open(out/'full_episode_segmented.gif') as gif:
        gif_count=gif.n_frames
        assert gif_count==len(gif_frames)
    result={'schema_version':'fineart_full_episode_segmentation_v1','source_episode':args.episode,
        'source_dataset_root':str(root),'source_parquet':str(path),'source_video':str(video),
        'source_state_frames':n,'source_action_count':last,'time_span_s':float(times[-1]-times[0]),
        'median_observed_hz':float(fps),'language_groups':len(groups),'motion_segments':len(segments),
        'geometry_only_keyframes':len(geometry),'final_keyframes':len(boundaries),'motion_waypoints':len(waypoint_frames),
        'near_black_visual_samples':sum(q=='near_black' for q in visual_quality),
        'visual_change_peaks':len(peaks),'visual_features':'workspace downsampled RGB pixel difference; no semantic encoder',
        'interpolation_tolerances':TOLERANCES,'max_normalized_interpolation_error':max(s['max_normalized_interpolation_error'] for s in segments),
        'max_video_alignment_error_s':max(max_error,max(visual_alignment)),
        'gif_frames':gif_count,'gif_duration_ms':int(durations.sum()),
        'short_segments_under_0_25_s':sum(s['timestamp_end_s']-s['timestamp_start_s']<.25 for s in segments),
        'full_coverage_no_overlap':True,'semantic_human_review':'pending',
        'full_sim_task_replay_verified':False,'training_run':False,
        'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    write(out/'manifest.json',result)
    (out/'README.md').write_text('# 完整真实轨迹切分审阅\n\n'
        '打开 full_episode_segmented.gif 查看全部真实轨迹；language_group_storyboard.jpg 为语言组前/中/后联系图。\n'
        'segments.jsonl 是全覆盖切段索引；动作区间左闭右开、观察包含终点。视频与原始动作通过路径/帧区间引用，不复制chunk。\n'
        'motion_features.parquet 保留全帧运动特征，visual_change.parquet 是像素变化基线。关键帧为缩小后的审阅图，训练时应从源视频读取完整分辨率。\n'
        '灰色边界是候选运动分段，语言提示也不是成功oracle；eef上升不能直接标注物体已拿起。\n'
        '此产物是完整真实轨迹的离线切分，不代表全任务已在模拟器成功复现。审核修改写入manual_review.csv，保留原始自动候选。\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
