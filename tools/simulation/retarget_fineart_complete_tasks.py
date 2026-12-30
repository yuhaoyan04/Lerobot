#!/usr/bin/env python3
"""Object-centric simulation pilot. NEW controls, never exact source replay."""
from __future__ import annotations

import argparse,json,shutil,sys,os
from pathlib import Path

import mujoco
import numpy as np
from scipy.spatial.transform import Rotation,Slerp

from compile_fineart_profile import compile_profile
from replay_fineart_episode import install_robot_state,sha256
from replay_fineart_modeled_prefix import robot_indices
from fineart_grasp_planner import plan_grasp_candidates


def down_rotation(yaw: float, arm: str, tilt_degrees: float = 45.) -> np.ndarray:
    y=np.array([np.cos(yaw),np.sin(yaw),0.])*(-1 if arm=='right' else 1);horizontal=np.array([-np.sin(yaw),np.cos(yaw),0.])*(1 if arm=='right' else -1)
    theta=np.deg2rad(tilt_degrees)
    x=-np.cos(theta)*np.array([0.,0.,1.])+np.sin(theta)*horizontal
    return np.column_stack((x,y,np.cross(x,y)))


def ik(model: mujoco.MjModel,current: mujoco.MjData,arm: str,position: np.ndarray,rotation: np.ndarray, retry: bool = True) -> tuple[np.ndarray,dict]:
    scratch=mujoco.MjData(model);scratch.qpos[:]=current.qpos
    js=np.array([mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_JOINT,f'follower_{arm}_joint_{j}') for j in range(6)])
    qa=model.jnt_qposadr[js];va=model.jnt_dofadr[js]
    sid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,f'follower_{arm}_ee_site')
    for iteration in range(250):
        mujoco.mj_forward(model,scratch)
        ep=position-scratch.site_xpos[sid];er=Rotation.from_matrix(rotation@scratch.site_xmat[sid].reshape(3,3).T).as_rotvec()
        if np.linalg.norm(ep)<.0005 and np.linalg.norm(er)<.005:break
        jp=np.zeros((3,model.nv));jr=np.zeros_like(jp);mujoco.mj_jacSite(model,scratch,jp,jr,sid)
        jac=np.vstack((jp[:,va],.15*jr[:,va]));error=np.r_[ep,.15*er]
        dq=jac.T@np.linalg.solve(jac@jac.T+np.eye(6)*.00005,error)
        scratch.qpos[qa]=np.clip(scratch.qpos[qa]+np.clip(dq,-.08,.08),model.jnt_range[js,0]+1e-4,model.jnt_range[js,1]-1e-4)
    if retry and not (np.linalg.norm(ep)<.002 and np.linalg.norm(er)<.02):
        for roll_seed in (-2.5,2.5,0.):
            candidate=mujoco.MjData(model);candidate.qpos[:]=current.qpos;candidate.qpos[qa[5]]=roll_seed
            solved,status=ik(model,candidate,arm,position,rotation,retry=False)
            if status['converged']:
                status['roll_seed_rad']=roll_seed;return solved,status
    return scratch.qpos[qa].copy(),{'position_error_m':float(np.linalg.norm(ep)),'rotation_error_rad':float(np.linalg.norm(er)),
        'iterations':iteration+1,'converged':bool(np.linalg.norm(ep)<.002 and np.linalg.norm(er)<.02)}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepared',type=Path,required=True);parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--grip-target',type=float,default=None,help='Optional fixed jaw target; default is object half-edge minus grip margin, capped at 35mm')
    parser.add_argument('--grip-margin-m',type=float,default=.005,help='Automatic per-object jaw target is half-edge minus this margin')
    parser.add_argument('--drop-height',type=float,default=.16)
    parser.add_argument('--hover-height-m',type=float,default=.18)
    parser.add_argument('--bin-half-size',type=float,default=None,help='Explicitly designed native simulation bin, not source reconstruction')
    parser.add_argument('--contact-timeconst',type=float,default=None)
    parser.add_argument('--object-mass',type=float,default=.005)
    parser.add_argument('--finger-friction',type=float,default=3.)
    parser.add_argument('--gripper-kp',type=float,default=1000.)
    parser.add_argument('--gripper-damping',type=float,default=50.,help='Positive magnitude; applied as negative affine velocity bias for passive damping')
    parser.add_argument('--release-withdrawal-m',type=float,default=.10)
    parser.add_argument('--release-dwell-s',type=float,default=.25)
    parser.add_argument('--arm-plan',default=None,help='One L/R arm code per object; defaults to reviewed kinematic plans for episodes 36743/36746/36747')
    parser.add_argument('--cell-plan',default=None,help='Comma-separated slot indices in target order; slots are four native-bin positions')
    parser.add_argument('--tilt-plan-deg',default=None,help='Comma-separated jaw tilt from vertical, one value per object')
    parser.add_argument('--support-clearance-m',type=float,default=None,help='Place each object at bin floor top + its rotated half-height + this clearance')
    parser.add_argument('--object-scale',type=float,default=1.)
    args=parser.parse_args()
    positive=[args.object_mass,args.gripper_kp,args.gripper_damping,args.object_scale,args.grip_margin_m,args.hover_height_m,args.drop_height]
    if args.contact_timeconst is not None:positive.append(args.contact_timeconst)
    if args.bin_half_size is not None:positive.append(args.bin_half_size)
    if args.grip_target is not None:positive.append(args.grip_target)
    if any(not np.isfinite(value) or value<=0 for value in positive):raise ValueError('Mass, stiffness, damping, geometry, and optional target parameters must be finite and positive')
    nonnegative=[args.finger_friction,args.release_withdrawal_m,args.release_dwell_s]
    if args.support_clearance_m is not None:nonnegative.append(args.support_clearance_m)
    if any(not np.isfinite(value) or value<0 for value in nonnegative):raise ValueError('Friction, release distances/times, and support clearance must be finite and nonnegative')
    if any(not np.isfinite(value) or value<0 for value in (args.release_withdrawal_m,args.release_dwell_s)):
        raise ValueError('Release distance and dwell must be finite and nonnegative')
    if args.support_clearance_m is not None and (not np.isfinite(args.support_clearance_m) or args.support_clearance_m<0):
        raise ValueError('Support clearance must be finite and nonnegative')
    if args.grip_target is not None and args.grip_target>.044:
        raise ValueError('Fixed jaw target exceeds the 44mm actuator control limit')
    if args.out.exists():raise FileExistsError(f'Experiment output already exists; choose a fresh directory: {args.out}')
    prep=json.loads((args.prepared/'preparation.json').read_text())
    if prep['scope']['episode'] not in (36743,36746,36747) or len(prep['objects'])!=4:
        raise ValueError('This pilot supports only reviewed four-object episodes 36743, 36746, and 36747')
    for obj in prep['objects']:
        half=np.asarray(obj['half_size_m'],dtype=float)
        center=np.asarray(obj['initial_center_m'],dtype=float)
        if half.shape!=(3,) or center.shape!=(3,) or not np.isfinite(half).all() or not np.isfinite(center).all() or np.any(half<=0):
            raise ValueError(f'Invalid geometry or initial pose for {obj.get("name","unknown object")}')
    reviewed_plans={36743:('RLRL',[30.,15.,45.,45.],[0,1,2,3]),36746:('RLLL',[15.,45.,15.,30.],[2,0,1,3]),36747:('RRLL',[0.,15.,15.,15.],[0,1,2,3])}
    default_arms,default_tilts,default_cells=reviewed_plans[prep['scope']['episode']]
    cell_plan=[int(x) for x in args.cell_plan.split(',')] if args.cell_plan else default_cells
    arm_plan=(args.arm_plan or default_arms).upper()
    tilt_plan=[float(x) for x in args.tilt_plan_deg.split(',')] if args.tilt_plan_deg else default_tilts
    task_object_order=prep['scope']['target_order']
    object_index={obj['name']:i for i,obj in enumerate(prep['objects'])}
    if len(cell_plan)!=len(task_object_order) or sorted(cell_plan)!=list(range(len(task_object_order))) or set(task_object_order)!=set(object_index) or len(arm_plan)!=len(task_object_order) or any(x not in 'LR' for x in arm_plan) or len(tilt_plan)!=len(task_object_order) or any(not np.isfinite(x) or x<0 or x>60 for x in tilt_plan):
        raise ValueError('Arm and tilt plans must have one valid entry per object; tilts are constrained to 0..60 degrees')
    profile={'mass_kg':args.object_mass,'contact_timeconst_s':args.contact_timeconst,'object_scale':args.object_scale,'table_friction':.2,'finger_friction':args.finger_friction,'soft_contact':False}
    if args.bin_half_size:
        profile['designed_bin_half_size_m']=args.bin_half_size
        prep['bin_inner_half_xy_m']=[args.bin_half_size-.005]*2
    model,compilation=compile_profile(args.prepared,profile,prep)
    if any(not np.isfinite(value) or value<0 for value in (args.release_withdrawal_m,args.release_dwell_s)):
        raise ValueError('Release distance and dwell must be finite and nonnegative')
    if args.support_clearance_m is not None and (not np.isfinite(args.support_clearance_m) or args.support_clearance_m<0):
        raise ValueError('Support clearance must be finite and nonnegative')
    if args.grip_target is not None and args.grip_target>.044:
        raise ValueError('Fixed jaw target exceeds the 44mm actuator control limit')
    if args.out.exists():raise FileExistsError(f'Experiment output already exists; choose a fresh directory: {args.out}')
    args.out.mkdir(parents=True,exist_ok=False)
    if args.object_scale!=1.:
        for obj in prep['objects']:
            obj['initial_center_m'][2]+=(args.object_scale-1.)*obj['half_size_m'][2]
            obj['half_size_m']=(np.array(obj['half_size_m'])*args.object_scale).tolist()
    with np.load(args.prepared/'source_references.npz') as refs:initial=refs['states'][0].copy()
    data=mujoco.MjData(model);install_robot_state(model,data,initial);mujoco.mj_forward(model,data)
    qidx,vidx,mirror,act=robot_indices(model);model.opt.timestep=1/600
    gripper_actuators=act[[6,13]]
    floor_geom=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_GEOM,'bin_floor')
    model.actuator_gainprm[gripper_actuators,0]=args.gripper_kp
    model.actuator_biasprm[gripper_actuators,1]=-args.gripper_kp
    model.actuator_biasprm[gripper_actuators,2]=-abs(args.gripper_damping)*np.sqrt(args.gripper_kp/1000.)
    if not np.all(model.actuator_biasprm[gripper_actuators,2] < 0):
        raise ValueError('Gripper affine velocity bias must be negative for passive damping')
    bodies=[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_BODY,obj['name']) for obj in prep['objects']]
    qadr=model.jnt_qposadr[model.body_jntadr[bodies]]
    object_geoms=[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_GEOM,'cube_geom' if obj['name']=='cube' else obj['name']+'_geom') for obj in prep['objects']]
    poses=[];velocities=[];controls=[];labels=[];xyz=[];bilateral=[];times=[];ik_log=[];grasp_plan_log=[];chosen_cells={};max_object_pen=0.;max_table_pen=0.
    command=initial.copy();home=initial.copy();task_number=0;phase_number=0;auto_reset_detected=False
    def step(target: np.ndarray) -> None:
        nonlocal max_object_pen,max_table_pen,auto_reset_detected
        data.ctrl[act]=np.clip(target,*model.actuator_ctrlrange[act].T)
        previous_time=float(data.time)
        mujoco.mj_step(model,data,nstep=20)
        if abs(data.time-previous_time-20*model.opt.timestep)>1e-8 or not np.isfinite(data.qpos).all():
            auto_reset_detected=True
            raise RuntimeError('Simulator reset or nonfinite state detected; reject numerical candidate')
        touches=[set() for _ in bodies]
        for contact in data.contact:
            for g,other in ((contact.geom1,contact.geom2),(contact.geom2,contact.geom1)):
                other_name=mujoco.mj_id2name(model,mujoco.mjtObj.mjOBJ_GEOM,other) or ''
                if g in object_geoms:
                    index=object_geoms.index(g);max_object_pen=max(max_object_pen,-float(contact.dist))
                    if 'gripper_' in other_name:
                        arm='left' if other_name.startswith('follower_left_') else 'right';side='left' if 'gripper_left_' in other_name else 'right';touches[index].add(arm+':'+side)
                if (mujoco.mj_id2name(model,mujoco.mjtObj.mjOBJ_GEOM,g) or '')=='tabletop' and other_name.startswith('follower_'):
                    max_table_pen=max(max_table_pen,-float(contact.dist))
        poses.append(data.qpos.copy());velocities.append(data.qvel.copy());controls.append(target.copy());times.append(data.time)
        xyz.append(np.array([data.qpos[q:q+3] for q in qadr]));labels.append([task_number,phase_number])
        bilateral.append([any({arm+':left',arm+':right'}<=s for arm in ('left','right')) for s in touches])
    def joint_move(target: np.ndarray,duration: float) -> None:
        nonlocal command
        before=command.copy();steps=max(1,round(duration*30))
        for frame in range(1,steps+1):
            t=frame/steps;s=t*t*(3-2*t);step(before+(target-before)*s)
        command=target.copy()
    def cartesian_move(arm: str,point: np.ndarray,rotation: np.ndarray,duration: float,grip: float) -> None:
        nonlocal command
        sid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,f'follower_{arm}_ee_site')
        before_p=data.site_xpos[sid].copy();before_r=data.site_xmat[sid].reshape(3,3).copy()
        rotations=Slerp([0.,1.],Rotation.from_matrix(np.array([before_r,rotation])))
        count=max(2,round(duration*5));start=0 if arm=='left' else 7
        for segment in range(1,count+1):
            t=segment/count;p=before_p+(point-before_p)*t;r=rotations(t).as_matrix()
            qs,status=ik(model,data,arm,p,r)
            if not status['converged']:raise RuntimeError(f'Cartesian IK failed: {status}')
            if phase_number in (2,3,4,6) and np.max(abs(qs-command[start:start+6]))>np.pi:
                raise RuntimeError('Discontinuous IK wrist branch while carrying')
            target=command.copy();target[start:start+6]=qs;target[start+6]=grip
            joint_move(target,duration/count)
    def move(arm: str,point: np.ndarray,rotation: np.ndarray,duration: float,grip: float,cartesian: bool=True) -> None:
        nonlocal command
        qs,status=ik(model,data,arm,point,rotation);ik_log.append({'task':task_number,'phase':phase_number,'target_position':point.tolist(),**status})
        if not status['converged']:raise RuntimeError(f'IK failed: {ik_log[-1]}')
        target=command.copy();start=0 if arm=='left' else 7;target[start:start+6]=qs;target[start+6]=grip
        if cartesian:cartesian_move(arm,point,rotation,duration,grip)
        else:joint_move(target,duration)
    try:
        for _ in range(30):step(command)
        # Bin cells leave 5mm nominal clearance for aligned 8cm objects.
        binxy=np.array(prep['bin_center_m'][:2])
        if args.bin_half_size:
            spacing=.055;cells=[[-spacing,-spacing],[-spacing,spacing],[spacing,-spacing],[spacing,spacing]]
        else:
            cells=[[-.045,-.060],[-.045,.060],[.045,-.060],[.045,.060]]
        for task_index,object_name in enumerate(task_object_order):
            i=object_index[object_name];obj=prep['objects'][i];task_number=task_index+1
            arm='left' if arm_plan[task_index]=='L' else 'right';gidx=6 if arm=='left' else 13
            grip_target=float(args.grip_target if args.grip_target is not None else min(.035,max(.005,min(obj['half_size_m'])-args.grip_margin_m)))
            center=data.qpos[qadr[i]:qadr[i]+3].copy()
            floor_top=float(data.geom_xpos[floor_geom,2]+model.geom_size[floor_geom,2])
            preferred_slot=cell_plan[task_index]
            cell_order=[preferred_slot]+[j for j in range(len(cells)) if j!=preferred_slot]
            grasp_plan=None;slot_index=None
            for candidate_slot in cell_order:
                candidate_cell=binxy+cells[candidate_slot]
                candidates=plan_grasp_candidates(model,data,arm,bodies[i],candidate_cell,hover_z=args.hover_height_m,
                    floor_top=floor_top,support_clearance=args.support_clearance_m or 0.,ik=ik,down_rotation=down_rotation,
                    preferred_tilt=tilt_plan[task_index],max_candidates=1)
                if candidates and candidates[0]['predicted_worst_penetration_m']<=.001:
                    grasp_plan=candidates[0];slot_index=candidate_slot;target_cell=candidate_cell;break
            if grasp_plan is None:raise RuntimeError(f'No kinematically feasible grasp and release plan for {obj["name"]}')
            chosen_cells[obj['name']]=slot_index
            grasp_plan_log.append({**{k:v for k,v in grasp_plan.items() if not isinstance(v,np.ndarray)},
                'planned_target_cell_m':target_cell.tolist(),'selected_object_rotation':grasp_plan['place_object_rotation'].tolist()})
            orient=grasp_plan['rotation'];selected_object_r=grasp_plan['place_object_rotation']
            phase_number=1
            if grasp_plan['approach_mode']=='joint':
                target=command.copy();start=0 if arm=='left' else 7
                target[start:start+6]=grasp_plan['approach_joints'];target[start+6]=.044
                joint_move(target,2.5)
            else:
                move(arm,grasp_plan['hover_position'],orient,2.5,.044)
            # Use measured simulation object state after approaching, never reset it.
            center=data.qpos[qadr[i]:qadr[i]+3].copy()
            move(arm,grasp_plan['grasp_position'],orient,2.,.044)
            phase_number=2;target=command.copy();target[gidx]=grip_target;joint_move(target,1.)
            for _ in range(15):step(command)
            phase_number=3
            move(arm,np.r_[data.site_xpos[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,f'follower_{arm}_ee_site')][:2],args.hover_height_m],orient,2.,grip_target)
            recent_mask=np.array(labels)[:,0]==task_number if labels else np.zeros(0,dtype=bool)
            recent_lift=bool(len(bilateral)>0 and np.any(np.array(bilateral)[recent_mask][-20:,i]))
            if data.qpos[qadr[i]+2] < center[2]+.03 or not recent_lift:
                raise RuntimeError(f'Bilateral lift verification failed for {obj["name"]}')
            def place_object_at(position: np.ndarray,duration: float) -> None:
                nonlocal selected_object_r
                # Estimate rigid relative grasp from CURRENT free-object state;
                # use it to transform desired object pose into an EE goal.
                for correction in range(1):
                    mujoco.mj_forward(model,data)
                    sid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,f'follower_{arm}_ee_site')
                    ee_r=data.site_xmat[sid].reshape(3,3);obj_r=data.xmat[bodies[i]].reshape(3,3)
                    rel_r=ee_r.T@obj_r;rel_p=ee_r.T@(data.xpos[bodies[i]]-data.site_xpos[sid])
                    # A cube may occupy any of its 24 axis-aligned rotations.
                    # Pick a reachable equivalent goal near current joints;
                    # avoid forcing a +/-pi wrist branch change while carrying.
                    start=0 if arm=='left' else 7;candidates=[]
                    for object_r in ([selected_object_r] if selected_object_r is not None else Rotation.create_group('O').as_matrix()):
                        desired_r=object_r@rel_r.T;desired_p=position-desired_r@rel_p
                        qs,check=ik(model,data,arm,desired_p,desired_r)
                        delta=qs-data.qpos[qidx[start:start+6]]
                        if check['converged'] and np.max(abs(delta))<np.pi:
                            if phase_number==3:
                                if args.support_clearance_m is None:
                                    low_center_z=args.drop_height
                                else:
                                    floor_top=float(data.geom_xpos[floor_geom,2]+model.geom_size[floor_geom,2])
                                    low_extent_z=float((abs(object_r)@np.array(obj['half_size_m']))[2])
                                    low_center_z=floor_top+low_extent_z+args.support_clearance_m
                                low_p=np.r_[target_cell,low_center_z]-desired_r@rel_p
                                low_q,low_status=ik(model,data,arm,low_p,desired_r)
                                if not low_status['converged'] or np.max(abs(low_q-qs))>=np.pi:continue
                            candidates.append((float(np.linalg.norm(delta)),qs,check,desired_p,desired_r,object_r.copy()))
                    if not candidates:raise RuntimeError('No continuous symmetry-equivalent placement IK')
                    _,qs,check,desired_p,desired_r,selected_object_r=min(candidates,key=lambda v:v[0])
                    ik_log.append({'task':task_number,'phase':phase_number,'symmetry_aware':True,**check})
                    target=command.copy();target[start:start+6]=qs;target[start+6]=grip_target
                    cartesian_move(arm,desired_p,desired_r,duration if correction==0 else .6,grip_target)
                    for _ in range(12):step(command)
            place_object_at(np.r_[target_cell,args.hover_height_m],3.)
            phase_number=4
            if args.support_clearance_m is None:
                final_drop_z=args.drop_height
            else:
                floor_top=float(data.geom_xpos[floor_geom,2]+model.geom_size[floor_geom,2])
                desired_extent_z=float((abs(selected_object_r)@np.array(obj['half_size_m']))[2])
                final_drop_z=floor_top+desired_extent_z+args.support_clearance_m
            place_object_at(np.r_[target_cell,final_drop_z],2.)
            mujoco.mj_forward(model,data)
            actual_center=data.xpos[bodies[i]].copy();actual_rotation=data.xmat[bodies[i]].reshape(3,3)
            actual_extent=abs(actual_rotation)@np.array(obj['half_size_m'])
            actual_floor_top=float(data.geom_xpos[floor_geom,2]+model.geom_size[floor_geom,2])
            support_gap=float(actual_center[2]-actual_extent[2]-actual_floor_top)
            slot_error=float(np.linalg.norm(actual_center[:2]-target_cell))
            if support_gap < -.005 or support_gap > .008 or slot_error > .010:
                raise RuntimeError(f'Pre-release placement gate failed for {obj["name"]}: support_gap={support_gap:.4f}m, slot_error={slot_error:.4f}m')
            target=command.copy();target[gidx]=.044;joint_move(target,1.5)
            phase_number=5
            for _ in range(max(1,round(args.release_dwell_s*30))):step(command)
            # Lift the open gripper vertically clear of the released object before returning home.
            phase_number=6
            sid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_SITE,f'follower_{arm}_ee_site')
            release_position=data.site_xpos[sid].copy()
            release_rotation=data.site_xmat[sid].reshape(3,3).copy()
            cartesian_move(arm,release_position+np.array([0.,0.,args.release_withdrawal_m]),release_rotation,1.5,.044)
            target=command.copy();start=0 if arm=='left' else 7;target[start:start+6]=home[start:start+6];target[start+6]=.044;joint_move(target,2.)
            for _ in range(15):step(command)
            print(json.dumps({'task':task_number,'object':obj['name'],'position':data.qpos[qadr[i]:qadr[i]+3].tolist()}),flush=True)
        for _ in range(60):step(command)
        status='completed_policy_execution'
    except RuntimeError as error:
        status='failed_numerical_stability' if auto_reset_detected else 'failed_control_or_ik';ik_log.append({'error':str(error)})
    xyz=np.array(xyz);bilateral=np.array(bilateral);labels=np.array(labels);results=[]
    for i,obj in enumerate(prep['objects']):
        b=bodies[i];center=data.qpos[qadr[i]:qadr[i]+3];half=np.array(obj['half_size_m']);extent=abs(data.xmat[b].reshape(3,3))@half
        inside=bool(np.all(abs(center[:2]-np.array(prep['bin_center_m'][:2]))+extent[:2]<=np.array(prep['bin_inner_half_xy_m'])))
        task_id=task_object_order.index(obj['name'])+1;mask=labels[:,0]==task_id;lift=xyz[:,i,2]>=obj['initial_center_m'][2]+.03;seq=mask&lift&bilateral[:,i];longest=run=0
        for value in seq:run=run+1 if value else 0;longest=max(run,longest)
        results.append({'name':obj['name'],'inside_bin_xy':inside,'lift_bilateral_max_run':longest,'max_center_rise_m':float(xyz[:,i,2].max()-obj['initial_center_m'][2]),'final_center_m':center.tolist()})
    np.savez_compressed(args.out/'states.npz',qpos=np.array(poses),qvel=np.array(velocities),executed_references=np.array(controls),simulation_times_s=np.array(times),object_xyz=xyz,task_and_phase=labels,bilateral=bilateral)
    mujoco.mj_saveModel(model,str(args.out/'model.mjb'),None)
    report={'schema_version':'fineart_complete_object_adaptation_v01','status':status,'source_episode':prep['scope']['episode'],
        'control_provenance':'new IK object-centric simulation policy; original joint trajectory NOT replayed',
        'source_reference_arrays_modified':False,'executed_robot_references_changed':True,'objects_bound_or_reset':auto_reset_detected,
        'simulator_auto_reset_detected':auto_reset_detected,'objects_reset_by_policy':False,
        'strict_real_replay_validated':False,'real_counterfactual_validated':False,'source_role':'task ordering and approximate object inventory only',
        'objects':results,'all_objects_pickup_and_inside_proxy':bool(all(o['inside_bin_xy'] and o['lift_bilateral_max_run']>=3 for o in results)),
        'max_object_penetration_m_sampled':max_object_pen,'max_robot_table_penetration_m_sampled':max_table_pen,
        'simulated_duration_s':float(data.time),'ik_log':ik_log,'kinematic_grasp_plan':grasp_plan_log,'grip_target_m':args.grip_target,'drop_height_m':args.drop_height,'hover_height_m':args.hover_height_m,'designed_bin_half_size_m':args.bin_half_size,
        'scene_geometry_matches_source':False,'designed_object_mass_kg':args.object_mass,'designed_object_scale':args.object_scale,
        'designed_contact_timeconst_s':args.contact_timeconst,
        'finger_friction':args.finger_friction,'gripper_kp_N_m':args.gripper_kp,
        'gripper_affine_velocity_bias_applied':float(model.actuator_biasprm[gripper_actuators[0],2]),
        'gripper_damping_magnitude':args.gripper_damping,'release_withdrawal_m':args.release_withdrawal_m,'release_dwell_s':args.release_dwell_s,
        'task_object_order':task_object_order,'cell_plan':cell_plan,'chosen_bin_cells_by_object':chosen_cells,'grip_margin_m':args.grip_margin_m,'grip_targets_by_object':{name:float(min(args.grip_target if args.grip_target is not None else .035,max(.005,min(prep['objects'][object_index[name]]['half_size_m'])-args.grip_margin_m))) for name in task_object_order},'arm_plan':arm_plan,'jaw_tilt_plan_deg':tilt_plan,'support_clearance_m':args.support_clearance_m,
        'preparation_json_sha256':sha256(args.prepared/'preparation.json'),'source_references_sha256':sha256(args.prepared/'source_references.npz'),
        'kinematic_planner_sha256':sha256(Path(__file__).with_name('fineart_grasp_planner.py')),
        'runner_arguments':{key:(str(value) if isinstance(value,Path) else value) for key,value in vars(args).items()},'command_line':sys.argv.copy(),
        'runtime_environment':{key:os.environ.get(key) for key in ('MUJOCO_GL','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS')},
        'prepared_directory':str(args.prepared.resolve()),'compilation':compilation,'code_sha256':sha256(Path(__file__)),'model_sha256':sha256(args.out/'model.mjb'),'training_run':False}
    shutil.copyfile(Path(__file__),args.out/'policy_snapshot.py')
    shutil.copyfile(Path(__file__).with_name('fineart_grasp_planner.py'),args.out/'planner_snapshot.py')
    (args.out/'audit.json').write_text(json.dumps(report,indent=2)+'\n')
    (args.out/'run_manifest.json').write_text(json.dumps({key:report[key] for key in ('source_episode','prepared_directory','preparation_json_sha256','source_references_sha256','code_sha256','kinematic_planner_sha256','runner_arguments','command_line','runtime_environment')},indent=2)+'\n')
    print(json.dumps({'status':status,'source_episode':prep['scope']['episode'],'objects':results,'all_objects_pickup_and_inside_proxy':report['all_objects_pickup_and_inside_proxy'],'max_object_penetration_m_sampled':max_object_pen,'simulator_auto_reset_detected':auto_reset_detected},separators=(',',':')),flush=True)


if __name__=='__main__':main()
