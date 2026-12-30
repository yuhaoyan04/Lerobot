"""Separate object operations from coarse action steps; preserve uncertainty."""
from __future__ import annotations

import copy
from pathlib import Path
import hashlib

GROUPS={
    'approach_align':0,'approach':0,
    'grasp_attempt':1,'grasp_lift_transport_attempt':1,'lift_transport_attempt':1,
    'grasp':1,'lift_transport':1,
    'place_release_attempt':2,'withdraw_transition':2,'place_release':2,'withdraw':2,
}
NAMES=['approach_align','grasp_lift_transport_attempt','place_release_withdraw_attempt']


def coarse_steps(task: dict, events: list[dict], minimum_s: float=.6,
                 transition_s: float=.2) -> tuple[list[dict],dict]:
    if not events:return [],{'status':'unresolved','reason':'no source phase evidence'}
    ordered=sorted(events,key=lambda e:e['span']['action_start'])
    a,b=task['span']['action_start'],task['span']['action_end_exclusive']
    if ordered[0]['span']['action_start']!=a or ordered[-1]['span']['action_end_exclusive']!=b:
        raise ValueError('Operation endpoints are not covered')
    if any(x['span']['action_end_exclusive']!=y['span']['action_start'] for x,y in zip(ordered,ordered[1:])):
        raise ValueError('Source phases contain a gap or overlap')
    try:groups=[GROUPS[e['phase']['name']] for e in ordered]
    except KeyError as error:raise ValueError(f'Unknown action semantics: {error}') from error
    if groups!=sorted(groups) or set(groups)!={0,1,2}:
        return [],{'status':'unresolved','reason':'missing or unordered semantic step evidence'}
    result=[];mapping=[]
    code=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    for number in range(3):
        members=[e for e,g in zip(ordered,groups) if g==number];first,last=members[0],members[-1]
        if last['span']['end_s']-first['span']['start_s']<minimum_s:
            return [],{'status':'unresolved','reason':'insufficient sustained coarse-step evidence'}
        item=copy.deepcopy(first);item['id']=task['id']+f'_action_step{number+1:02d}'
        item['phase']['number']=number+1;item['phase']['name']=NAMES[number]
        item['span']['action_end_exclusive']=last['span']['action_end_exclusive']
        item['span']['after_state_index']=last['span']['after_state_index'];item['span']['end_s']=last['span']['end_s']
        item['span']['extends_language_hint']=any(e['span']['extends_language_hint'] for e in members)
        item['evidence']=[copy.deepcopy(e) for e in first['evidence'] if e['visibility']!='target']+[
            copy.deepcopy(e) for e in last['evidence'] if e['visibility']=='target']
        item['target_evidence_refs']=last['target_evidence_refs'].copy()
        item['lineage']['generator_sha256']=code
        result.append(item);mapping.append({'step_id':item['id'],'source_micro_event_ids':[e['id'] for e in members]})
    # These windows mark review ambiguity; they are not statistical confidence intervals.
    windows=[]
    for left,right in zip(result,result[1:]):
        boundary=right['span']['start_s']
        radius=min(transition_s,(left['span']['end_s']-left['span']['start_s'])/4,
                   (right['span']['end_s']-right['span']['start_s'])/4)
        windows.append({'from_step':left['phase']['number'],'to_step':right['phase']['number'],
            'start_s':boundary-radius,'end_s':boundary+radius,
            'proposed_boundary_s':boundary,'proposed_boundary_index':right['span']['action_start'],
            'status':'heuristic_review_window_not_measured_confidence'})
    return result,{'status':'proposed','main_phase_unit':'one_complete_object_operation',
        'main_phase_number':task['task']['number'],'action_step_count':3,
        'source_micro_phase_count':len(events),'mapping':mapping,'transition_windows':windows,
        'minimum_step_s':minimum_s,'review_transition_half_width_s':transition_s,
        'human_review':'pending','label_training_in_transition_windows':False,
        'source_actions_or_timing_modified':False,'generator_sha256':code}


def display_assignment(steps: list[dict], boundary: int, time_s: float,
                       hierarchy: dict | None=None) -> dict:
    if not steps:raise ValueError('No action step evidence')
    found=[s for s in steps if s['span']['action_start']<=boundary<s['span']['action_end_exclusive']]
    if not found and boundary==steps[-1]['span']['action_end_exclusive']:found=[steps[-1]]
    if len(found)!=1:raise ValueError('Frame does not belong to exactly one step')
    step=found[0]
    window=next((w for w in (hierarchy or {}).get('transition_windows',[]) if w['start_s']<=time_s<w['end_s']),None)
    return {'step_event':step,'display_step_number':None if window else step['phase']['number'],
            'proposed_step_number':step['phase']['number'],'transition':window,
            'label_status':'transition_review' if window else 'proposed_stable_step'}
