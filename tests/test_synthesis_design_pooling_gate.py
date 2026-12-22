import sys
import unittest
from pathlib import Path
from dataclasses import replace
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from synthesis_design_pooling_gate import StudyCheck, check_study, check_report_flow

class StudyDesignTests(unittest.TestCase):
    def setUp(self):
        self.base = StudyCheck("comparative", True, "comparative",
                               "ineligible", "Requested arm-level events unavailable", 24)

    def test_comparative_not_poolable(self):
        self.assertEqual(check_study(self.base),
            {"design": "MATCH", "pooling": "DOCUMENTED_INELIGIBLE", "minors": "MATCH"})

    def test_mislabel_and_wrong_appraisal_independent(self):
        self.assertEqual(check_study(replace(self.base, reported_design="noncomparative",
                     minors_maximum=16)),
            {"design": "RECHECK_DESIGN_LABEL", "pooling": "DOCUMENTED_INELIGIBLE",
             "minors": "RECHECK_MINORS_VARIANT"})

    def test_noncomparative_single_arm_pooling(self):
        self.assertEqual(check_study(StudyCheck("noncomparative", True, "noncomparative",
             "eligible", "Prespecified single-arm proportion", 16)),
            {"design": "MATCH", "pooling": "DOCUMENTED_ELIGIBLE", "minors": "MATCH"})

    def test_unverified_source_holds(self):
        self.assertEqual(check_study(replace(self.base, design_source_verified=False))["design"],
                         "HOLD_SOURCE_DESIGN")

    def test_unknown_report_label(self):
        self.assertEqual(check_study(replace(self.base, reported_design="unknown"))["design"],
                         "HOLD_REPORTED_DESIGN")

    def test_unknown_poolability_not_design_failure(self):
        z = check_study(replace(self.base, pooling_eligibility="unknown"))
        self.assertEqual(z["pooling"], "HOLD_POOLABILITY")
        self.assertEqual(z["design"], "MATCH")

    def test_missing_pooling_reason(self):
        self.assertEqual(check_study(replace(self.base, pooling_reason=" "))["pooling"],
                         "HOLD_POOLING_REASON")

    def test_minors_not_applied(self):
        self.assertEqual(check_study(replace(self.base, minors_maximum=None))["minors"],
                         "NOT_ASSESSED")

class ReportFlowTests(unittest.TestCase):
    def test_overlapping_path_can_be_reconciled(self):
        r = check_report_flow(["a", "b", "c"], ["b", "d"], ["b"], ["a", "c", "d"], 4, 3)
        self.assertEqual(r, {"unique_assessed": 4, "unique_included_reports": 3,
                            "cross_path_overlap": 1, "issues": []})

    def test_double_count_flags(self):
        r = check_report_flow(["a", "b", "c"], ["b", "d"], ["b"], ["a", "c", "d"], 5, 3)
        self.assertIn("RECHECK_ASSESSED_COUNT", r["issues"])

    def test_disjoint_paths(self):
        self.assertEqual(check_report_flow(["a"], ["b"], [], ["a", "b"], 2, 2)["issues"], [])

    def test_incomplete_mapping_holds(self):
        self.assertIn("HOLD_INCOMPLETE_REPORT_MAPPING",
                      check_report_flow(["a","b"], [], [], ["a"], 2, 1)["issues"])

    def test_conflicting_dispositions(self):
        self.assertIn("OVERLAPPING_FINAL_DISPOSITIONS",
                      check_report_flow(["a"], [], ["a"], ["a"], 1, 1)["issues"])

    def test_report_count_not_study_count(self):
        self.assertIn("RECHECK_INCLUDED_REPORT_COUNT",
                      check_report_flow(["a","b"], [], [], ["a","b"], 2, 1)["issues"])

    def test_duplicate_within_stage(self):
        self.assertIn("REPEATED_REPORT_WITHIN_STAGE",
                      check_report_flow(["a","a"], [], [], ["a"], 1, 1)["issues"])

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            check_report_flow([""], [], [], [], 1, 0)

    def test_invalid_count(self):
        with self.assertRaises(ValueError):
            check_report_flow(["a"], [], [], ["a"], -1, 1)

if __name__ == "__main__":
    unittest.main()
