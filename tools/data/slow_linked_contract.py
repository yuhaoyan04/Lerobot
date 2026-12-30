"""SLOW v0.3 review events: separate real/sim evidence and task-only links."""
from __future__ import annotations

import copy
from functools import lru_cache
import json
import hashlib
from pathlib import Path

import jsonschema
import numpy as np

from slow_contract import obj, array, TEXT, NUMBER

INT = {'type':'integer','minimum':0}
NULL_INT = {'type':['integer','null'],'minimum':0}
NULL_TEXT = {'type':['string','null']}
REFS = array(TEXT)
SELECTOR = obj({'kind':{'enum':['video_pts','source_row','npz_row','json_document']},
                'index':NULL_INT,'array_key':NULL_TEXT,'timestamp_s':{'type':['number','null']},
                'columns':{'type':['array','null'],'items':INT},'episode_index':NULL_INT,'camera':NULL_TEXT})
EVIDENCE = obj({'id':TEXT,'kind':{'enum':['rgb','proprio','annotation','oracle','privileged_state','model']},
    'source_type':{'enum':['real_rgb','recorded_reference','simulator_state','derived_annotation','simulator_oracle','model_asset']},
    'visibility':{'enum':['input','target','audit_only']},'path':TEXT,'selector':SELECTOR,
    'available_at_s':{'type':['number','null']}})
OUTCOME = obj({'value':{'enum':['unknown','success','failure']},
    'epistemic_status':{'enum':['unknown','derived','observed']},
    'domain':{'enum':['real','simulator']},'scope':TEXT,
    'evaluated_at_s':{'type':['number','null']},'evidence_refs':REFS})
EVENT_SCHEMA = {'$schema':'https://json-schema.org/draft/2020-12/schema',
    '$id':'urn:wmllm:slow:0.3:event', **obj({
    'schema_version':{'const':'slow_linked_event_v0.3'},'id':TEXT,'family_id':TEXT,
    'domain':{'enum':['real','adapted_sim']},'level':{'enum':['task','phase']},'parent_id':NULL_TEXT,
    'lineage':obj({'source_dataset':{'const':'FineART'},'related_source_episode':INT,
        'source_revision':TEXT,'source_manifest_path':TEXT,'source_manifest_sha256':TEXT,'split_group_id':TEXT,'scene_cluster_id':NULL_TEXT,
        'split':{'enum':['review','train','validation','test']},'generator_sha256':TEXT,
        'simulator_version':NULL_TEXT,'scene_initial_state_id':NULL_TEXT,'random_seed':NULL_INT}),
    'task':obj({'number':{'type':'integer','minimum':1},'hint':TEXT,'object_id':TEXT,
                'object_correspondence_status':{'const':'estimated_not_measured'}}),
    'phase':obj({'number':{'type':['integer','null'],'minimum':1},'name':NULL_TEXT,
        'boundary_status':{'enum':['proposed','unresolved','policy_generated']},
        'label_provenance':{'enum':['retrospective_motion_inference','source_task_annotation','simulation_policy_stage']}}),
    'span':obj({'clock':{'enum':['source_episode','simulation']},'action_start':INT,
        'action_end_exclusive':INT,'start_s':NUMBER,'end_s':NUMBER,
        'before_state_index':INT,'after_state_index':INT,
        'indexing':{'enum':['state_at_action_boundary','post_step_array_boundary_minus_one']},
        'extends_language_hint':{'type':'boolean'}}),
    'storage':obj({'state_path':TEXT,'action_path':TEXT,'time_path':TEXT,
        'state_key':TEXT,'action_key':TEXT,'time_key':TEXT,
        'action_protocol':{'const':'fineart_joint_positions_rad_m_v1'},
        'robot_qpos_columns':{'type':['array','null'],'items':INT,'minItems':14,'maxItems':14,'uniqueItems':True},
        'state_semantics':{'enum':['recorded_reference_not_independent_sensor','simulator_joint_and_object_state']}}),
    'action_lineage':obj({'type':{'enum':['recorded_reference','adapted_ik_policy']},
        'raw_source_modified':{'const':False},'executed_targets_changed':{'type':'boolean'}}),
    'input_evidence_refs':REFS,'target_evidence_refs':REFS,'evidence':array(EVIDENCE),
    'actual_outcome':OUTCOME,
    'audit':obj({'human_review':{'enum':['pending','approved','rejected']},
        'physical_quality_passed':{'type':['boolean','null']},'quality_evidence_ref':NULL_TEXT,
        'source_state_alignment_verified':{'const':False},'training_admission':{'enum':['review_only','blocked','approved']},
        'block_reasons':REFS}),
    'branch':{'type':'null'}})}
