"""Synthetic count-unit/label contracts; no real articles or correspondence."""
import unittest
from pathlib import Path
import importlib.util

spec = importlib.util.spec_from_file_location(
    "synthesis_v13_checks",
    Path(__file__).resolve().parents[1] / "scripts" / "synthesis_v13_checks.py",
)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def rec(unit, locator, verified=True):
    return dict(value=unit, version="synthetic-v1", locator=locator, verified=verified)


class AssessmentUnitTests(unittest.TestCase):
    def test_multiple_reports_per_trial_are_not_by_themselves_a_conflict(self):
        trials = {"T1", "T2", "T3"}
        reports = {"P1": "T1", "P2": "T1", "P3": "T2", "P4": "T3", "P5": "T3"}
        self.assertEqual(set(reports.values()), trials)
        self.assertEqual(len(reports), 5)
        self.assertGreater(len(reports), len(trials))
        self.assertEqual(m.source_assignment(
            "value_unit", rec("publication", "summary"), rec("publication", "methods"),
            same_assignment_verified=True)["status"], "CONSISTENT")

    def test_correct_arithmetic_does_not_clear_an_attested_label_mismatch(self):
        self.assertEqual(2 + 3, 5)
        self.assertEqual(m.source_assignment(
            "value_unit", rec("trial", "summary"), rec("publication", "methods"),
            same_assignment_verified=True)["status"], "REVIEW")

    def test_unlinked_result_and_publication_scopes_remain_not_comparable(self):
        self.assertEqual(m.source_assignment(
            "value_unit", rec("result", "outcome A"), rec("publication", "all reports"),
            same_assignment_verified=False)["status"], "NOT_COMPARABLE")

    def test_missing_or_unverified_scope_abstains(self):
        for item in (rec("unknown", "methods"), rec("trial", "", True),
                     rec("publication", "methods", False)):
            with self.subTest(item=item):
                self.assertEqual(m.source_assignment(
                    "value_unit", rec("publication", "summary"), item,
                    same_assignment_verified=True)["status"], "NOT_COMPARABLE")

    def test_same_numeric_count_does_not_make_different_units_interchangeable(self):
        self.assertEqual(m.source_assignment(
            "value_unit", rec("trial", "summary 5"), rec("result", "methods 5"),
            same_assignment_verified=True)["status"], "REVIEW")

    def test_feedback_closes_only_the_answered_clarification(self):
        r = dict(claim_id="synthetic:scope", original_claim_reference="private example A",
                 reply_reference="private example B", original_claim_reviewed=True,
                 reply_reviewed=True, same_claim_verified=True,
                 original_item_kind="CLARIFICATION_REQUEST", outcome="EXPLANATION_SUPPORTED",
                 sources_rechecked=True, counterevidence_checked=True,
                 source_version="synthetic-v1", source_locator="Methods",
                 recheck_reference="synthetic comparison", calculation_kind="NOT_NEEDED")
        self.assertEqual(m.feedback_recheck(r)["feedback_outcome"], "RESOLVED_ENQUIRY")
        label = {**r, "claim_id": "synthetic:distinct-label", "outcome": "UNRESOLVED"}
        self.assertEqual(m.feedback_recheck(label)["status"], "HOLD")


if __name__ == "__main__":
    unittest.main()
