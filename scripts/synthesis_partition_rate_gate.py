"""Advisory bounds check for a crude rate across one study's subgroups.

This is not a meta-analytic pooling calculator or a source-validator. The
reviewer must establish subgroup coverage, population, event and timepoint.
"""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class GroupRate:
    percent: str
    absolute_rounding_pp: str
    source_locator: str


@dataclass(frozen=True)
class PartitionRate:
    extracted_events: int
    extracted_denominator: int
    extracted_locator: str
    groups: tuple[GroupRate, ...]
    same_population: bool | None
    same_outcome_timepoint: bool | None
    disjoint_exhaustive_groups: bool | None
    crude_participant_proportions: bool | None


def check_partition_rate(row: PartitionRate) -> dict:
    """Compare an exact count-derived proportion to conservative group bounds.

    Unknown subgroup weights do not justify inventing an overall numerator.
    Even a feasible rate is not verification of the count. Enter a documented
    conservative rounding allowance in percentage points for each source rate.
    """
    n, k = row.extracted_denominator, row.extracted_events
    if type(n) is not int or type(k) is not int or not 0 < n or not 0 <= k <= n:
        raise ValueError("Expected integer counts with 0 <= events <= denominator and positive denominator")
    if len(row.groups) < 2:
        raise ValueError("At least two subgroup rates are required")
    intervals = []
    for group in row.groups:
        if not isinstance(group.percent, str) or not isinstance(group.absolute_rounding_pp, str):
            raise ValueError("Rates and rounding allowances must be exact decimal strings")
        p, tolerance = Fraction(group.percent), Fraction(group.absolute_rounding_pp)
        if not 0 <= p <= 100 or not 0 <= tolerance <= 100:
            raise ValueError("Invalid percentage or absolute rounding allowance")
        intervals.append((max(Fraction(0), p - tolerance), min(Fraction(100), p + tolerance)))
    result = {"extracted_percent": Fraction(100 * k, n),
              "lower_percent": None, "upper_percent": None}
    if not row.extracted_locator.strip() or any(not g.source_locator.strip() for g in row.groups):
        return dict(result, status="HOLD_SOURCE_LOCATOR")
    if any(flag is not True for flag in (
        row.same_population, row.same_outcome_timepoint, row.disjoint_exhaustive_groups,
        row.crude_participant_proportions
    )):
        return dict(result, status="HOLD_COMPARABILITY")
    lo, hi = min(i[0] for i in intervals), max(i[1] for i in intervals)
    outside = not lo <= result["extracted_percent"] <= hi
    return dict(result, lower_percent=lo, upper_percent=hi,
                status="RECHECK_OUTSIDE_PARTITION_BOUNDS" if outside else "WITHIN_BOUNDS_NOT_VERIFIED")