LINK_SCHEMA = {'$schema':'https://json-schema.org/draft/2020-12/schema',
    '$id':'urn:wmllm:slow:0.3:task-link', **obj({
    'schema_version':{'const':'slow_task_link_v0.3'},'id':TEXT,'family_id':TEXT,
    'real_task_id':TEXT,'sim_task_id':TEXT,'relationship':{'const':'task_related'},
    'state_alignment_verified':{'const':False},'temporal_alignment_verified':{'const':False},
    'object_correspondence_status':{'const':'estimated_not_measured'},
    'split_group_id':TEXT,'human_review':{'const':'pending'}})}


def resolve(root: Path, value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else root / path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=8)
def file_sha256(path: str) -> str:
    digest=hashlib.sha256()
    with open(path,'rb') as handle:
        for block in iter(lambda:handle.read(1024*1024),b''):digest.update(block)
    return digest.hexdigest()


@lru_cache(maxsize=4)
def native_arrays(path: str) -> dict[str,np.ndarray]:
    with np.load(path,allow_pickle=False) as values:
        result={key:values[key].copy() for key in ('qpos','executed_references','simulation_times_s')}
    for value in result.values():value.setflags(write=False)
    return result


@lru_cache(maxsize=4)
def model_robot_columns(path: str) -> tuple[int,...]:
    import mujoco
    model=mujoco.MjModel.from_binary_path(path)
    names=[f'follower_{arm}_joint_{j}' if j<6 else f'follower_{arm}_right_carriage_joint'
           for arm in ('left','right') for j in range(7)]
    joints=[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_JOINT,n) for n in names]
    require(all(j>=0 for j in joints),'Missing robot joints')
    return tuple(int(model.jnt_qposadr[j]) for j in joints)


