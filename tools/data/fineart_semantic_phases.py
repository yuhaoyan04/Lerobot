"""Propose local manipulation phases from ordered, persistent motion evidence.

Object possession and task success cannot be inferred from these signals. The
goal text supplies context; its timestamp is not a completion annotation.
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from scipy.ndimage import gaussian_filter1d


@dataclass(frozen=True)
class PhaseRules:
    smoothing_s: float = .06
    minimum_closure_m: float = .0015
    closing_velocity_m_s: float = .003
    closure_lookahead_s: float = .8
    release_recovery_fraction: float = .85
    release_hold_s: float = .12
    minimum_lift_m: float = .04
    minimum_transport_xy_m: float = .04
    lift_start_gain_m: float = .008
    lift_velocity_m_s: float = .02
    place_radius_xy_m: float = .045
    descending_velocity_m_s: float = .015
    withdrawal_velocity_m_s: float = .02
    withdrawal_start_distance_m: float = .020
    withdrawal_end_distance_m: float = .045
    minimum_phase_s: float = .20
    context_extension_s: float = 2.


def persistent_runs(mask: np.ndarray, times: np.ndarray, minimum_s: float) -> list[tuple[int, int]]:
    edges = np.r_[0, np.flatnonzero(mask[1:] != mask[:-1]) + 1, len(mask)]
    dt = float(np.median(np.diff(times)))
    return [(int(a), int(b)) for a, b in zip(edges[:-1], edges[1:])
            if mask[a] and times[b - 1] - times[a] + dt >= minimum_s]


def first_persistent(mask: np.ndarray, times: np.ndarray, start: int, stop: int, duration: float) -> int | None:
    chosen = mask.copy(); chosen[:start] = False; chosen[stop:] = False
    runs = persistent_runs(chosen, times, duration)
    return runs[0][0] if runs else None


def propose_phases(times: np.ndarray, states: np.ndarray, positions: np.ndarray,
                   start: int, hint_end: int, rules: PhaseRules) -> dict:
    """Infer intent phases for one hinted goal; retain ambiguity rather than force cuts.

    positions is (N, 2, 3), in the same FK coordinate frame throughout. Returned
    intervals reference original frames; they may extend beyond the next hint
    to include release/withdrawal context, and may overlap another arm's goal.
    """
    if states.shape != (len(times), 14) or positions.shape != (len(times), 2, 3):
        raise ValueError('Unexpected source state/FK shapes')
    if not np.all(np.diff(times) > 0) or not np.isfinite(states).all() or not np.isfinite(positions).all():
        raise ValueError('Invalid source stream')
    fps = 1 / float(np.median(np.diff(times))); last = len(times) - 1
    stop = min(last, int(np.searchsorted(times, times[hint_end] + rules.context_extension_s)))
    p = gaussian_filter1d(positions, max(.5, rules.smoothing_s * fps), axis=0)
    grip = gaussian_filter1d(states[:, [6, 13]], max(.5, rules.smoothing_s * fps), axis=0)
    dg = np.gradient(grip, times, axis=0); velocity = np.gradient(p, times, axis=0)
    candidates = []
    for arm in range(2):
        for a, b in persistent_runs(dg[:, arm] < -rules.closing_velocity_m_s, times, .06):
            if not start < a < hint_end:
                continue
            before = max(start, int(np.searchsorted(times, times[a] - .15)))
            baseline = float(np.max(grip[before:a + 1, arm]))
            close_end = min(stop, int(np.searchsorted(times, times[a] + rules.closure_lookahead_s)))
            trough = a + int(np.argmin(grip[a:close_end + 1, arm]))
            closed = float(grip[trough, arm]); drop = baseline - closed
            if drop < rules.minimum_closure_m:
                continue
            threshold = closed + rules.release_recovery_fraction * drop
            release = first_persistent(grip[:, arm] >= threshold, times, max(trough + 1, b), stop + 1, rules.release_hold_s)
            if release is None:
                continue
            gain = float(np.max(p[a:release + 1, arm, 2]) - p[a, arm, 2])
            travel = float(np.max(np.linalg.norm(p[a:release + 1, arm, :2] - p[a, arm, :2], axis=1)))
            if gain < rules.minimum_lift_m or travel < rules.minimum_transport_xy_m:
                continue
            candidates.append({'arm': arm, 'close_start': a, 'close_run_end': b,
                'closure_trough': trough, 'release_recovery': release,
                'gap_before_m': baseline, 'gap_closed_m': closed, 'gap_drop_m': drop,
                'release_gap_threshold_m': threshold, 'lift_gain_m': gain, 'transport_xy_m': travel})
    # Several closing runs inside the same physical close/reopen cycle are one attempt.
    cycles = []
    for candidate in sorted(candidates, key=lambda c: c['close_start']):
        same = next((c for c in cycles if c['arm'] == candidate['arm'] and candidate['close_start'] <= c['release_recovery']), None)
        if same is None:
            cycles.append(candidate)
        else:
            same.setdefault('internal_closing_adjustments', []).append(candidate['close_start'])
    result = {'status': 'unresolved', 'hint_frame_start': start, 'hint_action_end_exclusive': hint_end,
              'candidate_cycles': cycles, 'phases': [], 'object_success': None,
              'semantic_status': 'inferred_motion_intent_pending_human_review'}
    if len(cycles) != 1:
        result['reason'] = 'no_unambiguous_single_grasp_cycle' if not cycles else 'multiple_attempts_or_active_arms_require_review'
        return result
    cycle = cycles[0]; arm = cycle['arm']; close = cycle['close_start']; release = cycle['release_recovery']
    z = p[:, arm, 2]; dz = velocity[:, arm, 2]
    lift_mask = (z - z[close] >= rules.lift_start_gain_m) & (dz > rules.lift_velocity_m_s)
    lift = first_persistent(lift_mask, times, close + 1, release, .10)
    if lift is None:
        result['reason'] = 'no_sustained_post_close_lift'; return result
    # Backtrack to the measured rise onset. Do not move it artificially just to
    # manufacture a minimum-duration grasp phase; overlapping intent can merge.
    while lift > close + 1 and dz[lift - 1] > rules.lift_velocity_m_s:
        lift -= 1
    destination = np.median(p[max(lift, release - round(.15 * fps)):release + 1, arm], axis=0)
    peak = lift + int(np.argmax(z[lift:release + 1]))
    near = np.linalg.norm(p[:, arm, :2] - destination[:2], axis=1) <= rules.place_radius_xy_m
    place = first_persistent(near & (dz < -rules.descending_velocity_m_s), times, max(lift + 1, peak), release, .10)
    if place is None:
        result['reason'] = 'no_distinct_destination_descent'; return result
    # Width recovery can precede actual retreat: keep the held placement pose in phase4.
    anchor_end = min(stop, release + round(.3 * fps))
    low = release + int(np.argmin(z[release:anchor_end + 1]))
    delta = p[:, arm] - p[low, arm]
    distance = np.linalg.norm(delta, axis=1)
    # A lasting exit from a placement neighbourhood is stronger than a velocity
    # spike. It supports both upward and horizontal departure, suppressing jitter.
    radial_velocity = np.gradient(distance, times)
    withdrawal_mask = distance >= rules.withdrawal_start_distance_m
    withdrawal = first_persistent(withdrawal_mask, times, low + 1, stop + 1, .20)
    boundaries = [start, close, lift, place]
    names = ['approach_align', 'grasp_attempt', 'lift_transport_attempt', 'place_release_attempt']
    merged = []
    if times[lift] - times[close] < rules.minimum_phase_s:
        boundaries.remove(lift)
        names = ['approach_align', 'grasp_lift_transport_attempt', 'place_release_attempt']
        merged.append('grasp_and_lift_overlap; keep one compound intent phase')
    end = hint_end
    if withdrawal is not None:
        # Include the beginning of the sustained departure, rather than waiting for its distance threshold.
        retreat = withdrawal
        while retreat > release and radial_velocity[retreat - 1] > rules.withdrawal_velocity_m_s:
            retreat -= 1
        complete = first_persistent(distance >= rules.withdrawal_end_distance_m, times, withdrawal, stop + 1, .10)
        if complete is not None and times[complete] - times[retreat] >= rules.minimum_phase_s:
            end = max(hint_end, complete)
            boundaries.append(retreat); names.append('withdraw_transition')
    end = min(end, stop)
    boundaries.append(end)
    if any(times[b] - times[a] < rules.minimum_phase_s - 1e-9 for a, b in zip(boundaries[:-1], boundaries[1:])):
        result['reason'] = 'insufficient_distinct_phase_duration'; return result
    for number, (name, a, b) in enumerate(zip(names, boundaries[:-1], boundaries[1:]), 1):
        result['phases'].append({'phase_number': number, 'name': name, 'frame_start': int(a),
            'action_end_exclusive': int(b), 'observation_end_inclusive': int(b),
            'start_s': float(times[a]), 'end_s': float(times[b]), 'object_success': None,
            'epistemic_status': 'inferred_motion_intent', 'human_review': 'pending'})
    result.update(status='proposed', arm=('left', 'right')[arm], operation_frame_start=start,
                  operation_end_observation=end, extends_next_hint=bool(end > hint_end),
                  merged_phase_reasons=merged,
                  evidence={**cycle, 'lift_onset': int(lift), 'destination_descent_onset': int(place),
                            'destination_proxy_m': destination.tolist(),
                            'withdrawal_onset': boundaries[-2] if names[-1] == 'withdraw_transition' else None})
    return result
