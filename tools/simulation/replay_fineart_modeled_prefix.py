#!/usr/bin/env python3
"""Continuous replay of a supported-object prefix; no object resets or bindings."""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import itertools
import json
from pathlib import Path
import xml.etree.ElementTree as ET

import mujoco
import numpy as np

from replay_fineart_episode import (build_model, pixel_on_plane_mjcf,
    WORLD_SHIFT_MJCF_TO_FINEART, install_robot_state, sha256)


def calibrated_plane_point(pixel: list[int], camera: np.ndarray, intrinsic: dict, height: float) -> np.ndarray:
    xd=(pixel[0]-intrinsic['cx'])/intrinsic['fx'];yd=(pixel[1]-intrinsic['cy'])/intrinsic['fy'];x,y=xd,yd
    k1,k2,p1,p2,k3=intrinsic['D']
    for _ in range(8):
        r2=x*x+y*y;radial=1+k1*r2+k2*r2*r2+k3*r2*r2*r2
        x,y=(xd-2*p1*x*y-p2*(r2+2*x*x))/radial,(yd-p1*(r2+2*y*y)-2*p2*x*y)/radial
    ray=camera[:3,:3]@np.array([x,y,1.]);plane=height+WORLD_SHIFT_MJCF_TO_FINEART[2]
    return camera[:3,3]+(plane-camera[2,3])/ray[2]*ray-WORLD_SHIFT_MJCF_TO_FINEART


