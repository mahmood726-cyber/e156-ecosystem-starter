import sys
import unittest
from pathlib import Path
from dataclasses import replace
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from synthesis_outcome_polarity_gate import OutcomeCheck, check_outcome

class TestOutcomePolarity(unittest.TestCase):
    def setUp(self):
        # Synthetic example only; no published patient data.
        self.row = OutcomeCheck(80, 30, 30, "complement", "Synthetic Table A",
                                True, True, True, 0)

    def test_swapped_polarity(self):
        self.assertEqual(check_outcome(self.row)["status"], "RECHECK_COMPLEMENT_COUNT")
        self.assertEqual(check_outcome(self.row)["expected_count"], 50)

    def test_correct_complement(self):
        self.assertEqual(check_outcome(replace(self.row, extracted_count=50))["status"], "MATCH_ARITHMETIC")

    def test_same_label(self):
        self.assertEqual(check_outcome(replace(self.row, relation="same"))["expected_count"], 30)

    def test_same_label_mismatch(self):
        self.assertEqual(check_outcome(replace(self.row, relation="same", extracted_count=31))["status"], "RECHECK_SOURCE_COUNT")

    def test_censoring_not_complement(self):
        r = check_outcome(replace(self.row, unascertained_count=10))
        self.assertEqual(r["status"], "HOLD_COMPLEMENT_ASCERTAINMENT")
        self.assertIsNone(r["expected_count"])

    def test_unknown_censoring(self):
        self.assertIsNone(check_outcome(replace(self.row, unascertained_count=None))["expected_count"])

    def test_not_binary_partition(self):
        self.assertIsNone(check_outcome(replace(self.row, complete_binary_partition=False))["expected_count"])

    def test_unknown_partition(self):
        self.assertIsNone(check_outcome(replace(self.row, complete_binary_partition=None))["expected_count"])

    def test_different_population(self):
        self.assertEqual(check_outcome(replace(self.row, same_population=False))["status"], "HOLD_SCOPE")

    def test_unknown_timepoint(self):
        self.assertEqual(check_outcome(replace(self.row, same_timepoint=None))["status"], "HOLD_SCOPE")

    def test_unknown_relation(self):
        self.assertEqual(check_outcome(replace(self.row, relation="unknown"))["status"], "HOLD_OUTCOME_RELATION")

    def test_different_outcome(self):
        self.assertEqual(check_outcome(replace(self.row, relation="different"))["status"], "RECHECK_OUTCOME_DEFINITION")

    def test_missing_source(self):
        self.assertEqual(check_outcome(replace(self.row, source_locator=" "))["status"], "HOLD_SOURCE_LOCATOR")

    def test_zero_is_preserved(self):
        r = check_outcome(replace(self.row, source_count=80, extracted_count=0))
        self.assertEqual(r["expected_count"], 0)
        self.assertEqual(r["status"], "MATCH_ARITHMETIC")

    def test_invalid_counts(self):
        for changes in ({"denominator":0}, {"extracted_count":81}, {"source_count":-1},
                        {"unascertained_count":51}, {"source_count":True}, {"source_count":1.5}):
            with self.subTest(changes=changes):
                with self.assertRaises(ValueError):
                    check_outcome(replace(self.row, **changes))

    def test_half_denominator_needs_label_check(self):
        self.assertEqual(check_outcome(replace(self.row, source_count=40, extracted_count=40))["status"], "MATCH_ARITHMETIC")
        # A numeric match cannot prove a label's semantic polarity.
        self.assertEqual(check_outcome(replace(self.row, source_count=40, extracted_count=40, relation="unknown"))["status"], "HOLD_OUTCOME_RELATION")

if __name__ == "__main__":
    unittest.main()