def validate_event(event: dict, root: Path, *, check_files: bool = True) -> None:
    jsonschema.Draft202012Validator(EVENT_SCHEMA).validate(event)
    span = event['span']; a = span['action_start']; b = span['action_end_exclusive']
    require(a < b and span['start_s'] < span['end_s'], 'Invalid event interval')
    bank = {e['id']:e for e in event['evidence']}
    require(len(bank) == len(event['evidence']), 'Duplicate evidence IDs')
    real = event['domain'] == 'real'
    expected = (a,b) if real else (a-1,b-1)
    require((span['before_state_index'],span['after_state_index']) == expected, 'State/action off-by-one')
    require(span['clock'] == ('source_episode' if real else 'simulation'), 'Mixed clocks')
    require(span['indexing'] == ('state_at_action_boundary' if real else 'post_step_array_boundary_minus_one'), 'Wrong indexing convention')
    lineage = event['action_lineage']
    require(lineage['type'] == ('recorded_reference' if real else 'adapted_ik_policy'), 'Wrong action lineage')
    require(lineage['executed_targets_changed'] != real, 'Adapted controls cannot be source actions')
    require(event['storage']['state_semantics'] == ('recorded_reference_not_independent_sensor' if real else 'simulator_joint_and_object_state'), 'Wrong state semantics')
    require((event['level'] == 'task') == (event['parent_id'] is None), 'Invalid parent relationship')
    for role, refs, visibility in [('input',event['input_evidence_refs'],'input'),('target',event['target_evidence_refs'],'target')]:
        for ref in refs:
            require(ref in bank, 'Unknown evidence reference')
            evidence = bank[ref]
            require(evidence['visibility'] == visibility, 'Evidence role mismatch')
            require(evidence['kind'] in ('rgb','proprio'), 'Oracle/privileged evidence leaked into model observations')
            time = evidence['available_at_s']
            require(time is not None, 'Missing observation time')
            require(time <= span['start_s']+1e-5 if role=='input' else time > span['start_s'], 'Future input or nonfuture target')
    if real:
        require(all(e['source_type'] in ('real_rgb','recorded_reference','derived_annotation') for e in bank.values()), 'Simulated truth in real record')
        require(event['actual_outcome']['domain'] == 'real', 'Real outcome domain mismatch')
    else:
        require(event['actual_outcome']['domain'] == 'simulator', 'Sim outcome domain mismatch')
        require(bool(event['lineage']['simulator_version']) and bool(event['lineage']['scene_initial_state_id']), 'Missing simulation provenance')
        columns=event['storage']['robot_qpos_columns']
        require(columns is not None and len(columns)==14 and len(set(columns))==14, 'Missing robot-only simulator state selector')
        for e in bank.values():
            if e['kind']=='proprio':require(e['selector']['columns']==columns, 'Privileged simulator qpos exposed as proprio')
        qref = event['audit']['quality_evidence_ref']
        require(qref in bank and bank[qref]['kind']=='oracle' and bank[qref]['visibility']=='audit_only', 'Missing private simulation gate')
        if check_files:
            gate = json.loads(resolve(root,bank[qref]['path']).read_text())
            require(gate.get('schema_version')=='fineart_adapted_simulation_gate_v06', 'Wrong independent oracle format')
            model_evidence=[e for e in bank.values() if e['kind']=='model']
            require(len(model_evidence)==1, 'Missing simulation model')
            require(gate['evidence_provenance']['states_sha256']==file_sha256(str(resolve(root,event['storage']['state_path']))), 'Oracle belongs to a different trajectory')
            require(gate['evidence_provenance']['model_sha256']==file_sha256(str(resolve(root,model_evidence[0]['path']))), 'Oracle belongs to a different model')
            require(tuple(columns)==model_robot_columns(str(resolve(root,model_evidence[0]['path']))), 'Object coordinates masquerading as robot proprio')
            require(event['audit']['physical_quality_passed'] == gate['sampled_rigid_contact_quality_passed'], 'Quality flag disagrees with independent audit')
    outcome = event['actual_outcome']
    if not real and event['level']=='phase':
        require(outcome['value']=='unknown', 'Episode outcome cannot label a simulation phase')
    require(set(outcome['evidence_refs']) <= set(bank), 'Unknown outcome evidence')
    if outcome['value'] == 'unknown':
        require(outcome['epistemic_status']=='unknown' and outcome['evaluated_at_s'] is None, 'Unknown outcome must remain unknown')
    else:
        require(bool(outcome['evidence_refs']) and outcome['epistemic_status']!='unknown' and outcome['evaluated_at_s'] is not None, 'Unsupported outcome')
        if real:
            require(all(bank[ref]['source_type']=='real_rgb' for ref in outcome['evidence_refs']), 'Real object outcome lacks real visual evidence')
        else:
            require(all(bank[ref]['source_type']=='simulator_oracle' for ref in outcome['evidence_refs']), 'Sim outcome lacks oracle evidence')
            if check_files:
                metric=next(o for o in gate['objects'] if o['name']==event['task']['object_id'])
                success=metric['stable_full_extent_in_bin_0_5s'] and metric['pickup_proxy']
                require(outcome['value']==('success' if success else 'failure'), 'Outcome disagrees with terminal object oracle')
                require(outcome['evaluated_at_s']==bank[qref]['available_at_s'], 'Terminal oracle timestamp mismatch')
    audit = event['audit']
    if audit['training_admission']=='approved':
        require(audit['human_review']=='approved', 'Design approval is not annotation approval')
        require(event['lineage']['split']!='review' and event['lineage']['scene_cluster_id'] is not None, 'Unresolved dataset split')
        require(not audit['block_reasons'], 'Blocked record cannot be admitted')
        if not real:
            require(audit['physical_quality_passed'] is True, 'Failed physics cannot be admitted')
    if check_files:
        store=event['storage']
        require(store['action_path']==store['state_path']==store['time_path'],'Review contract expects one trajectory container')
        require(store['state_key']==('observation.state' if real else 'qpos') and store['action_key']==('action' if real else 'executed_references') and store['time_key']==('timestamp' if real else 'simulation_times_s'),'Wrong trajectory array keys')
        manifest_path=str(resolve(root,event['lineage']['source_manifest_path']))
        require(file_sha256(manifest_path)==event['lineage']['source_manifest_sha256'],'Source metadata changed')
        manifest=json.loads(Path(manifest_path).read_text())
        require(manifest['source_episode']==event['lineage']['related_source_episode'],'Wrong source metadata episode')
        if real:
            require(store['state_path']==manifest['source_parquet'],'Wrong source episode storage')
            from read_fineart_segment import episode_arrays
            data=episode_arrays(str(resolve(root,store['state_path'])),event['lineage']['related_source_episode'])
            times=data['timestamp'];actions=data['action']
        else:
            data=native_arrays(str(resolve(root,store['state_path'])))
            times=data['simulation_times_s'];actions=data['executed_references']
        require(b < len(times) if real else b <= len(times),'Trajectory boundary out of range')
        require(actions.ndim==2 and actions.shape[1]==14 and np.isfinite(actions[a:b]).all(),'Invalid 14D action matrix')
        require(np.all(np.diff(times)>0),'Nonmonotonic trajectory clock')
        require(abs(float(times[expected[0]])-span['start_s'])<1e-5 and abs(float(times[expected[1]])-span['end_s'])<1e-5,'Declared time disagrees with storage')
        for ref,index in [('before',expected[0]),('after',expected[1])]:
            require(bank[ref]['selector']['index']==index and bank[ref]['path']==store['state_path'] and bank[ref]['selector']['array_key']==store['state_key'],'Wrong observation row')
            require(bank[ref]['selector']['episode_index']==(event['lineage']['related_source_episode'] if real else None),'Missing source episode selection')
        for e in bank.values():
            if e['kind']=='rgb':
                selector=e['selector'];camera=selector['camera']
                require(camera in manifest['source_videos'],'Missing source camera role')
                view=manifest['source_videos'][camera]
                require(e['path']==view['path'],'Wrong source video')
                require(abs(selector['timestamp_s']-e['available_at_s']-view['episode_pts_origin_s'])<1e-5,'Video PTS leaks another observation time')
                require(selector['index']==(a if e['visibility']=='input' else b),'Wrong RGB frame index')
            require(resolve(root,e['path']).is_file(), f'Missing evidence file: {e["path"]}')
        for key in ('state_path','action_path','time_path'):
            require(resolve(root,event['storage'][key]).is_file(), 'Missing trajectory storage')


