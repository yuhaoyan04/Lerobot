"""Compile geometry hypotheses before collision broadphase is constructed.

MuJoCo 3.3.7's mj_setConst does not rebuild geom_aabb/rbound/BVH. Never
change collision size or local pose on an already compiled replay model.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import mujoco
import numpy as np


def compile_profile(directory: Path, profile: dict, prep: dict) -> tuple[mujoco.MjModel, dict]:
    source = directory / 'model/fineart_pick_place_scene.xml'
    if not source.exists():
        source = Path(prep['compilation_source_xml'])
    spec = mujoco.MjSpec.from_file(str(source.resolve()))
    base = mujoco.MjModel.from_binary_path(str(directory / 'model/prefix.mjb'))
    names = [obj['name'] for obj in prep['objects']]
    object_geoms = ['cube_geom' if name == 'cube' else name + '_geom' for name in names]
    scale = profile.get('object_scale', 1.)
    height = profile.get('table_offset_m', 0.)
    if scale != 1. and prep.get('object_geometry') == 'rounded_convex_mesh':
        raise ValueError('Regenerate mesh vertices to scale a mesh hypothesis')
    for obj, geom_name in zip(prep['objects'], object_geoms):
        geom = spec.geom(geom_name)
        geom.size *= scale
        geom.mass = profile['mass_kg']
        spec.body(obj['name']).pos[2] += height + (scale - 1.) * obj['half_size_m'][2]
    spec.geom('tabletop').pos[2] += height
    spec.body('green_bin_reconstructed').pos[2] += height
    for geom in spec.geoms:
        is_object = geom.name in object_geoms
        is_pad = 'gripper_' in geom.name and ('pad' in geom.name or 'tip' in geom.name)
        if is_object or geom.name == 'tabletop':
            geom.friction[0] = profile['table_friction']
        if is_pad:
            geom.friction[0] = profile['finger_friction']
            geom.condim = 4
            side = 1 if 'right_' in geom.name.split('gripper_')[1] else -1
            geom.pos[1] += side * profile.get('inward_pad_shift_m', 0.)
        if (is_object or is_pad) and profile.get('soft_contact'):
            geom.solimp = [.5, .95, .01, .5, 2.]
            geom.solref = [.02, 1.]
    if profile.get('contact_timeconst_s'):
        for geom in spec.geoms:
            if geom.name in object_geoms or ('gripper_' in geom.name and ('pad' in geom.name or 'tip' in geom.name)):
                geom.solref=[float(profile['contact_timeconst_s']),1.]
                geom.solimp=[.95,.99,.001,.5,2.]
    if profile.get('finger_collision') == 'visual_mesh_convex_hull':
        # Existing STL, not fitted extensions or per-object geometry.
        for geom in list(spec.geoms):
            if 'gripper_' in geom.name and ('pad' in geom.name or 'tip' in geom.name):
                geom.contype = 0
                geom.conaffinity = 0
        for arm in ('left', 'right'):
            for side in ('left', 'right'):
                body = spec.body(f'follower_{arm}_carriage_{side}')
                geom = body.add_geom(name=f'follower_{arm}_gripper_{side}_meshpad',
                    type=mujoco.mjtGeom.mjGEOM_MESH, meshname=f'gripper_{side}',
                    contype=1, conaffinity=1, group=3, mass=0.,
                    friction=[profile['finger_friction'], .005, .0001], condim=4)
                if profile.get('soft_contact'):
                    geom.solimp = [.5, .95, .01, .5, 2.]
                    geom.solref = [.02, 1.]
    if profile.get('robot_armature_factor', 1.) != 1.:
        for joint in spec.joints:
            if joint.name.startswith('follower_'):
                joint.armature *= profile['robot_armature_factor']
    if profile.get('designed_bin_half_size_m'):
        half = float(profile['designed_bin_half_size_m'])
        spec.geom('bin_floor').size[:2] = half
        for side in ('xp','xn','yp','yn'):
            geom = spec.geom('bin_wall_'+side)
            axis = 0 if side[0]=='x' else 1
            geom.pos[axis] = half*(1 if side[1]=='p' else -1)
            geom.size[1-axis] = half
    model = spec.compile()
    # Preserve appearance-only camera calibration of the prepared binary.
    if model.ncam != base.ncam or model.nq != base.nq:
        raise ValueError('Recompiled model indexing changed unexpectedly')
    model.cam_pos[:] = base.cam_pos
    model.cam_quat[:] = base.cam_quat
    audit = {'method': 'MjSpec_edit_then_compile', 'mujoco_version': mujoco.__version__,
             'source_xml': str(source.resolve()),
             'source_xml_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
             'compiler_helper_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             'runtime_collision_geometry_mutation': False,
             'object_geom_aabb': {name: model.geom_aabb[mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, name)].tolist()
                                  for name in object_geoms}}
    return model, audit
