"""SLOW v0.2 master-record contract, causal input checks and training views."""
from __future__ import annotations

import copy
import json
from pathlib import Path
import random

import jsonschema
import numpy as np


def obj(properties: dict, required: list[str] | None = None) -> dict:
    return {'type':'object','properties':properties,'required':required or list(properties),
            'additionalProperties':False}


def array(item: dict) -> dict:
    return {'type':'array','items':item}


TEXT={'type':'string','minLength':1}
NUMBER={'type':'number'}
REFS=array(TEXT)
FACT=obj({'predicate':TEXT,'value':{},'epistemic_status':{'enum':['observed','derived','inferred','predicted','unknown']},
          'evidence_refs':REFS,'valid_at_s':NUMBER,'confidence':{'type':['number','null'],'minimum':0,'maximum':1}})
EVIDENCE=obj({'evidence_id':TEXT,'kind':{'enum':['rgb','proprio','trace','planned_actions','checkpoint','model']},
              'path':TEXT,'source_type':{'enum':['source_real','simulator_observed','derived']},
              'visibility':{'enum':['input','target','audit_only']},'available_at_s':NUMBER})
CANDIDATE=obj({'candidate_id':TEXT,'action_ref':TEXT,'action_count':{'type':'integer','minimum':1},
               'action_space':{'const':'fineart_joint_positions_rad_m_v1'},
               'control_rate_hz':{'type':'number','exclusiveMinimum':0},'horizon_s':{'type':'number','exclusiveMinimum':0}})
METRIC=obj({'name':TEXT,'value':{},'unit':TEXT,'epistemic_status':{'enum':['derived','observed','unknown']},'evidence_refs':REFS})
OUTCOME=obj({'candidate_id':TEXT,'execution_kind':{'enum':['real_logged','simulator_executed','not_executed']},
             'local_result':{'enum':['progress','stalled','retreat','failed','equivalent','unknown']},
             'scope':TEXT,'metrics':array(METRIC),'evidence_refs':REFS})
RATIONALE=obj({'candidate_id':TEXT,'text':TEXT,'grounding_evidence_refs':REFS,
               'annotation_origin':{'enum':['retrospective_template','expert_blind_annotation','model_prediction']},
               'grounding_cutoff_s':NUMBER})
INPUT=obj({'decision_time_s':NUMBER,'task_goal':TEXT,'local_goal':TEXT,'observation_refs':REFS,
           'proprio':obj({'values':{'type':'array','items':NUMBER,'minItems':14,'maxItems':14},
                         'joint_schema_ref':TEXT,'evidence_ref':TEXT,'observed_at_s':NUMBER}),
           'beliefs':array(FACT)})
SUPERVISION=obj({'future_observation_refs':REFS,'outcomes':array(OUTCOME),
                 'rationales':array(RATIONALE),
                 'preference':obj({'preferred_candidate_id':{'type':['string','null']},
                                   'dispreferred_candidate_ids':REFS,'criterion':TEXT,'scope':TEXT}),
                 'monitor':array(obj({'predicate':TEXT,'expected':TEXT,'deadline_s':NUMBER,
                                     'on_violation':{'enum':['reobserve','replan','stop','unknown']}}))})
SCHEMA={
    '$schema':'https://json-schema.org/draft/2020-12/schema',
    '$id':'urn:wmllm:slow:0.2:decision',
    **obj({'schema_version':{'const':'slow_decision_v0.2'},'record_id':TEXT,
           'record_type':{'enum':['real_factual_segment','sim_executed_branch_group']},
           'lineage':obj({'source_dataset':TEXT,'source_episode':{'type':'integer'},
                         'source_action_frame_range':{'type':'array','items':{'type':'integer'},'minItems':2,'maxItems':2},
                         'split_group_id':TEXT,'scene_cluster_id':{'type':['string','null']},
                         'split':{'enum':['review','train','validation','test']},'source_revision':TEXT}),
           'input':INPUT,'candidates':array(CANDIDATE),'supervision':SUPERVISION,'evidence':array(EVIDENCE),
           'audit':obj({'training_admission':{'enum':['review_only','approved','blocked']},
                        'allowed_scopes':REFS,'excluded_scopes':REFS,'private':{'type':'object'}})})}


def resolve(root: Path, value: str) -> Path:
    path=Path(value)
    return path if path.is_absolute() else (root/path).resolve()


