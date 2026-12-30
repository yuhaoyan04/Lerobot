"""Explicit, audited gripper-reference hypotheses; source arrays stay untouched."""
from __future__ import annotations

import numpy as np


def adapt_gripper_references(states: np.ndarray, actions: np.ndarray, profile: dict) -> tuple[np.ndarray, np.ndarray, dict]:
    scale = float(profile.get('gripper_reference_scale', 1.))
    offset = float(profile.get('gripper_reference_offset_m', 0.))
    if not np.isfinite(scale) or scale <= 0 or not np.isfinite(offset):
        raise ValueError('Invalid gripper affine reference hypothesis')
    result = []
    counts = []
    for source in (states, actions):
        copy = source.copy()
        before_clip = source[:, [6,13]]*scale+offset
        clipped = np.clip(before_clip, 0., .044)
        counts.append(int(np.count_nonzero(before_clip!=clipped)))
        copy[:, [6,13]] = clipped
        result.append(copy)
    return result[0], result[1], {
        'status':'unvalidated_affine_gripper_mapping_or_control_intervention' if scale != 1. or offset != 0. else 'identity',
        'source_arrays_modified':False, 'arm_references_changed':False,
        'decoded_gripper_references_changed':bool(scale != 1. or offset != 0.),
        'scale':scale, 'offset_m':offset, 'output_limit_m':[0.,.044],
        'clipped_state_coordinates':counts[0], 'clipped_action_coordinates':counts[1],
        'max_reference_difference_m':float(np.max(abs(result[0][:,[6,13]]-states[:,[6,13]])))}
