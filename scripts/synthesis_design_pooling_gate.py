"""Advisory, source-dependent checks; no automated study appraisal or outreach."""
from dataclasses import dataclass
from typing import Literal

Design = Literal["comparative", "noncomparative", "unknown"]
Eligibility = Literal["eligible", "ineligible", "unknown"]

@dataclass(frozen=True)
class StudyCheck:
    source_design: Design
    design_source_verified: bool
    reported_design: Design
    # This field describes the original design, not the selected effect rows.
    pooling_eligibility: Eligibility
    pooling_reason: str = ""
    minors_maximum: int | None = None  # only if MINORS used


def check_study(record: StudyCheck) -> dict[str, str]:
    """Independent design, poolability and MINORS-denominator dispositions."""
    if not record.design_source_verified or record.source_design == "unknown":
        design = "HOLD_SOURCE_DESIGN"
        appraisal = "HOLD_SOURCE_DESIGN"
    else:
        design = ("HOLD_REPORTED_DESIGN" if record.reported_design == "unknown"
                  else "MATCH" if record.reported_design == record.source_design
                  else "RECHECK_DESIGN_LABEL")
        expected = 24 if record.source_design == "comparative" else 16
        appraisal = ("NOT_ASSESSED" if record.minors_maximum is None
                     else "MATCH" if record.minors_maximum == expected
                     else "RECHECK_MINORS_VARIANT")
    pooling = ("HOLD_POOLABILITY" if record.pooling_eligibility == "unknown"
               else "HOLD_POOLING_REASON" if not record.pooling_reason.strip()
               else "DOCUMENTED_" + record.pooling_eligibility.upper())
    return {"design": design, "pooling": pooling, "minors": appraisal}


def check_report_flow(database_report_ids: list[str], other_report_ids: list[str],
                      excluded_report_ids: list[str], included_report_ids: list[str],
                      reported_assessed: int, reported_included: int) -> dict:
    """Only for complete, mapped distinct-report IDs at the same eligibility stage.

    Different source paths may lead to the same report; the union is counted once.
    Reports, records and study families must have been source-mapped first.
    No implied cohort deduplication, no imputed records, no missing-report guesses.
    """
    groups = [database_report_ids, other_report_ids, excluded_report_ids,
              included_report_ids]
    if any(not isinstance(i, str) or not i.strip() for group in groups for i in group):
        raise ValueError("Use nonempty, source-reconciled report IDs")
    if reported_assessed < 0 or reported_included < 0:
        raise ValueError("Counts cannot be negative")
    db, other, excluded, included = map(set, groups)
    assessed = db | other
    issues = []
    if any(len(set(g)) != len(g) for g in groups):
        issues.append("REPEATED_REPORT_WITHIN_STAGE")
    if excluded & included:
        issues.append("OVERLAPPING_FINAL_DISPOSITIONS")
    if assessed != excluded | included:
        issues.append("HOLD_INCOMPLETE_REPORT_MAPPING")
    if len(assessed) != reported_assessed:
        issues.append("RECHECK_ASSESSED_COUNT")
    if len(included) != reported_included:
        issues.append("RECHECK_INCLUDED_REPORT_COUNT")
    return {"unique_assessed": len(assessed), "unique_included_reports": len(included),
            "cross_path_overlap": len(db & other), "issues": issues}