def prepare(scene_config: Path, scope: dict, old_manifest: Path, geometry: Path, assets: Path, out: Path) -> None:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'data'))
    from read_fineart_segment import episode_arrays
    config = json.loads(scene_config.read_text()); metadata = json.loads(old_manifest.read_text())
    if config.get('geometry_gate',{}).get('status')=='rejected':
        raise ValueError('Geometry evidence failed; do not replay a rejected fit as a reconstructed scene')
    table_z=float(config.get('table_height_m_mjcf',.02))
    arrays = episode_arrays(metadata['source_parquet'], scope['episode'])
    a, b = scope['source_start_frame'], scope['source_end_observation']
    state = arrays['state'][a]; mapping = json.loads((geometry/'joint_mapping.json').read_text())
    out.mkdir(parents=True, exist_ok=True)
    scene, estimate = build_model(assets/'stationary_ai/scene_stationary_ai_pick_place.xml',assets,geometry,
        out/'model/robot.xml',tuple(config['objects'][0]['pixel']),tuple(config['bin_pixel']),
        state,.04,.09,mapping)
    tree = ET.parse(scene); root = tree.getroot(); world = root.find('worldbody')
    robot_tree=ET.parse(out/'model/robot.xml')
    for geom in robot_tree.getroot().iter('geom'):
        if geom.get('name')=='tabletop' or geom.get('material')=='maple':
            pos=np.fromstring(geom.get('pos','0 0 0'),sep=' ');pos[2]+=table_z-.02
            geom.set('pos',' '.join(map(str,pos)))
    robot_tree.write(out/'model/robot.xml',encoding='utf-8',xml_declaration=True)
    object_details = []
    for index, obj in enumerate(config['objects']):
        if index == 0:
            body = next(body for body in root.iter('body') if body.get('name') == 'cube')
        else:
            body = ET.SubElement(world,'body',{'name':obj['name']});ET.SubElement(body,'freejoint')
            ET.SubElement(body,'geom',{'name':obj['name']+'_geom','type':'box'})
        center = obj['initial_center_m_mjcf']; half = obj['half_size_xyz_m']; yaw = obj['yaw_rad']
        body.set('pos',' '.join(map(str,center)));body.set('quat',f'{np.cos(yaw/2)} 0 0 {np.sin(yaw/2)}')
        geom = body.find('geom');geom.set('size',' '.join(map(str,half)));geom.set('rgba',' '.join(map(str,obj['rgba'])))
        geom.set('mass','.02');geom.set('friction','.4 .005 .0001')
        if obj.get('corner_rounding_ratio'):
            from fit_fineart_multiview_geometry import rounded_points
            vertices=rounded_points(np.array([0.,0.,0.,half[0]]),-half[0]);meshname='rounded_'+obj['name']
            ET.SubElement(root.find('asset'),'mesh',{'name':meshname,'vertex':' '.join(map(str,vertices.reshape(-1)))})
            geom.set('type','mesh');geom.set('mesh',meshname);geom.attrib.pop('size',None)
        object_details.append({'name':obj['name'],'initial_center_m':center,'half_size_m':half,'yaw_rad':yaw})
    # Supported table + rim polygon hypothesis; preserve individual dimensions.
    corners = np.array([pixel_on_plane_mjcf(tuple(p),state,geometry,mapping,
        table_z+scope['bin_rim_height_m']+WORLD_SHIFT_MJCF_TO_FINEART[2]) for p in scope['bin_rim_pixels']])
    corrected_high=config.get('multiview_fit',{}).get('camera_T_world_optical_fineart',{}).get('cam_high')
    if corrected_high:
        camera=np.array(corrected_high);intrinsic=json.loads((geometry/'cameras/intrinsics.json').read_text())['cameras']['cam_high']
        corners=np.array([calibrated_plane_point(p,camera,intrinsic,table_z+scope['bin_rim_height_m']) for p in scope['bin_rim_pixels']])
    center = corners.mean(axis=0); half_xy = np.ptp(corners[:,:2],axis=0)/2
    bin_body = next(body for body in root.iter('body') if body.get('name') == 'green_bin_reconstructed')
    bin_body.set('pos',f'{center[0]} {center[1]} {table_z}');wall=.004; wall_h=scope['bin_rim_height_m']/2
    for geom in bin_body.findall('geom'):
        name=geom.get('name')
        if name=='bin_floor':geom.set('size',f'{half_xy[0]} {half_xy[1]} .002');geom.set('pos','0 0 .002')
        elif name.endswith(('xp','xn')):
            sign=1 if name.endswith('xp') else -1
            geom.set('size',f'{wall} {half_xy[1]} {wall_h}');geom.set('pos',f'{sign*half_xy[0]} 0 {wall_h+.004}')
        elif name.endswith(('yp','yn')):
            sign=1 if name.endswith('yp') else -1
            geom.set('size',f'{half_xy[0]} {wall} {wall_h}');geom.set('pos',f'0 {sign*half_xy[1]} {wall_h+.004}')
    tree.write(scene,encoding='utf-8',xml_declaration=True)
    model=mujoco.MjModel.from_xml_path(str(scene))
    if corrected_high:
        initial=mujoco.MjData(model);install_robot_state(model,initial,state);mujoco.mj_forward(model,initial)
        cid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_CAMERA,'cam_high');parent=model.cam_bodyid[cid]
        rotation=initial.xmat[parent].reshape(3,3)
        model.cam_pos[cid]=rotation.T@(camera[:3,3]-WORLD_SHIFT_MJCF_TO_FINEART-initial.xpos[parent])
        axes=rotation.T@camera[:3,:3]@np.diag([1.,-1.,-1.]);quat=np.empty(4)
        mujoco.mju_mat2Quat(quat,axes.reshape(-1));model.cam_quat[cid]=quat
    mujoco.mj_saveModel(model,str(out/'model/prefix.mjb'),None)
    np.savez_compressed(out/'source_references.npz',states=arrays['state'][a:b+1],actions=arrays['action'][a:b],times=arrays['timestamp'][a:b+1])
    preparation={'schema_version':'fineart_supported_prefix_preparation_v04','scope':scope,'objects':object_details,
        'bin_center_m':[float(center[0]),float(center[1]),table_z], 'bin_inner_half_xy_m':(half_xy-wall).tolist(),
        'table_height_m_mjcf':table_z,'object_geometry':'rounded_convex_mesh' if config['objects'][0].get('corner_rounding_ratio') else 'box',
        'source_manifest':str(old_manifest.resolve()),'source_parquet':metadata['source_parquet'],
        'source_camera_refs':metadata['source_videos'],'scene_config':str(scene_config.resolve()),
        'source_files_modified':False,'small_objects_reconstructed':False,'object_resets_during_rollout':False,
        'source_clip_duration_s':float(arrays['timestamp'][b]-arrays['timestamp'][a]),
        'initial_geometry_status':'source_initial_rgb_silhouette_and_nominal_camera_estimate',
        'model_sha256':sha256(out/'model/prefix.mjb'),'code_sha256':sha256(Path(__file__)),'training_run':False}
    (out/'preparation.json').write_text(json.dumps(preparation,indent=2)+'\n')


