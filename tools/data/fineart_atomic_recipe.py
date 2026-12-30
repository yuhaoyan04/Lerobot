"""Evidence-based ordered boundary selection, shared by task-family recipes."""
from __future__ import annotations

from collections.abc import Sequence


def evaluate(checks: dict, observations: Sequence[dict], consecutive: int) -> dict:
    """Evaluate only trailing observations available at the decision boundary."""
    if len(observations) < consecutive:
        return {"passed": False, "reason": "insufficient_observations"}
    window = observations[-consecutive:]
    evidence = {}
    for name, limits in checks.items():
        values = [row.get(name) for row in window]
        if any(value is None for value in values):
            evidence[name] = {"passed": False, "reason": "missing_observation"}
            continue
        low, high = min(values), max(values)
        passed = low >= limits.get("min", -float("inf")) and high <= limits.get("max", float("inf"))
        evidence[name] = {"passed": passed, "minimum": low, "maximum": high, "limits": limits}
    return {"passed": all(item["passed"] for item in evidence.values()), "checks": evidence}


def segment(recipe: dict, observations: Sequence[dict], start: int, end: int, anchors: dict) -> dict:
    """Resolve a complete contiguous partition or return the failing stage."""
    previous = start
    resolved = []
    for stage in recipe["stages"]:
        lower, upper = anchors[stage["anchor"]]
        lower = max(lower, previous + recipe["minimum_controls"], previous + stage["consecutive"])
        evidence = {"passed": False, "reason": "empty_search_window"}
        for boundary in range(lower, min(end, upper) + 1):
            evidence = evaluate(stage["checks"], observations[previous + 1:boundary + 1], stage["consecutive"])
            if evidence["passed"]:
                break
        else:
            return {"status": "unresolved", "resolved_prefix": resolved,
                    "failed_stage": stage["id"], "search_window": [lower, upper], "last_evidence": evidence}
        resolved.append({"stage": stage["id"], "label": stage["label"],
                         "control_interval": [previous, boundary], "evidence": evidence,
                         "boundary_search_window": [lower, upper]})
        previous = boundary
    if previous != end:
        return {"status": "unresolved", "reason": "unassigned_tail", "resolved_prefix": resolved}
    return {"status": "resolved", "stages": resolved}
