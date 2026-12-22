"""Offline arithmetic check for explicitly comparable, displayed quantities.

The caller, not the checker, establishes source identity and that the published
percentage is a percent change calculated from these two quantities.
"""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import json
from pathlib import Path
import re


_FIXED = re.compile(r"-?[0-9]{1,18}(?:\.[0-9]{1,12})?\Z", re.ASCII)
_SCOPE_FIELDS = ("unit", "population", "outcome", "time_window", "aggregation")


def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def _bounds(field, name, *, nonnegative=False):
    if not isinstance(field, dict):
        raise ValueError(f"{name} needs a source-backed observation")
    if not _nonblank(field.get("locator")) or not _nonblank(field.get("version")):
        raise ValueError(f"{name} needs a source version and locator")
    raw = field.get("value")
    if not isinstance(raw, str) or not _FIXED.fullmatch(raw):
        raise ValueError(f"{name}.value must be a plain decimal string at printed precision")
    point = Fraction(raw)
    if nonnegative and point < 0:
        raise ValueError(f"{name}.value must be nonnegative for this check")
    mode = field.get("precision")
    if mode == "exact":
        half_unit = Fraction(0)
    elif mode == "rounded_to_nearest":
        places = len(raw.partition(".")[2])
        half_unit = Fraction(1, 2 * 10**places)
    else:
        raise ValueError(f"{name}.precision must be exact or rounded_to_nearest")
    low, high = point - half_unit, point + half_unit
    return (max(low, Fraction(0)) if nonnegative else low), high, point


def _percentage(value):
    """Keep decisions rational; use bounded precision only for display."""
    with localcontext() as ctx:
        ctx.prec = 18
        rendered = Decimal(value.numerator) / Decimal(value.denominator)
        decimal = format(rendered, ".9f").rstrip("0").rstrip(".")
    return {"approx": decimal if decimal != "-0" else "0", "exact": str(value)}


def compare_percent_change(packet):
    """Return COMPATIBLE, REVIEW_NEEDED, NOT_COMPARABLE, or HOLD.

    COMPATIBLE means that the stated rounding intervals overlap. It does not
    validate data, study design, source extraction, or the actual computation.
    """
    if not isinstance(packet, dict) or packet.get("schema") != "synthesis-percent-change/v1":
        return {"status": "HOLD", "reason": "unsupported or missing packet schema"}

    match = packet.get("scope_match")
    if match == "different" and _nonblank(packet.get("scope_evidence")):
        return {"status": "NOT_COMPARABLE", "reason": "reviewer identified a scope or aggregation difference"}
    if match != "same" or not _nonblank(packet.get("scope_evidence")):
        return {"status": "HOLD", "reason": "source-backed like-for-like comparison not established"}

    scope = packet.get("scope")
    if not isinstance(scope, dict) or not all(_nonblank(scope.get(k)) for k in _SCOPE_FIELDS):
        return {"status": "HOLD", "reason": "record unit, population, outcome, time window and aggregation"}
    kind = packet.get("kind")
    if kind not in ("relative_reduction_percent", "relative_increase_percent"):
        return {"status": "HOLD", "reason": "unsupported metric; distinguish percentage points and other aggregations"}
    if scope["aggregation"] not in ("ratio_of_means", "ratio_of_totals", "ratio_of_matched_values"):
        return {"status": "HOLD", "reason": "unsupported aggregation; do not substitute a ratio for an average of paired changes"}

    try:
        base_lo, base_hi, base = _bounds(packet.get("before"), "before", nonnegative=True)
        next_lo, next_hi, after = _bounds(packet.get("after"), "after", nonnegative=True)
        claim_lo, claim_hi, _ = _bounds(packet.get("reported_percent"), "reported_percent")
        if base_lo <= 0:
            raise ValueError("baseline is not strictly positive throughout its rounding interval")
    except ValueError as exc:
        return {"status": "HOLD", "reason": str(exc)}

    lo, hi = 100 * (1 - next_hi / base_lo), 100 * (1 - next_lo / base_hi)
    point = 100 * (1 - after / base)
    if kind == "relative_increase_percent":
        lo, hi, point = -hi, -lo, -point
    overlap = max(lo, claim_lo) <= min(hi, claim_hi)
    return {
        "status": "COMPATIBLE" if overlap else "REVIEW_NEEDED",
        "kind": kind,
        "point_percent_from_displayed_values": _percentage(point),
        "possible_percent": [_percentage(lo), _percentage(hi)],
        "reported_percent_interval": [_percentage(claim_lo), _percentage(claim_hi)],
        "decision_rule": "closed intervals; rounding ties kept compatible",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path, help="UTF-8 JSON with one declared comparison")
    args = parser.parse_args(argv)
    try:
        def no_duplicates(pairs):
            result = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError("duplicate JSON key")
                result[key] = value
            return result

        result = compare_percent_change(json.loads(args.packet.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates))
    except (OSError, UnicodeError, ValueError) as exc:
        result = {"status": "HOLD", "reason": f"unable to read a single unambiguous JSON packet: {type(exc).__name__}"}
    print(json.dumps(result, indent=2))
    return {"COMPATIBLE": 0, "REVIEW_NEEDED": 1, "NOT_COMPARABLE": 2, "HOLD": 2}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
