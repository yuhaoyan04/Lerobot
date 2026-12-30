#!/usr/bin/env python3
"""Joint large-object/table/camera fit; wrist constraints anchor robot-relative scale."""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image,ImageDraw
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation

from fit_fineart_large_object_geometry import instance_pixels,project
from replay_fineart_episode import urdf_fk_frames,state_to_urdf_values,sha256
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'data'))
from read_fineart_segment import episode_arrays


def rounded_points(x: np.ndarray, table_z: float) -> np.ndarray:
    cx,cy,yaw,half=x;radius=half*.25;core=half-radius
    vertices=np.array(list(itertools.product((-core,core),repeat=3)))
    directions=np.array([v for v in itertools.product((-1.,0.,1.),repeat=3) if v!=(0.,0.,0.)])
    directions/=np.linalg.norm(directions,axis=1)[:,None]
    points=(vertices[:,None]+radius*directions[None]).reshape(-1,3)
    c,s=np.cos(yaw),np.sin(yaw);points[:,:2]=points[:,:2]@np.array([[c,s],[-s,c]])
    return points+[cx,cy,table_z+half]


def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('geometry-root','scene','constraints','episode-manifest','image-dir','out'):p.add_argument('--'+name,type=Path,required=True)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    constraints=json.loads(args.constraints.read_text());scene=json.loads(args.scene.read_text());meta=json.loads(args.episode_manifest.read_text())
    q=episode_arrays(meta['source_parquet'],constraints['episode'])['state'][constraints['frame']]
    camera_info=json.loads((args.geometry_root/'cameras/intrinsics.json').read_text())['cameras']
    mapping=json.loads((args.geometry_root/'joint_mapping.json').read_text())
    frames=urdf_fk_frames(args.geometry_root/'trossen_dual_arm_SA.urdf',state_to_urdf_values(q,mapping))
    cameras=list(camera_info);nominal={c:frames[camera_info[c]['urdf_frame']] for c in cameras}
    rgb={c:np.array(Image.open(args.image_dir/f'initial_{constraints["episode"]}_{c}.png').convert('RGB')) for c in cameras}
    names=[o['name'] for o in scene['objects']];observations=[]
    directions=np.column_stack((np.cos(np.arange(32)*2*np.pi/32),np.sin(np.arange(32)*2*np.pi/32)))
    for i,name in enumerate(names):
        for camera,seed in constraints['instances'][name].items():
            pixels=instance_pixels(rgb[camera],seed,80000,minimum_saturation=.18,seed_distance=30.)
            observations.append({'object':i,'camera':camera,'support':np.max(pixels@directions.T,axis=0),'pixels':pixels})
    # First fit keeps all cameras nominal; second permits bounded camera correction.
    initial=np.array([.02]+[value for o in scene['objects'] for value in [*o['initial_center_m_mjcf'][:2],o['yaw_rad'],o['half_size_xyz_m'][0]]]+[0.]*24)
    lower=np.array([-.02]+[-1.,-1.,-10.,.02]*4+[-.08]*12+[-.12]*12)
    upper=np.array([.12]+[1.,1.,10.,.07]*4+[.08]*12+[.12]*12)
    def camera_pose(x: np.ndarray,camera: str,correct: bool) -> np.ndarray:
        pose=nominal[camera].copy()
        if correct:
            index=cameras.index(camera);offset=x[17+index*6:17+(index+1)*6]
            pose[:3,:3]=pose[:3,:3]@Rotation.from_rotvec(offset[:3]).as_matrix()
            pose[:3,3]+=offset[3:]
        return pose
    def residual(x: np.ndarray,correct: bool) -> np.ndarray:
        parts=[]
        for obs in observations:
            i=obs['object'];cam=obs['camera'];points=rounded_points(x[1+i*4:5+i*4],x[0])
            projected=project(points,camera_info[cam],camera_pose(x,cam,correct))
            # Normalize roughly by projected object extent so low closeups do not dominate.
            scale=max(1.,float(np.ptp(obs['support']))/100.)
            parts.extend((np.max(projected@directions.T,axis=0)-obs['support'])/scale)
        if correct:
            for index,camera in enumerate(cameras):
                offset=x[17+index*6:17+(index+1)*6]
                angular=.025 if 'wrist' in camera else .04;translation=.012 if 'wrist' in camera else .03
                parts.extend(offset[:3]/angular);parts.extend(offset[3:]/translation)
        else:parts.extend(x[17:]/.00001)
        return np.array(parts)
    first=least_squares(lambda x:residual(x,False),initial,bounds=(lower,upper),loss='soft_l1',f_scale=2.,max_nfev=200)
    second=least_squares(lambda x:residual(x,True),first.x,bounds=(lower,upper),loss='soft_l1',f_scale=2.,max_nfev=500)
    result=second.x;updated=[];errors=[]
    for index,obj in enumerate(scene['objects']):
        x,y,yaw,h=result[1+index*4:5+index*4]
        updated.append({**obj,'initial_center_m_mjcf':[float(x),float(y),float(result[0]+h)],
            'half_size_xyz_m':[float(h)]*3,'yaw_rad':float(yaw),'corner_rounding_ratio':.25})
    overlays={c:Image.fromarray(rgb[c]) for c in cameras}
    for obs in observations:
        cam=obs['camera'];i=obs['object'];projected=project(rounded_points(result[1+i*4:5+i*4],result[0]),camera_info[cam],camera_pose(result,cam,True))
        error=np.max(projected@directions.T,axis=0)-obs['support'];errors.append({'object':names[i],'camera':cam,'support_rmse_px':float(np.sqrt(np.mean(error**2)))})
        draw=ImageDraw.Draw(overlays[cam]);observed=obs['pixels'][ConvexHull(obs['pixels']).vertices];hull=projected[ConvexHull(projected).vertices]
        draw.line([tuple(v) for v in observed]+[tuple(observed[0])],fill='yellow',width=1)
        draw.line([tuple(v) for v in hull]+[tuple(hull[0])],fill='cyan',width=1)
    for cam,image in overlays.items():image.save(args.out/f'{cam}_overlay.jpg',quality=95)
    output={**scene,'schema_version':'fineart_multiview_large_object_geometry_v04','epistemic_status':'offline_multiview_geometry_estimate_not_measured_physics',
        'table_height_m_mjcf':float(result[0]),'objects':updated,
        'multiview_fit':{'fixed_camera_table_height_m':float(first.x[0]),'corrected_table_height_m':float(result[0]),
            'camera_parameters':{c:result[17+i*6:17+(i+1)*6].tolist() for i,c in enumerate(cameras)},
            'camera_T_world_optical_fineart':{c:camera_pose(result,c,True).tolist() for c in cameras},'per_view_errors':errors,
            'constraints_sha256':sha256(args.constraints),'code_sha256':sha256(Path(__file__)),'surface_shape':'rounded cube, radius=0.25*half-size'}}
    (args.out/'scene.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'nominal_table_z':float(first.x[0]),'table_z':float(result[0]),'objects':[{k:o[k] for k in ('name','initial_center_m_mjcf','half_size_xyz_m')} for o in updated],'errors':errors},indent=2),flush=True)


if __name__=='__main__':main()
