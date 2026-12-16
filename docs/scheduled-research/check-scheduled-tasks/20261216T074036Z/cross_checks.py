#!/usr/bin/env python3
"""Independent arithmetic checks for selected public task claims.

This script does not validate clinical source selection or provide human sign-off.
"""

from __future__ import annotations

import json


def tb_checks() -> dict:
    failure = {
        "events_treatment": 7,
        "n_treatment": 70,
        "events_control": 11,
        "n_control": 65,
        "reported_rr": [0.59, 0.24, 1.43],
    }
    resistance = {
        "events_treatment": 0,
        "n_treatment": 70,
        "events_control": 3,
        "n_control": 65,
        "reported_rr": [1.70, 0.67, 4.34],
    }

    def calculate(row: dict) -> dict:
        treatment_risk = row["events_treatment"] / row["n_treatment"]
        control_risk = row["events_control"] / row["n_control"]
        crude_rd_per_1000 = 1000 * (treatment_risk - control_risk)
        crude_rr = None if control_risk == 0 else treatment_risk / control_risk
        projected_rd = [1000 * control_risk * (rr - 1) for rr in row["reported_rr"]]
        return {
            "crude_rd_per_1000": crude_rd_per_1000,
            "crude_rr": crude_rr,
            "projected_rd_per_1000_from_exact_control_risk": projected_rd,
            "rounded_projection": [round(x) for x in projected_rd],
        }

    return {
        "failure_or_recurrence": calculate(failure),
        "acquired_resistance": calculate(resistance),
    }


def parser_aggregate_checks() -> dict:
    reference_computable = 242
    native_paired = 154
    strict_paired = 171
    return {
        "native_coverage_pct": 100 * native_paired / reference_computable,
        "strict_coverage_pct": 100 * strict_paired / reference_computable,
        "absolute_percentage_point_difference": 100 * (strict_paired - native_paired) / reference_computable,
        "pair_difference": strict_paired - native_paired,
        "scope": "aggregate arithmetic only; parser semantics and clinical truth remain unverified here",
    }


print(json.dumps({"tb": tb_checks(), "ai_parser": parser_aggregate_checks()}, indent=2))
