#!/usr/bin/env python3
"""Build two evidence-backed SLOW master records and review-only training views."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path

import av
import mujoco
import numpy as np
import pyarrow.parquet as pq
from jsonschema import ValidationError

from slow_contract import validate_record, training_views


def write(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')


def fact(predicate: str, value, status: str, refs: list, time: float) -> dict:
    return {'predicate':predicate,'value':value,'epistemic_status':status,'evidence_refs':refs,
            'valid_at_s':time,'confidence':None}


def evidence(key: str, kind: str, path: Path, source: str, role: str, time: float) -> dict:
    return {'evidence_id':key,'kind':kind,'path':str(path.resolve()),'source_type':source,
            'visibility':role,'available_at_s':time}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--branches',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();branches,out=args.branches.resolve(),args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    execution=json.loads((branches/'branch_execution.json').read_text())
    pilot=Path(execution['source_pilot']);metadata=json.loads((pilot/'metrics.json').read_text())
    now,end=execution['decision_time_s'],execution['end_time_s'];start=execution['fork_frame'];stop=start+execution['horizon_frames']
    table=pq.read_table(metadata['source_files']['parquet'],filters=[
        ('episode_index','=',execution['source_episode']),('frame_index','>=',start),('frame_index','<=',stop)],
        columns=['frame_index','timestamp','observation.state','action'])
    rows=sorted(table.to_pylist(),key=lambda row:row['frame_index'])
    real_state=rows[0]['observation.state'];real_actions=np.array([r['action'] for r in rows[:-1]])
    np.save(out/'real_actions.npy',real_actions)
    write(out/'real_proprio.json',{'timestamp_s':now,'values':real_state})
    write(out/'sim_proprio.json',{'timestamp_s':now,'values':execution['initial_simulated_proprio']})
    pilot_start=metadata['source_frame_range_inclusive'][0]
    with av.open(str(pilot/'videos/source_cam_high.mp4')) as container:
        for index,frame in enumerate(container.decode(video=0)):
            if index==start-pilot_start:frame.to_image().save(out/'real_before.jpg')
            if index==stop-pilot_start:
                frame.to_image().save(out/'real_after.jpg');break
    lineage={'source_dataset':'lerobot/FineART','source_episode':execution['source_episode'],
        'source_action_frame_range':[start,stop],'split_group_id':f'FineART/episode_{execution["source_episode"]}',
        'scene_cluster_id':None,'split':'review','source_revision':metadata['source_dataset_revision']}
    def common(record_id: str, kind: str, state: list, before: Path, proprio: Path, domain: str) -> dict:
        return {'schema_version':'slow_decision_v0.2','record_id':record_id,'record_type':kind,'lineage':copy.deepcopy(lineage),
                'input':{'decision_time_s':now,'task_goal':'Put the right big violet dice into the green bin',
                         'local_goal':'Approach the target before attempting contact; judge local approach progress only.',
                         'observation_refs':['before_rgb'],
                         'proprio':{'values':state,'joint_schema_ref':'configs/robots/fineart_trossen_v1.json',
                                   'evidence_ref':'current_proprio','observed_at_s':now},
                         'beliefs':[fact('target_grasped',None,'unknown',['before_rgb'],now)]},
                'candidates':[],'supervision':{'future_observation_refs':[],'outcomes':[],
                    'rationales':[],'preference':{'preferred_candidate_id':None,'dispreferred_candidate_ids':[],
                                                 'criterion':'not_available','scope':'no_preference'},
                    'monitor':[{'predicate':'estimated_gripper_target_distance','expected':'decreases before contact',
                                'deadline_s':end,'on_violation':'reobserve'}]},
                'evidence':[evidence('before_rgb','rgb',before,domain,'input',now),
                            evidence('current_proprio','proprio',proprio,domain,'input',now)],
                'audit':{'training_admission':'review_only','allowed_scopes':[],
                         'excluded_scopes':['real_physical_counterfactual_truth','grasp_slip_prediction'],
                         'private':{'human_review_status':'pending','annotation_author':'deterministic_builder',
                                    'task_context_origin':'source subtask active before decision; local goal proposed for review',
                                    'scene_cluster_status':'unknown_do_not_finalize_splits',
                                    'record_builder_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}}}
    real=common('real_ep36743_f200_230','real_factual_segment',real_state,out/'real_before.jpg',out/'real_proprio.json','source_real')
    real['candidates']=[{'candidate_id':'c1','action_ref':str(out/'real_actions.npy'),'action_count':len(real_actions),
                         'control_rate_hz':30.,'horizon_s':len(real_actions)/30}]
    real['evidence'].extend([evidence('after_rgb','rgb',out/'real_after.jpg','source_real','target',end),
                             evidence('source_state_evidence','trace',Path(metadata['source_files']['parquet']),'source_real','audit_only',end)])
    real['supervision']['future_observation_refs']=['after_rgb']
    model=mujoco.MjModel.from_binary_path(execution['model_ref']);data=mujoco.MjData(model)
    # FK is derived from source joint values and nominal robot geometry, not measured object pose.
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'simulation'))
    from replay_fineart_episode import install_robot_state
    sid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,'follower_right_ee_site')
    poses=[]
    for row in (rows[0],rows[-1]):
        install_robot_state(model,data,np.array(row['observation.state']));mujoco.mj_forward(model,data)
        poses.append(data.site_xpos[sid].copy())
    real['supervision']['outcomes']=[{'candidate_id':'c1','execution_kind':'real_logged','local_result':'unknown',
        'scope':'source FK displacement is derived; object interaction/result not measured',
        'metrics':[{'name':'right_eef_translation_delta','value':(poses[1]-poses[0]).tolist(),
                    'unit':'m_MJCF_world','epistemic_status':'derived','evidence_refs':['source_state_evidence']}],
        'evidence_refs':['after_rgb','source_state_evidence']}]
    real['audit']['allowed_scopes']=['source_observation_comparison','proprio_to_fk_motion_prediction']
    real['audit']['private']['future_source_frame_range']=[start,stop]
    sim=common('sim_ep36743_f200_230','sim_executed_branch_group',execution['initial_simulated_proprio'],
                branches/'before.jpg',out/'sim_proprio.json','simulator_observed')
    sim['audit']['allowed_scopes']=['review_noncontact_local_approach_prediction']
    sim['audit']['private'].update({'checkpoint_ref':str(branches/execution['checkpoint_ref']),
        'checkpoint_sha256':execution['checkpoint_sha256'],'state_spec':execution['state_spec'],
        'checkpoint_hash_encoding':'sha256 of float64 integration-vector bytes; separate from npy file hash',
        'model_ref':execution['model_ref'],'model_sha256':execution['model_sha256'],
        'simulator_version':mujoco.__version__,'random_seed':None,'randomness':'deterministic fixed scene; no randomized generator',
        'candidate_start_state_hashes':[r['checkpoint_sha256'] for r in execution['branches']],
        'branch_generator_metadata':{r['candidate_id']:r['generator_audit_only'] for r in execution['branches']},
        'privileged_initial_object_xyz_m':execution['initial_object_xyz_m_privileged'],
        'robustness_trials':execution['robustness_trials'],'full_scene_safety_validated':False,
        'sim_to_real_alignment':'approximate_unverified_for_counterfactual_transfer',
        'contact_generalization_gate':'failed'})
    for branch in execution['branches']:
        cid=branch['candidate_id'];trace=f'{cid}_trace';after=f'{cid}_after'
        sim['candidates'].append({'candidate_id':cid,'action_ref':str(branches/branch['actions_ref']),
            'action_count':execution['horizon_frames'],'control_rate_hz':30.,'horizon_s':execution['horizon_frames']/30})
        sim['evidence'].extend([evidence(trace,'trace',branches/branch['trace_ref'],'simulator_observed','audit_only',end),
                               evidence(after,'rgb',branches/branch['after_image_ref'],'simulator_observed','target',end)])
        sim['supervision']['future_observation_refs'].append(after)
        sim['supervision']['outcomes'].append({'candidate_id':cid,'execution_kind':'simulator_executed',
            'local_result':branch['local_result'],'scope':'simulated local distance change over 1s only',
            'metrics':[{'name':'gripper_target_distance_delta','value':branch['distance_change_m'],
                        'unit':'m','epistemic_status':'derived','evidence_refs':[trace]}], 'evidence_refs':[trace,after]})
    sim['supervision']['preference']={'preferred_candidate_id':'c2','dispreferred_candidate_ids':['c1'],
        'criterion':'decrease target distance by >=0.02m under the supplied local approach goal',
        'scope':'local approach only; hold is stalled, not global task failure; safety unverified'}
    sim['supervision']['rationales']=[{'candidate_id':'c2',
        'text':'当前目标是接近方块。先减小手爪与目标的距离，再检查接触与夹持；若没有接近，应重新观察和对齐。',
        'grounding_evidence_refs':['before_rgb','current_proprio'],
        'annotation_origin':'retrospective_template','grounding_cutoff_s':now}]
    records=[real,sim];views=[]
    for record in records:
        for candidate in record['candidates']:
            candidate['action_space']='fineart_joint_positions_rad_m_v1'
        validate_record(record,out)
        assert training_views(record,out)==[], 'review-only sample must not enter default training export'
        views.extend(training_views(record,out,allow_review=True))
    (out/'master_records.jsonl').write_text(''.join(json.dumps(record,ensure_ascii=False)+'\n' for record in records))
    (out/'training_views.review_only.jsonl').write_text(''.join(json.dumps(view,ensure_ascii=False)+'\n' for view in views))
    # Regression checks use intentional corruptions of real evidence-bearing records.
    cases={}
    def rejects(name: str, record: dict) -> None:
        try:validate_record(record,out)
        except (AssertionError,ValidationError) as error:
            cases[name]=type(error).__name__;return
        raise RuntimeError(f'Invalid record accepted: {name}')
    bad=copy.deepcopy(real);bad['input']['observation_refs']=['after_rgb'];rejects('future_image_in_policy_input',bad)
    bad=copy.deepcopy(sim);bad['supervision']['outcomes'][0]['execution_kind']='not_executed';rejects('invented_counterfactual_outcome',bad)
    bad=copy.deepcopy(sim);bad['audit']['private']['candidate_start_state_hashes'][0]='different';rejects('mismatched_branch_checkpoint',bad)
    bad=copy.deepcopy(sim);bad['supervision']['rationales'][0]['grounding_evidence_refs']=['c2_after'];rejects('hindsight_evidence_in_preaction_explanation',bad)
    bad=copy.deepcopy(sim);bad['input']['oracle_object_pose']=[0.,0.,0.];rejects('privileged_input_field',bad)
    bad=copy.deepcopy(sim);bad['input']['beliefs'][0]['valid_at_s']=end;rejects('future_belief_timestamp',bad)
    for view in views:
        encoded=json.dumps(view['model_input'])
        assert 'privileged' not in encoded and 'generator_audit_only' not in encoded
        assert 'checkpoint' not in encoded and 'after.jpg' not in encoded
    write(out/'validation.json',{'status':'passed','master_records':len(records),'review_training_views':len(views),
        'default_training_export_records':0,'intentional_corruption_checks':cases,
        'real_object_outcome':'unknown_not_invented','source_sim_split_group_shared':True})
    print(json.dumps({'records':len(records),'views':len(views),'negative_checks':cases},indent=2))


if __name__=='__main__':
    main()
