"""Advisory single-study descriptive SD reconciliation, not meta-analysis.

Verify disjoint exhaustive arms, same variable/unit/time/population and
ordinary participant-level sample SDs before using. Rounding tolerances are
caller-supplied absolute allowances, not inferred from display formatting.
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

@dataclass(frozen=True)
class ArmSummary:
    n: int
    mean: str
    sd: str
    mean_tolerance: str
    sd_tolerance: str
    locator: str

@dataclass(frozen=True)
class CombinedSummary:
    n: int
    sd: str
    sd_tolerance: str
    locator: str
    arms: tuple[ArmSummary, ...]
    same_variable_unit_time_population: bool | None
    disjoint_exhaustive_arms: bool | None
    participant_sample_sd: bool | None
    analysis_use: str = "UNKNOWN"   # documented role only


def _decimal(value: str) -> Fraction:
    if not isinstance(value, str):
        raise ValueError("Use exact decimal strings")
    return Fraction(value)


def check_combined_sd(row: CombinedSummary) -> dict:
    """Return conservative exact variance bounds.

    Within-arm sums of squares plus between-arm sums of squares using all
    arm pairs. Interval bounds can be loose; overlap implies compatibility,
    not verification. No inference about use in a fitted model.
    """
    if type(row.n) is not int or row.n < 2 or len(row.arms) < 2:
        raise ValueError("Require at least two arms and combined n >= 2")
    if row.analysis_use not in {"UNKNOWN", "DISPLAY_ONLY", "MODEL_INPUT"}:
        raise ValueError("Unknown documented analysis role")
    reported, tol = _decimal(row.sd), _decimal(row.sd_tolerance)
    if reported < 0 or tol < 0:
        raise ValueError("Nonnegative SD and rounding allowance required")
    arms = []
    for arm in row.arms:
        if type(arm.n) is not int or arm.n < 2:
            raise ValueError("Each arm must have at least two observations")
        m, s = _decimal(arm.mean), _decimal(arm.sd)
        mt, st = _decimal(arm.mean_tolerance), _decimal(arm.sd_tolerance)
        if min(s, mt, st) < 0:
            raise ValueError("Nonnegative SD and rounding allowances required")
        arms.append((arm.n, m, s, mt, st))
    out = {"analysis_use": row.analysis_use, "variance_nominal": None,
           "variance_lower": None, "variance_upper": None,
           "model_impact": "NOT_ESTABLISHED"}
    if not row.locator.strip() or any(not arm.locator.strip() for arm in row.arms):
        return dict(out, status="HOLD_SOURCE_LOCATOR")
    if any(flag is not True for flag in (row.same_variable_unit_time_population,
                                        row.disjoint_exhaustive_arms,
                                        row.participant_sample_sd)):
        return dict(out, status="HOLD_COMPARABILITY")
    if sum(a[0] for a in arms) != row.n:
        return dict(out, status="HOLD_DENOMINATOR")
    lo = sum((n-1)*max(Fraction(0), s-st)**2 for n,m,s,mt,st in arms)
    hi = sum((n-1)*(s+st)**2 for n,m,s,mt,st in arms)
    nominal = sum((n-1)*s**2 for n,m,s,mt,st in arms)
    for (n,m,s,mt,st), (q,v,w,vt,wt) in combinations(arms, 2):
        factor = Fraction(n*q, row.n)
        d, t = abs(m-v), mt+vt
        lo += factor*max(Fraction(0),d-t)**2
        hi += factor*(d+t)**2
        nominal += factor*d**2
    lo, hi, nominal = (x/(row.n-1) for x in (lo,hi,nominal))
    rlo, rhi = max(Fraction(0), reported-tol)**2, (reported+tol)**2
    status = ("RECHECK_SD_OUTSIDE_BOUNDS" if rhi < lo or rlo > hi
              else "COMPATIBLE_NOT_VERIFIED")
    return dict(out, status=status, variance_nominal=nominal,
                variance_lower=lo, variance_upper=hi)
