"""Synthetic outcome-specific label reconciliation tests; no real correspondence."""
import unittest
from pathlib import Path
import importlib.util

spec = importlib.util.spec_from_file_location(
    "synthesis_v13_checks",
    Path(__file__).resolve().parents[1] / "scripts" / "synthesis_v13_checks.py",
)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def record(value, locator, verified=True):
    return dict(value=value, locator=locator, version="synthetic-v1", verified=verified)


class OutcomeAnalysisLabelTests(unittest.TestCase):
    def compare(self, field, methods, output, linked=True):
        return m.source_assignment(field, record(methods, "Methods"),
                                   record(output, "Outcome A forest header"),
                                   same_assignment_verified=linked)["status"]

    def test_md_smd_label_mismatch(self):
        self.assertEqual(self.compare("effect_measure", "SMD", "MD"), "REVIEW")

    def test_raw_units_and_sd_units_differ(self):
        self.assertEqual(self.compare("value_unit", "SD units", "percentage points"), "REVIEW")

    def test_same_estimator_matches(self):
        self.assertEqual(self.compare("effect_measure", "MD", "MD"), "CONSISTENT")

    def test_different_outcomes_not_comparable(self):
        self.assertEqual(self.compare("model", "common effect", "random effects", linked=False),
                         "NOT_COMPARABLE")

    def test_unverified_analysis_header_abstains(self):
        self.assertEqual(m.source_assignment(
            "model", record("random effects", "Methods"),
            record("common effect", "Plot", False), same_assignment_verified=True
        )["status"], "NOT_COMPARABLE")

    def test_variance_method_label_mismatch(self):
        self.assertEqual(self.compare("variance_method", "Wald", "Hartung-Knapp"), "REVIEW")

    def test_same_arithmetic_cannot_resolve_label_conflict(self):
        self.assertEqual(7.5 - 4.5, 3.0)
        self.assertEqual(self.compare("effect_measure", "SMD", "MD"), "REVIEW")


if __name__ == "__main__":
    unittest.main()
