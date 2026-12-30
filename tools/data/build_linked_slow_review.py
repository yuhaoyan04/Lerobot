#!/usr/bin/env python3
"""Build one zero-copy real/sim review family; never produce approved data."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

from slow_linked_contract import (EVENT_SCHEMA, LINK_SCHEMA, validate_bundle,
                                  eligible_training_events, real_predict_review)
from read_fineart_segment import episode_arrays


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n')


def evidence(identifier: str, kind: str, source: str, role: str, path: Path,
             time: float | None, selector_kind: str, index: int | None = None,
             key: str | None = None) -> dict:
    return {'id':identifier,'kind':kind,'source_type':source,'visibility':role,
            'path':str(path.resolve()),'available_at_s':time,
            'selector':{'kind':selector_kind,'index':index,'array_key':key,
                        'timestamp_s':time if selector_kind=='video_pts' else None,'columns':None,'episode_index':None,'camera':None}}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();repo=args.repo_root.resolve();out=args.out.resolve()
    if out.exists() and any(out.iterdir()):raise ValueError('Use a new review directory')
    out.mkdir(parents=True,exist_ok=True)
    source_root=repo/'data/derived/FineART/semantic-phase-review-v0.3/episode_036743'
    manifest=json.loads((source_root/'manifest.json').read_text())
    goals=[json.loads(line) for line in (source_root/'goals.jsonl').read_text().splitlines()][:4]
    tasks=[json.loads(line) for line in (repo/'data/derived/FineART/modeled-prefix-review-v0.4/episode_036743/tasks.jsonl').read_text().splitlines()]
    source_path=Path(manifest['source_parquet']);source=episode_arrays(str(source_path),36743)
    sim_root=repo/'reports/experiments/replay_contact_iteration_20261208/designed_bin_adaptation_v9'
    import mujoco
    model=mujoco.MjModel.from_binary_path(str(sim_root/'model.mjb'))
    joint_names=[f'follower_{arm}_joint_{j}' if j<6 else f'follower_{arm}_right_carriage_joint' for arm in ('left','right') for j in range(7)]
    columns=[int(model.jnt_qposadr[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_JOINT,n)]) for n in joint_names]
    sim_audit=json.loads((sim_root/'audit.json').read_text())
    initial_id=hashlib.sha256((sha(sim_root/'model.mjb')+str(source['state'][0].tolist())).encode()).hexdigest()
    quality_path=sim_root/'independent_validation.json';quality=json.loads(quality_path.read_text())
    with np.load(sim_root/'states.npz') as values:
        labels=values['task_and_phase'].copy();sim_times=values['simulation_times_s'].copy()
    if not np.all(np.diff(sim_times)>0):raise ValueError('Invalid simulated clock')
    family='FineART_ep036743_large_dice';group=family+'_scene_unclustered';code=sha(Path(__file__))
    lineage={'source_dataset':'FineART','related_source_episode':36743,'source_revision':manifest['source_revision'],
             'source_manifest_path':str(source_root/'manifest.json'),'source_manifest_sha256':sha(source_root/'manifest.json'),
             'split_group_id':group,'scene_cluster_id':None,'split':'review','generator_sha256':code,'simulator_version':None,'scene_initial_state_id':None,'random_seed':None}
    events=[];links=[];rows=[]

    def make_event(domain: str, task: dict, goal: dict, level: str, a: int, b: int,
                   phase: dict, parent: str | None, identifier: str) -> dict:
        real=domain=='real';times=source['timestamp'] if real else sim_times
        before,after=(a,b) if real else (a-1,b-1)
        start,end=float(times[before]),float(times[after]);bank=[]
        state_path=source_path if real else sim_root/'states.npz'
        state_key='observation.state' if real else 'qpos'
        for suffix,index,time,role in [('before',before,start,'input'),('after',after,end,'target')]:
            bank.append(evidence(suffix,'proprio','recorded_reference' if real else 'simulator_state',
                                 role,state_path,time,'source_row' if real else 'npz_row',index,state_key))
            if real:bank[-1]['selector']['episode_index']=36743
            else:bank[-1]['selector']['columns']=columns
            if real:
                for cam,view in manifest['source_videos'].items():
                    bank.append(evidence(cam+'_'+suffix,'rgb','real_rgb',role,Path(view['path']),
                                         time,'video_pts',index))
                    bank[-1]['selector']['timestamp_s']=time+view['episode_pts_origin_s']
                    bank[-1]['selector']['episode_index']=36743
                    bank[-1]['selector']['camera']=cam
        if real:
            bank.append(evidence('phase_annotation','annotation','derived_annotation','audit_only',source_root/'goals.jsonl',None,'json_document'))
        else:
            bank.append(evidence('independent_gate','oracle','simulator_oracle','audit_only',quality_path,float(sim_times[-1]),'json_document'))
            bank.append(evidence('model','model','model_asset','audit_only',sim_root/'model.mjb',None,'json_document'))
            bank.append(evidence('privileged_state','privileged_state','simulator_state','audit_only',state_path,start,'npz_row',before,'qpos'))
        outcome={'value':'unknown','epistemic_status':'unknown','domain':'real' if real else 'simulator',
                 'scope':'phase/object outcome unannotated; source language and policy stage are not completion evidence',
                 'evaluated_at_s':None,'evidence_refs':[]}
        if not real and level=='task':
            metric=next(o for o in quality['objects'] if o['name']==task['target_instance_id'])
            passed=metric['stable_full_extent_in_bin_0_5s'] and metric['pickup_proxy']
            outcome={'value':'success' if passed else 'failure','epistemic_status':'derived','domain':'simulator',
                'scope':'object pickup and stable placement at rollout terminal; not task-end state or physical-quality acceptance',
                'evaluated_at_s':float(sim_times[-1]),'evidence_refs':['independent_gate']}
        event_lineage=lineage.copy()
        if not real:event_lineage.update(simulator_version=sim_audit['compilation']['mujoco_version'],scene_initial_state_id=initial_id)
        return {'schema_version':'slow_linked_event_v0.3','id':identifier,'family_id':family,'domain':domain,
            'level':level,'parent_id':parent,'lineage':event_lineage,
            'task':{'number':task['task_number'],'hint':goal['hint'],'object_id':task['target_instance_id'],
                    'object_correspondence_status':'estimated_not_measured'},'phase':phase,
            'span':{'clock':'source_episode' if real else 'simulation','action_start':a,'action_end_exclusive':b,
                    'start_s':start,'end_s':end,'before_state_index':before,'after_state_index':after,
                    'indexing':'state_at_action_boundary' if real else 'post_step_array_boundary_minus_one',
                    'extends_language_hint':bool(real and (a<goal['hint_frame_start'] or b>goal['hint_action_end_exclusive']))},
            'storage':{'state_path':str(state_path),'action_path':str(state_path),'time_path':str(state_path),
                'state_key':state_key,'action_key':'action' if real else 'executed_references',
                'time_key':'timestamp' if real else 'simulation_times_s','action_protocol':'fineart_joint_positions_rad_m_v1',
                'robot_qpos_columns':None if real else columns,
                'state_semantics':'recorded_reference_not_independent_sensor' if real else 'simulator_joint_and_object_state'},
            'action_lineage':{'type':'recorded_reference' if real else 'adapted_ik_policy',
                              'raw_source_modified':False,'executed_targets_changed':not real},
            'input_evidence_refs':[e['id'] for e in bank if e['visibility']=='input'],
            'target_evidence_refs':[e['id'] for e in bank if e['visibility']=='target'],
            'evidence':bank,'actual_outcome':outcome,
            'audit':{'human_review':'pending','physical_quality_passed':None if real else quality['sampled_rigid_contact_quality_passed'],
                'quality_evidence_ref':None if real else 'independent_gate','source_state_alignment_verified':False,
                'training_admission':'review_only' if real else 'blocked',
                'block_reasons':['human_annotation_review_pending','scene_cluster_unknown'] if real else
                    ['contact_quality_failed','cross_initial_state_robustness_unverified','human_review_pending']},'branch':None}

    for task,goal in zip(tasks,goals):
        n=task['task_number'];real_id=f'real_ep036743_task{n:02d}';sim_id=f'adapted_sim_ep036743_task{n:02d}'
        a=goal.get('operation_frame_start',goal['hint_frame_start']);b=goal.get('operation_end_observation',goal['hint_action_end_exclusive'])
        real_phase={'number':None,'name':None,'boundary_status':goal['status'],
                    'label_provenance':'retrospective_motion_inference' if goal['status']=='proposed' else 'source_task_annotation'}
        events.append(make_event('real',task,goal,'task',a,b,real_phase,None,real_id))
        for phase in goal['phases']:
            descriptor={'number':phase['phase_number'],'name':phase['name'],'boundary_status':'proposed',
                        'label_provenance':'retrospective_motion_inference'}
            events.append(make_event('real',task,goal,'phase',phase['frame_start'],phase['action_end_exclusive'],
                descriptor,real_id,f'{real_id}_phase{phase["phase_number"]:02d}'))
        indices=np.flatnonzero(labels[:,0]==n);lo,hi=int(indices[0]),int(indices[-1]+1)
        sim_phase={'number':None,'name':None,'boundary_status':'policy_generated','label_provenance':'simulation_policy_stage'}
        events.append(make_event('adapted_sim',task,goal,'task',lo,hi,sim_phase,None,sim_id))
        for number,name in enumerate(['approach','grasp','lift_transport','place_release','withdraw'],1):
            ids=np.flatnonzero((labels[:,0]==n)&(labels[:,1]==number))
            if len(ids)==0 or not np.all(np.diff(ids)==1):raise ValueError('Missing or noncontiguous generated phase')
            descriptor={'number':number,'name':name,'boundary_status':'policy_generated','label_provenance':'simulation_policy_stage'}
            events.append(make_event('adapted_sim',task,goal,'phase',int(ids[0]),int(ids[-1]+1),descriptor,
                                    sim_id,f'{sim_id}_phase{number:02d}'))
        links.append({'schema_version':'slow_task_link_v0.3','id':f'link_task{n:02d}','family_id':family,
            'real_task_id':real_id,'sim_task_id':sim_id,'relationship':'task_related',
            'state_alignment_verified':False,'temporal_alignment_verified':False,
            'object_correspondence_status':'estimated_not_measured','split_group_id':group,'human_review':'pending'})
        rows.append({'task_number':n,'object_id':task['target_instance_id'],'real_event_id':real_id,
            'real_frame_start':a,'real_frame_end_observation':b,'real_phase_count':len(goal['phases']),
            'boundary_status':goal['status'],'real_outcome':'unknown','sim_event_id':sim_id,
            'sim_contact_quality':'failed','relationship':'task_related','reviewer':'','boundary_ok':'','object_outcome':'','evidence_notes':''})
    validate_bundle(events,links,repo)
    for filename,rows_out in [('real_events.jsonl',[e for e in events if e['domain']=='real']),
                              ('sim_events.jsonl',[e for e in events if e['domain']=='adapted_sim']),('task_links.jsonl',links)]:
        (out/filename).write_text(''.join(json.dumps(e,ensure_ascii=False)+'\n' for e in rows_out))
    (out/'training_approved.jsonl').write_text(''.join(json.dumps(e)+'\n' for e in eligible_training_events(events,repo)))
    preview_event=next(e for e in events if e['id']=='real_ep036743_task01_phase02')
    dump(out/'predict_review_only.json',real_predict_review(preview_event,repo))
    with (out/'human_review.csv').open('w',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    for filename,schema in [('event.schema.json',EVENT_SCHEMA),('task_link.schema.json',LINK_SCHEMA)]:
        dump(repo/'schemas/slow/v0.3'/filename,schema)
    summary={'status':'review_contract_implemented_not_label_validation','source_episode':36743,
        'real_task_events':4,'real_phase_events':sum(e['domain']=='real' and e['level']=='phase' for e in events),
        'sim_task_events':4,'sim_phase_events':20,'task_links':len(links),'unresolved_real_tasks':[2,4],
        'accepted_training_events':0,'new_counterfactual_branches':0,'raw_chunks_copied':False,
        'new_simulation_runs':0,'training_run':False,'source_action_values_modified':False,
        'first_operation_frame_span':[159,623],'first_language_hint_frame_span':[159,621],
        'adjacent_task_overlap_preserved_frames':2,
        'generator_sha256':code,'contract_sha256':sha(Path(__file__).with_name('slow_linked_contract.py')),
        'source_inputs':{str(p):sha(p) for p in [source_root/'manifest.json',source_root/'goals.jsonl',quality_path]}}
    dump(out/'summary.json',summary);print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