def validate_record(record: dict, root: Path, *, check_files: bool = True) -> None:
    jsonschema.Draft202012Validator(SCHEMA).validate(record)
    bank={item['evidence_id']:item for item in record['evidence']}
    assert len(bank)==len(record['evidence']),'duplicate evidence IDs'
    cutoff=record['input']['decision_time_s']
    start,end=record['lineage']['source_action_frame_range']
    assert 0<=start<end,'invalid half-open source action interval'
    assert all(bank[ref]['kind']=='rgb' for ref in record['input']['observation_refs'])
    assert bank[record['input']['proprio']['evidence_ref']]['kind']=='proprio'
    refs=list(record['input']['observation_refs'])+[record['input']['proprio']['evidence_ref']]
    assert record['input']['proprio']['observed_at_s']<=cutoff+1e-6
    for fact in record['input']['beliefs']:
        assert fact['valid_at_s']<=cutoff+1e-6,'future belief in policy input'
        refs.extend(fact['evidence_refs'])
        if fact['epistemic_status']=='unknown':assert fact['value'] is None
    for rationale in record['supervision']['rationales']:
        assert rationale['grounding_cutoff_s']<=cutoff+1e-6
        refs.extend(rationale['grounding_evidence_refs'])
    for ref in refs:
        assert ref in bank,ref
        assert bank[ref]['visibility']=='input',f'non-input evidence leaked: {ref}'
        assert bank[ref]['available_at_s']<=cutoff+1e-6,f'future evidence leaked: {ref}'
    for ref in record['supervision']['future_observation_refs']:
        assert ref in bank and bank[ref]['visibility']=='target'
        assert bank[ref]['available_at_s']>cutoff
    ids=[candidate['candidate_id'] for candidate in record['candidates']]
    assert len(set(ids))==len(ids)>0
    outcomes=record['supervision']['outcomes']
    assert {o['candidate_id'] for o in outcomes}==set(ids)
    assert len(outcomes)==len(ids),'duplicate outcomes'
    for candidate in record['candidates']:
        if check_files:
            actions=np.load(resolve(root,candidate['action_ref']),allow_pickle=False)
            assert actions.shape==(candidate['action_count'],14)
            assert np.isfinite(actions).all()
        assert abs(candidate['action_count']/candidate['control_rate_hz']-candidate['horizon_s'])<1e-5
    for outcome in outcomes:
        assert set(outcome['evidence_refs'])<=set(bank)
        for metric in outcome['metrics']:assert set(metric['evidence_refs'])<=set(bank)
        if outcome['execution_kind']=='not_executed':
            assert outcome['local_result']=='unknown','invented unexecuted branch outcome'
            assert all(m['epistemic_status']=='unknown' for m in outcome['metrics'])
        if record['record_type']=='real_factual_segment':
            assert outcome['execution_kind']=='real_logged'
    if record['record_type']=='real_factual_segment':assert len(ids)==1,'real data cannot contain unobserved physical branches'
    else:
        private=record['audit']['private']
        assert private.get('checkpoint_ref') and private.get('checkpoint_sha256')
        assert len(set(private['candidate_start_state_hashes']))==1
        assert private['candidate_start_state_hashes'][0]==private['checkpoint_sha256']
    preference=record['supervision']['preference']
    winner=preference['preferred_candidate_id']
    if winner is not None:
        assert winner in ids
        assert set(preference['dispreferred_candidate_ids'])<=set(ids)-{winner}
    if record['audit']['training_admission']=='approved':
        assert record['audit']['private'].get('human_review_status')=='approved'
    if check_files:
        for evidence in bank.values():assert resolve(root,evidence['path']).is_file(),evidence['path']


def training_views(record: dict, root: Path, *, allow_review: bool = False) -> list[dict]:
    """Explicit allow-list: privileged state, generator IDs and after-images stay out."""
    validate_record(record,root)
    if record['audit']['training_admission']!='approved' and not allow_review:return []
    bank={item['evidence_id']:item for item in record['evidence']}
    model_input=copy.deepcopy(record['input'])
    model_input['images']=[{'path':str(resolve(root,bank[ref]['path'])),
                            'available_at_s':bank[ref]['available_at_s']} for ref in model_input.pop('observation_refs')]
    model_input['proprio'].pop('evidence_ref')
    candidates=list(record['candidates'])
    random.Random(record['record_id']).shuffle(candidates)
    names={candidate['candidate_id']:f'option_{index}' for index,candidate in enumerate(candidates)}
    plans=[{'candidate_id':names[c['candidate_id']],
            'joint_position_targets':np.load(resolve(root,c['action_ref']),allow_pickle=False).tolist(),
            'action_space':c['action_space'],
            'control_rate_hz':c['control_rate_hz'],'horizon_s':c['horizon_s']} for c in candidates]
    common={'source_record':record['record_id'],'split_group_id':record['lineage']['split_group_id'],
            'source_domain':record['record_type'],'admission':record['audit']['training_admission']}
    views=[]
    for outcome in record['supervision']['outcomes']:
        plan=next(p for p in plans if p['candidate_id']==names[outcome['candidate_id']])
        target={'local_result':None if outcome['local_result']=='unknown' else outcome['local_result'],
                'scope':outcome['scope'],'epistemic_status':'predicted',
                'metrics':[{key:metric[key] for key in ('name','value','unit')}
                           for metric in outcome['metrics'] if metric['epistemic_status']!='unknown']}
        views.append({**common,'task':'predict','model_input':{**model_input,'candidate':plan},'target':target,
                      'loss_mask':{'local_result':outcome['local_result']!='unknown',
                                   'metrics':bool(target['metrics'])}})
    preference=record['supervision']['preference']
    if preference['preferred_candidate_id'] is not None:
        views.append({**common,'task':'choose','model_input':{**model_input,'candidates':plans},
            'target':{'preferred_candidate_id':names[preference['preferred_candidate_id']],
                      'criterion':preference['criterion'],
                      'monitor':record['supervision']['monitor'],
                      'rationales':[{'candidate_id':names[r['candidate_id']],'text':r['text']}
                                    for r in record['supervision']['rationales']]}})
    return views


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-schema',type=Path,required=True)
    args=parser.parse_args();args.write_schema.parent.mkdir(parents=True,exist_ok=True)
    args.write_schema.write_text(json.dumps(SCHEMA,ensure_ascii=False,indent=2)+'\n')