def validate_bundle(events: list[dict], links: list[dict], root: Path) -> None:
    bank = {e['id']:e for e in events}
    require(len(bank)==len(events), 'Duplicate event IDs')
    for event in events:
        validate_event(event,root)
        if event['parent_id']:
            parent = bank[event['parent_id']]
            require(parent['level']=='task' and event['domain']==parent['domain'], 'Invalid phase parent')
            require(parent['span']['action_start']<=event['span']['action_start']<event['span']['action_end_exclusive']<=parent['span']['action_end_exclusive'], 'Phase outside operation span')
            require(parent['family_id']==event['family_id'] and parent['lineage']['split_group_id']==event['lineage']['split_group_id'], 'Cross-family child')
    require(len({link['id'] for link in links})==len(links), 'Duplicate link IDs')
    for link in links:
        jsonschema.Draft202012Validator(LINK_SCHEMA).validate(link)
        real,sim = [bank[link[k]] for k in ('real_task_id','sim_task_id')]
        require(real['domain']=='real' and sim['domain']=='adapted_sim' and real['level']==sim['level']=='task', 'Only cross-domain task links are supported')
        require(real['task']['number']==sim['task']['number'] and real['task']['object_id']==sim['task']['object_id'], 'Different tasks linked')
        require(real['family_id']==sim['family_id']==link['family_id'], 'Different families linked')
        require(real['lineage']['split_group_id']==sim['lineage']['split_group_id']==link['split_group_id'], 'Split leakage across linked episodes')


