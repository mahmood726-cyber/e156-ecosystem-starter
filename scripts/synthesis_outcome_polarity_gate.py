"""Advisory two-category extraction check; no automated source validation.

Only use for a single analysis population and time point. Input counts and
semantic relationships must be independently established by the reviewer.
"""
from dataclasses import dataclass
from typing import Literal

Relation = Literal["same", "complement", "different", "unknown"]

@dataclass(frozen=True)
class OutcomeCheck:
    denominator: int
    source_count: int
    extracted_count: int
    relation: Relation
    source_locator: str
    same_population: bool | None
    same_timepoint: bool | None
    # True only if the two labels partition the same fixed assessment population
    # into mutually exclusive, collectively exhaustive observed outcomes.
    complete_binary_partition: bool | None = None
    # Explicitly enter zero if source establishes no unascertained outcomes.
    unascertained_count: int | None = None


def check_outcome(row: OutcomeCheck) -> dict:
    """Arithmetic and semantic disposition, not a verdict on a publication.

    For a complement, 'event not observed' is not 'opposite outcome observed'.
    If censoring, competing events, missingness or other unclassified outcomes
    exist or cannot be excluded, withhold a replacement numerator.
    """
    for name in ("denominator", "source_count", "extracted_count", "unascertained_count"):
        value = getattr(row, name)
        if name == "unascertained_count" and value is None:
            continue
        if type(value) is not int or value < 0:
            raise ValueError(f"{name} must be a nonnegative integer")
    if row.denominator == 0:
        raise ValueError("Denominator must be positive")
    if max(row.source_count, row.extracted_count) > row.denominator:
        raise ValueError("Count exceeds denominator")
    if row.unascertained_count is not None and row.source_count + row.unascertained_count > row.denominator:
        raise ValueError("Source and unascertained counts exceed denominator")
    if row.relation not in ("same", "complement", "different", "unknown"):
        raise ValueError("Unknown relation")
    def result(status, expected=None):
        return {"status": status, "expected_count": expected,
                "source_locator": row.source_locator}
    if not row.source_locator.strip():
        return result("HOLD_SOURCE_LOCATOR")
    if row.same_population is not True or row.same_timepoint is not True:
        return result("HOLD_SCOPE")
    if row.relation == "unknown":
        return result("HOLD_OUTCOME_RELATION")
    if row.relation == "different":
        return result("RECHECK_OUTCOME_DEFINITION")
    if row.relation == "complement":
        if row.unascertained_count is None or row.complete_binary_partition is not True:
            return result("HOLD_COMPLEMENT_ASCERTAINMENT")
        if row.unascertained_count != 0:
            return result("HOLD_COMPLEMENT_ASCERTAINMENT")
        expected = row.denominator - row.source_count
        status = "MATCH_ARITHMETIC" if expected == row.extracted_count else "RECHECK_COMPLEMENT_COUNT"
        return result(status, expected)
    status = "MATCH_ARITHMETIC" if row.source_count == row.extracted_count else "RECHECK_SOURCE_COUNT"
    return result(status, row.source_count)