def robot_indices(model: mujoco.MjModel) -> tuple[np.ndarray,np.ndarray,np.ndarray,np.ndarray]:
    joints=[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_JOINT,
        f'follower_{arm}_joint_{j}' if j<6 else f'follower_{arm}_right_carriage_joint') for arm in ('left','right') for j in range(7)]
    mirrors=[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_JOINT,f'follower_{arm}_left_carriage_joint') for arm in ('left','right')]
    act=np.array([mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_ACTUATOR,
        f'follower_{arm}_joint_{j}' if j<6 else f'follower_{arm}_gripper') for arm in ('left','right') for j in range(7)])
    return model.jnt_qposadr[joints],model.jnt_dofadr[joints],model.jnt_qposadr[mirrors],act


def run_trial(request: tuple[str,dict,bool]) -> dict:
    folder,profile,save=request;directory=Path(folder);prep=json.loads((directory/'preparation.json').read_text())
    with np.load(directory/'source_references.npz') as arrays:
        states,actions,times=[arrays[k].copy() for k in ('states','actions','times')]
    from fineart_reference_adapter import adapt_gripper_references
    states, actions, reference_adapter = adapt_gripper_references(states, actions, profile)
    compilation_audit = {}
    if profile.get('compile_geometry', False):
        from compile_fineart_profile import compile_profile
        model, compilation_audit = compile_profile(directory, profile, prep)
    else:
        if any(profile.get(key, 0.) for key in ('table_offset_m', 'inward_pad_shift_m')) or profile.get('object_scale', 1.) != 1.:
            raise ValueError('Geometry changes require compile_geometry=true; mj_setConst leaves stale bounds in 3.3.7')
        model=mujoco.MjModel.from_binary_path(str(directory/'model/prefix.mjb'))
    qidx,vidx,midx,act=robot_indices(model);mirror_v=[model.jnt_dofadr[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_JOINT,f'follower_{arm}_left_carriage_joint')] for arm in ('left','right')]
    object_names=[o['name'] for o in prep['objects']]
    bodies=np.array([mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_BODY,name) for name in object_names])
    qadr=model.jnt_qposadr[model.body_jntadr[bodies]];vadr=model.jnt_dofadr[model.body_jntadr[bodies]]
    geom_objects=[mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_GEOM,'cube_geom' if name=='cube' else name+'_geom') for name in object_names]
    object_scale=profile.get('object_scale',1.)
    if object_scale!=1. and not profile.get('compile_geometry'):
        if prep.get('object_geometry')=='rounded_convex_mesh':raise ValueError('Mesh scale probe requires regenerating the mesh')
        for i,(geom,q) in enumerate(zip(geom_objects,qadr)):
            model.geom_size[geom]*=object_scale
            model.qpos0[q+2]+=(object_scale-1)*prep['objects'][i]['half_size_m'][2]
    table_offset=profile.get('table_offset_m',0.)
    if table_offset and not profile.get('compile_geometry'):
        table=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_GEOM,'tabletop')
        model.geom_pos[table,2]+=table_offset
        bin_body=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_BODY,'green_bin_reconstructed')
        model.body_pos[bin_body,2]+=table_offset
        for q in qadr:model.qpos0[q+2]+=table_offset
    for body in bodies:
        ratio=profile['mass_kg']/model.body_mass[body];model.body_mass[body]=profile['mass_kg'];model.body_inertia[body]*=ratio
    pads=[]
    for geom in range(model.ngeom):
        name=mujoco.mj_id2name(model,mujoco.mjtObj.mjOBJ_GEOM,geom) or ''
        if geom in geom_objects or name=='tabletop':model.geom_friction[geom,0]=profile['table_friction']
        if 'gripper_' in name and ('pad' in name or 'tip' in name):
            pads.append(geom);model.geom_friction[geom,0]=profile['finger_friction'];model.geom_condim[geom]=4
            if 'inward_pad_shift_m' in profile and not profile.get('compile_geometry'):
                # Shared, explicit collision-geometry hypothesis, never per-object.
                model.geom_pos[geom,1]+=profile['inward_pad_shift_m']*(1 if 'right_' in name.split('gripper_')[1] else -1)
        if geom in geom_objects or geom in pads:
            if profile.get('soft_contact'):
                model.geom_solimp[geom,:]=[.5,.95,.01,.5,2.]
                model.geom_solref[geom,:]=[.02,1.]
    if profile['controller']=='feedforward_fast':
        model.actuator_gainprm[act[[6,13]],0]=10000.;model.actuator_biasprm[act[[6,13]],1]=-10000.;model.actuator_biasprm[act[[6,13]],2]=-120.
    mujoco.mj_setConst(model,mujoco.MjData(model));data=mujoco.MjData(model)
    install_robot_state(model,data,states[0]);mujoco.mj_forward(model,data)
    kp=model.actuator_gainprm[act,0];kv=-model.actuator_biasprm[act,2]
    xyz=[];inside=[];bilateral=[];finger_touch=[];normal_forces=[];qposes=[];qvels=[];errors=[];max_penetration=0.;max_speed=0.
    if save:qposes.append(data.qpos.copy());qvels.append(data.qvel.copy())
    bin_xy=np.array(prep['bin_center_m'][:2]);inner=np.array(prep['bin_inner_half_xy_m'])
    object_lookup={g:i for i,g in enumerate(geom_objects)}
    for frame in range(len(times)-1):
        dt=float(times[frame+1]-times[frame]);substeps=int(profile.get('substeps',20));model.opt.timestep=dt/substeps
        previous_clock=float(data.time)
        target=actions[frame]
        data.ctrl[act]=np.clip(target if profile['controller']=='hold' else
            (states[frame]+target)/2+(kv/kp)*(target-states[frame])/dt,*model.actuator_ctrlrange[act].T)
        if profile['controller']=='prescribed':
            velocity=(target-states[frame])/dt
            for substep in range(substeps):
                reference=states[frame]+(target-states[frame])*(substep/substeps)
                data.qpos[qidx]=reference;data.qpos[midx]=reference[[6,13]]
                data.qvel[vidx]=velocity;data.qvel[mirror_v]=velocity[[6,13]]
                mujoco.mj_step(model,data)
            data.qpos[qidx]=target;data.qpos[midx]=target[[6,13]]
            mujoco.mj_forward(model,data)
        else:mujoco.mj_step(model,data,nstep=substeps)
        if abs(float(data.time)-previous_clock-dt)>1e-8 or not np.isfinite(data.qpos).all():
            raise RuntimeError(f'Numerical instability/reset in profile {profile["id"]}, source frame {frame}; no valid replay label')
        pos=np.array([data.qpos[q:q+3].copy() for q in qadr]);xyz.append(pos)
        ok=[]
        for i,(body,q,v) in enumerate(zip(bodies,qadr,vadr)):
            half=np.array(prep['objects'][i]['half_size_m'])*object_scale;extent=np.abs(data.xmat[body].reshape(3,3))@half
            ok.append(bool(np.all(abs(pos[i,:2]-bin_xy)+extent[:2]<=inner) and pos[i,2]-extent[2]>=prep.get('table_height_m_mjcf',.02)+.003+table_offset and np.linalg.norm(data.qvel[v:v+3])<.03))
            max_speed=max(max_speed,float(np.linalg.norm(data.qvel[v:v+3])))
        touched=[set() for _ in bodies]; normal_force=np.zeros(len(bodies))
        for contact_index, contact in enumerate(data.contact):
            for source_geom,other in ((contact.geom1,contact.geom2),(contact.geom2,contact.geom1)):
                if source_geom in object_lookup:
                    name=mujoco.mj_id2name(model,mujoco.mjtObj.mjOBJ_GEOM,other) or ''
                    if 'gripper_' in name:
                        arm='left' if name.startswith('follower_left_') else 'right'
                        side='left' if 'gripper_left_' in name else 'right'
                        touched[object_lookup[source_geom]].add(arm+':'+side)
                        force=np.zeros(6);mujoco.mj_contactForce(model,data,contact_index,force)
                        normal_force[object_lookup[source_geom]]+=max(0.,float(force[0]))
                    max_penetration=max(max_penetration,float(-contact.dist))
        finger_touch.append([bool(t) for t in touched]);normal_forces.append(normal_force)
        inside.append(ok);bilateral.append([any({arm+':left',arm+':right'}<=s for arm in ('left','right')) for s in touched]);errors.append(data.qpos[qidx]-states[frame+1])
        if save:qposes.append(data.qpos.copy());qvels.append(data.qvel.copy())
    xyz=np.array(xyz);inside=np.array(inside);bilateral=np.array(bilateral);errors=np.array(errors);finger_touch=np.array(finger_touch);normal_forces=np.array(normal_forces)
    stable=np.all(inside[-min(len(inside),max(3,round(.2/np.median(np.diff(times))))):],axis=0)
    results=[]
    for i,obj in enumerate(prep['objects']):
        goal=prep['scope']['goal_frames'][prep['scope']['target_order'].index(obj['name'])]
        mask=(np.arange(len(xyz))+1+prep['scope']['source_start_frame']>=goal[0]) & (np.arange(len(xyz))+1+prep['scope']['source_start_frame']<=min(goal[1]+60,prep['scope']['source_end_observation']))
        initial_z=obj['initial_center_m'][2]+(object_scale-1)*obj['half_size_m'][2]+table_offset
        lift=xyz[:,i,2] >= initial_z+.03
        contact_lift=lift & bilateral[:,i] & mask;longest=run=0
        for value in contact_lift:run=run+1 if value else 0;longest=max(run,longest)
        results.append({'name':obj['name'],'stable_inside_bin':bool(stable[i]),'max_center_rise_m':float(xyz[:,i,2].max()-initial_z),
            'any_finger_contact_frames_in_goal':int(finger_touch[mask,i].sum()),
            'bilateral_contact_frames_in_goal':int(bilateral[mask,i].sum()),
            'max_finger_normal_force_in_goal_N':float(normal_forces[mask,i].max()),
            'bilateral_lift_run_frames':longest,'pickup_proxy':bool(longest>=3),'final_center_m':xyz[-1,i].tolist()})
    report={'profile':profile,'source_episode':prep['scope']['episode'],'compilation_audit':compilation_audit,'objects':results,
        'all_objects_placed_proxy':bool(stable.all()),'objects_placed':int(stable.sum()),
        'all_objects_pickup_and_place_proxy':bool(stable.all() and all(o['pickup_proxy'] for o in results)),
        'max_object_speed_m_s':max_speed,'max_object_contact_penetration_m':max_penetration,
        'joint_tracking_arm_p95_rad':float(np.quantile(abs(errors[:,[0,1,2,3,4,5,7,8,9,10,11,12]]),.95)),
        'robot_motion_status':'prescribed recorded references; measurement provenance and robot reaction unvalidated' if profile['controller']=='prescribed' else 'dynamic reconstructed position controller',
        'source_position_references_changed':reference_adapter['decoded_gripper_references_changed'],
        'reference_adapter':reference_adapter,'objects_bound_or_reset':False,'real_object_trajectory_error':'not_measured',
        'strict_real_replay_validated':False,'execution_code_sha256':sha256(Path(__file__)),
        'reference_arrays_sha256':sha256(directory/'source_references.npz'),
        'base_model_sha256':sha256(directory/'model/prefix.mjb'),
        'source_duration_s':float(times[-1]-times[0]),'simulation_duration_s':float(data.time)}
    if save:
        mujoco.mj_saveModel(model,str(directory/f'{profile["id"]}_model.mjb'),None)
        np.savez_compressed(directory/f'{profile["id"]}_states.npz',qpos=np.array(qposes),qvel=np.array(qvels),source_timestamps_s=times,object_xyz=xyz,finger_contact=finger_touch,bilateral_contact=bilateral,finger_normal_force_N=normal_forces)
        (directory/f'{profile["id"]}_audit.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='mode',required=True)
    p=sub.add_parser('prepare')
    for name in ('scene-config','scope-config','episode-manifest','geometry-root','assets-root','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--episode',type=int,required=True)
    r=sub.add_parser('run');r.add_argument('--prepared',type=Path,required=True);r.add_argument('--profiles',type=Path,required=True)
    r.add_argument('--workers',type=int,default=4);r.add_argument('--save',action='store_true')
    r.add_argument('--compile-geometry',action='store_true',help='Compile each geometry profile from its original XML; required for size/local-pose changes')
    args=parser.parse_args()
    if args.mode=='prepare':
        scope=next(s for s in json.loads(args.scope_config.read_text())['episodes'] if s['episode']==args.episode)
        prepare(args.scene_config,scope,args.episode_manifest,args.geometry_root,args.assets_root,args.out)
    else:
        profiles=json.loads(args.profiles.read_text())['profiles']
        if args.compile_geometry:profiles=[{**p,'compile_geometry':True} for p in profiles]
        requests=[(str(args.prepared.resolve()),p,args.save) for p in profiles]
        results=[]
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            for result in executor.map(run_trial,requests):
                results.append(result);print(json.dumps({'id':result['profile']['id'],'placed':result['objects_placed'],
                    'all_pickup_place':result['all_objects_pickup_and_place_proxy'],'penetration_m':result['max_object_contact_penetration_m']}),flush=True)
        (args.prepared/(args.profiles.stem+'_results.json')).write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':main()
