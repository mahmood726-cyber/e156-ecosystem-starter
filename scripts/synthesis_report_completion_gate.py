"""Manual report-family completion gate; no automated search or eligibility decision."""
from dataclasses import dataclass
from enum import Enum

class Gate(str, Enum):
    SEARCH_REQUIRED = "SEARCH_REQUIRED"
    HOLD = "HOLD"
    REASSESS_ELIGIBILITY = "REASSESS_ELIGIBILITY"
    DISTINCT_REPORT = "DISTINCT_REPORT"
    NO_CANDIDATE_DOCUMENTED = "NO_CANDIDATE_DOCUMENTED"
    DECISION_DOCUMENTED = "DECISION_DOCUMENTED"
    NOT_APPLICABLE = "NOT_APPLICABLE"

@dataclass(frozen=True)
class ReportRecord:
    preliminary: bool
    search_documented: bool = False
    candidate_found: bool = False
    candidate_accessed: bool = False
    linkage: str = "unknown"  # unknown / same / different; human adjudication
    eligibility_reason: str = ""
    selected_report_locator: str = ""
    single_family_contribution_checked: bool = False

def disposition(record: ReportRecord) -> Gate:
    """Require evidence before clearing an abstract-to-full-report check."""
    if not record.preliminary:
        return Gate.NOT_APPLICABLE
    if not record.search_documented:
        return Gate.SEARCH_REQUIRED
    if not record.candidate_found:
        if record.candidate_accessed or record.linkage != "unknown":
            return Gate.HOLD
        return Gate.NO_CANDIDATE_DOCUMENTED
    if not record.candidate_accessed or record.linkage not in ("same", "different"):
        return Gate.HOLD
    if record.linkage == "different":
        return Gate.DISTINCT_REPORT
    if not (record.eligibility_reason.strip() and record.selected_report_locator.strip()
            and record.single_family_contribution_checked):
        return Gate.REASSESS_ELIGIBILITY
    return Gate.DECISION_DOCUMENTED
