"""Experimental interval-description aid; never determines safety or equivalence."""
from dataclasses import dataclass
from math import isfinite
from typing import Optional


@dataclass(frozen=True)
class SafetyInterval:
    scale: str  # RR, OR, HR, RD (risk difference on proportion scale)
    estimate: float
    lower: float
    upper: float
    confidence_level: float
    higher_is_harm: bool
    source_and_scope_verified: bool
    # A threshold must be justified for this outcome, scale and population.
    harm_threshold: Optional[float] = None
    threshold_verified: bool = False
    # Closed displayed endpoints have unknown underlying precision unless verified.
    exact_endpoints_verified: bool = False


def assess(s: SafetyInterval) -> dict:
    """Describe the bounds of a caller-verified interval, not its clinical validity."""
    if s.source_and_scope_verified is not True:
        return {"status": "HOLD_SOURCE_OR_SCOPE"}
    if s.scale not in {"RR", "OR", "HR", "RD"} or type(s.higher_is_harm) is not bool:
        return {"status": "HOLD_SCALE_OR_DIRECTION"}
    vals = (s.estimate, s.lower, s.upper, s.confidence_level)
    if any(type(v) not in (int, float) or not isfinite(v) for v in vals):
        return {"status": "HOLD_INVALID_INTERVAL"}
    if not (0 < s.confidence_level < 1 and s.lower <= s.upper):
        return {"status": "HOLD_INVALID_INTERVAL"}
    ratio = s.scale != "RD"
    if (ratio and min(s.lower, s.estimate, s.upper) <= 0) or (
        not ratio and any(abs(v) > 1 for v in vals[:3])
    ):
        return {"status": "HOLD_INVALID_SCALE_VALUES"}
    null = 1.0 if ratio else 0.0
    # Not every interval method must contain the point estimate; do not call it false.
    if not s.lower <= s.estimate <= s.upper:
        return {"status": "HOLD_ESTIMATE_INTERVAL_RELATION"}
    out = {
        "status": "DESCRIPTIVE_ONLY",
        "scale": s.scale,
        "reported_interval_includes_null": s.lower <= null <= s.upper,
        "harm_side_reported_bound": s.upper if s.higher_is_harm else s.lower,
        "confidence_level": s.confidence_level,
        "threshold_status": "HOLD_NO_VERIFIED_THRESHOLD",
        "equivalence_assessed": False,  # This helper does not test equivalence.
    }
    if s.harm_threshold is None or s.threshold_verified is not True:
        return out
    t = s.harm_threshold
    if type(t) not in (int, float) or not isfinite(t) or (
        ratio and t <= 0
    ) or (not ratio and abs(t) > 1) or (
        (s.higher_is_harm and t <= null) or (not s.higher_is_harm and t >= null)
    ):
        out["threshold_status"] = "HOLD_INVALID_HARM_THRESHOLD"
        return out
    bound = out["harm_side_reported_bound"]
    if s.exact_endpoints_verified is not True and not (
        (s.higher_is_harm and bound > t) or (not s.higher_is_harm and bound < t)
    ):
        out["threshold_status"] = "HOLD_UNVERIFIED_ENDPOINT_PRECISION"
    elif bound == t:
        out["threshold_status"] = "BOUND_AT_THRESHOLD"
    elif (s.higher_is_harm and bound > t) or (not s.higher_is_harm and bound < t):
        out["threshold_status"] = "REPORTED_INTERVAL_EXTENDS_BEYOND_THRESHOLD"
    else:
        out["threshold_status"] = "EXACT_BOUND_WITHIN_THRESHOLD_NOT_SAFETY_PROOF"
    return out