def eligible_training_events(events: list[dict], root: Path) -> list[dict]:
    for event in events:
        validate_event(event,root)
    return [copy.deepcopy(e) for e in events if e['audit']['training_admission']=='approved']


def real_predict_review(event: dict, root: Path) -> dict:
    """One action-conditioned review view, not a production training exporter."""
    validate_event(event,root)
    require(event['domain']=='real' and event['audit']['training_admission']=='review_only', 'Only a real pending-review preview is supported')
    from read_fineart_segment import episode_arrays
    store = event['storage']; span = event['span']; a,b = span['action_start'],span['action_end_exclusive']
    arrays = episode_arrays(str(resolve(root,store['state_path'])),event['lineage']['related_source_episode'])
    bank = {e['id']:e for e in event['evidence']}
    frames = [copy.deepcopy(bank[ref]) for ref in event['input_evidence_refs'] if bank[ref]['kind']=='rgb']
    # Audit paths, phase names, generator IDs and future observations are absent.
    for frame in frames:
        for key in ('id','source_type','visibility'):
            frame.pop(key)
    return {'view_version':'slow_predict_review_v0.3','source_event':event['id'],'review_only':True,
        'model_input':{'task_goal':event['task']['hint'],'current_time_s':span['start_s'],
            'current_rgb_frames':frames,'current_recorded_reference':arrays['state'][a].tolist(),
            'given_candidate':{'protocol':store['action_protocol'], 'targets':arrays['action'][a:b].tolist(),
                               'duration_s':float(arrays['timestamp'][b]-arrays['timestamp'][a])}},
        'target':{'recorded_reference_delta':(arrays['state'][b]-arrays['state'][a]).tolist(),
                  'object_outcome':None},
        'loss_mask':{'recorded_reference_delta':True,'object_outcome':False},
        'interpretation':'Provided-plan prediction; recorded references are not independent robot feedback.'}


def validate_predict_review(view: dict, event: dict) -> None:
    require(view['source_event']==event['id'] and view['review_only'] is True, 'Wrong review event')
    model_input=view['model_input']
    require(set(model_input)=={'task_goal','current_time_s','current_rgb_frames','current_recorded_reference','given_candidate'}, 'Unexpected policy input field')
    require(model_input['current_time_s']==event['span']['start_s'], 'Wrong prediction cutoff')
    for frame in model_input['current_rgb_frames']:
        require(frame['kind']=='rgb' and frame['available_at_s']<=model_input['current_time_s'], 'Future or nonvisual input')
    actions=np.asarray(model_input['given_candidate']['targets'])
    require(actions.ndim==2 and actions.shape[1]==14 and np.isfinite(actions).all(), 'Invalid candidate action matrix')
    require(view['target']['object_outcome'] is None and view['loss_mask']['object_outcome'] is False, 'Unknown object label must be masked')
