"""Synthetic tests; no real paper or clinical claim evaluated."""
import unittest
from dataclasses import replace
from scripts.synthesis_report_completion_gate import Gate, ReportRecord, disposition

class ReportCompletionTests(unittest.TestCase):
    def setUp(self):
        self.same = ReportRecord(True, True, True, True, "same")
    def test_nonpreliminary(self):
        self.assertEqual(disposition(ReportRecord(False)), Gate.NOT_APPLICABLE)
    def test_search_missing(self):
        self.assertEqual(disposition(ReportRecord(True)), Gate.SEARCH_REQUIRED)
    def test_search_no_match(self):
        self.assertEqual(disposition(ReportRecord(True, True)), Gate.NO_CANDIDATE_DOCUMENTED)
    def test_inconsistent_record(self):
        self.assertEqual(disposition(ReportRecord(True, True, False, True, "same")), Gate.HOLD)
    def test_access_missing(self):
        self.assertEqual(disposition(replace(self.same, candidate_accessed=False)), Gate.HOLD)
    def test_linkage_unknown(self):
        self.assertEqual(disposition(replace(self.same, linkage="unknown")), Gate.HOLD)
    def test_different_cohort(self):
        self.assertEqual(disposition(replace(self.same, linkage="different")), Gate.DISTINCT_REPORT)
    def test_linked_requires_reassessment(self):
        self.assertEqual(disposition(self.same), Gate.REASSESS_ELIGIBILITY)
    def test_documented_reason_alone_insufficient(self):
        self.assertEqual(disposition(replace(self.same, eligibility_reason="different estimand")), Gate.REASSESS_ELIGIBILITY)
    def test_duplicate_guard_not_checked(self):
        self.assertEqual(disposition(replace(self.same, eligibility_reason="eligible", selected_report_locator="Table 2")), Gate.REASSESS_ELIGIBILITY)
    def test_complete_decision(self):
        self.assertEqual(disposition(replace(self.same, eligibility_reason="full report selected for eligible outcome", selected_report_locator="Table 2", single_family_contribution_checked=True)), Gate.DECISION_DOCUMENTED)
    def test_exclusion_documented(self):
        self.assertEqual(disposition(replace(self.same, eligibility_reason="full report outside predeclared outcome eligibility", selected_report_locator="Methods, eligibility", single_family_contribution_checked=True)), Gate.DECISION_DOCUMENTED)

if __name__ == "__main__":
    unittest.main()
