#!/usr/bin/env python3
"""Fit visible large-cube silhouettes under nominal calibrated-camera priors.

This estimates geometry, not measured object ground truth or contact validity.
Small objects are deliberately excluded by the supplied instance inventory.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw
from matplotlib.colors import rgb_to_hsv
from scipy.ndimage import label, binary_fill_holes
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull

from replay_fineart_episode import (WORLD_SHIFT_MJCF_TO_FINEART, urdf_fk_frames,
    state_to_urdf_values, pixel_on_plane_mjcf, sha256)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'data'))
from read_fineart_segment import episode_arrays


def camera_geometry(root: Path, state: np.ndarray) -> tuple[dict, np.ndarray]:
    intrinsic = json.loads((root / 'cameras/intrinsics.json').read_text())['cameras']['cam_high']
    mapping = json.loads((root / 'joint_mapping.json').read_text())
    frames = urdf_fk_frames(root / 'trossen_dual_arm_SA.urdf', state_to_urdf_values(state, mapping))
    return intrinsic, frames[intrinsic['urdf_frame']]


def cube_corners(parameters: np.ndarray) -> np.ndarray:
    x, y, yaw, half = parameters
    points = np.array(list(itertools.product((-half, half), (-half, half), (0., 2 * half))))
    c, s = np.cos(yaw), np.sin(yaw)
    points[:, :2] = points[:, :2] @ np.array([[c, s], [-s, c]])
    points += np.array([x, y, .02])
    return points


def project(points: np.ndarray, intrinsic: dict, camera: np.ndarray) -> np.ndarray:
    pc = (points + WORLD_SHIFT_MJCF_TO_FINEART - camera[:3, 3]) @ camera[:3, :3]
    if np.any(pc[:, 2] <= 0):
        raise ValueError('Geometry behind camera')
    x, y = (pc[:, :2] / pc[:, 2, None]).T
    k1, k2, p1, p2, k3 = intrinsic['D']; r2 = x*x + y*y
    radial = 1 + k1*r2 + k2*r2*r2 + k3*r2*r2*r2
    xd = x*radial + 2*p1*x*y + p2*(r2+2*x*x)
    yd = y*radial + p1*(r2+2*y*y) + 2*p2*x*y
    return np.column_stack((intrinsic['fx']*xd+intrinsic['cx'], intrinsic['fy']*yd+intrinsic['cy']))


def instance_pixels(rgb: np.ndarray, seed: list[int], maximum_pixels: int = 5000,
                    minimum_saturation: float = .30, seed_distance: float = 12.) -> np.ndarray:
    hsv = rgb_to_hsv(rgb / 255.)
    x, y = seed
    patch = hsv[max(0,y-5):y+6,max(0,x-5):x+6]
    coloured = patch[(patch[:, :, 1] > .20) & (patch[:, :, 2] > .30)]
    if not len(coloured):
        patch=hsv[max(0,y-20):y+21,max(0,x-20):x+21]
        coloured=patch[(patch[:,:,1]>.20)&(patch[:,:,2]>.30)]
    if not len(coloured): raise ValueError('Instance seed not near coloured object')
    # Median hue on the unit circle handles the wraparound of red objects.
    angle = np.angle(np.mean(np.exp(coloured[:, 0] * (2j*np.pi)))) / (2*np.pi) % 1
    delta = np.abs((hsv[:, :, 0] - angle + .5) % 1 - .5)
    # Wood can share the orange hue; use the instance's saturation to reject it.
    saturation_min = max(minimum_saturation, float(np.median(coloured[:, 1])) * .75)
    mask = (delta < .065) & (hsv[:, :, 1] > saturation_min) & (hsv[:, :, 2] > .28)
    components, number = label(mask); choices = []
    for index in range(1, number+1):
        yy, xx = np.where(components == index)
        if not 70 <= len(xx) <= maximum_pixels: continue
        distance = float(np.min((xx-x)**2+(yy-y)**2))
        choices.append((distance, index))
    if not choices or min(choices)[0] > seed_distance**2: raise ValueError('No reliable large object component')
    selected = binary_fill_holes(components == min(choices)[1])
    yy, xx = np.where(selected)
    return np.column_stack((xx, yy)).astype(float)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('scene-config', 'geometry-root', 'episode-manifest', 'image', 'out'):
        parser.add_argument('--'+name, type=Path, required=True)
    args = parser.parse_args(); args.out.mkdir(parents=True, exist_ok=True)
    config = json.loads(args.scene_config.read_text()); manifest = json.loads(args.episode_manifest.read_text())
    arrays = episode_arrays(manifest['source_parquet'], config['source_episode'])
    state = arrays['state'][config['initialization_evidence_frame']]
    intrinsic, camera = camera_geometry(args.geometry_root, state)
    rgb = np.array(Image.open(args.image).convert('RGB')); image = Image.fromarray(rgb); draw = ImageDraw.Draw(image)
    mapping = json.loads((args.geometry_root/'joint_mapping.json').read_text())
    angle = np.arange(32)*2*np.pi/32; directions = np.column_stack((np.cos(angle), np.sin(angle)))
    results = []
    for obj in config['objects']:
        pixels = instance_pixels(rgb, obj['pixel']); observed = np.max(pixels @ directions.T, axis=0)
        initial = pixel_on_plane_mjcf(tuple(obj['pixel']), state, args.geometry_root, mapping,
            .02+config['object_half_size_m']+WORLD_SHIFT_MJCF_TO_FINEART[2])
        baseline = np.r_[initial[:2], obj['yaw_rad'], config['object_half_size_m']]
        def residual(parameters: np.ndarray) -> np.ndarray:
            projected = project(cube_corners(parameters), intrinsic, camera)
            support = np.max(projected @ directions.T, axis=0)
            return np.r_[support-observed, (parameters[3]-.04)/.025]
        solutions = [least_squares(residual, baseline+np.array([0,0,yaw,0]),
            bounds=([-1.,-1.,-10.,.025],[1.,1.,10.,.065]), loss='soft_l1', f_scale=2.) for yaw in (0., .4, -.4)]
        fit = min(solutions, key=lambda s: np.mean(residual(s.x)[:32]**2)); x,y,yaw,half=fit.x
        new = {**obj, 'initial_center_m_mjcf': [float(x),float(y),float(.02+half)],
               'half_size_xyz_m': [float(half)]*3, 'yaw_rad':float(yaw)}
        results.append({'name':obj['name'],'mask_pixels':len(pixels), 'initial_parameters':baseline.tolist(),
            'fitted_parameters':fit.x.tolist(),'support_rmse_px':float(np.sqrt(np.mean(residual(fit.x)[:32]**2))),
            'hypothesis':new})
        contour=pixels[ConvexHull(pixels).vertices];draw.line([tuple(p) for p in contour]+[tuple(contour[0])],fill='yellow',width=1)
        projected=project(cube_corners(fit.x),intrinsic,camera); hull=projected[ConvexHull(projected).vertices]
        draw.line([tuple(p) for p in hull]+[tuple(hull[0])],fill='cyan',width=1)
        draw.text(tuple(np.mean(pixels,axis=0)+[0,-25]),f'{obj["name"]} {2*half*100:.1f}cm',fill='white')
    output={**config,'schema_version':'fineart_visible_large_cube_geometry_hypothesis_v2',
        'epistemic_status':'estimated_from_initial_rgb_silhouette_and_nominal_camera_not_measured',
        'objects':[r['hypothesis'] for r in results],
        'geometry_fit':{'image_sha256':sha256(args.image),'camera_assumption':'nominal URDF pose, intrinsics and distortion',
            'method':'32-direction projected silhouette support fit of a table-supported cube',
            'code_sha256':sha256(Path(__file__)),'results':results}}
    (args.out/'scene.json').write_text(json.dumps(output,indent=2)+'\n');image.save(args.out/'geometry_overlay.jpg',quality=95)
    print(json.dumps([{k:v for k,v in r.items() if k!='hypothesis'} for r in results],indent=2))


if __name__=='__main__': main()
