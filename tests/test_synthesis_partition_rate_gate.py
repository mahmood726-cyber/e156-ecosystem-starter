import unittest
from dataclasses import replace
from fractions import Fraction

from scripts.synthesis_partition_rate_gate import GroupRate, PartitionRate, check_partition_rate


class TestPartitionRate(unittest.TestCase):
    def setUp(self):
        self.row = PartitionRate(
            68, 100, "review table",
            (GroupRate("15", "0.5", "source row A"),
             GroupRate("48", "0.5", "source row B")),
            True, True, True, True,
        )

    def test_outside_upper(self):
        result = check_partition_rate(self.row)
        self.assertEqual(result["status"], "RECHECK_OUTSIDE_PARTITION_BOUNDS")
        self.assertEqual(result["upper_percent"], Fraction("48.5"))

    def test_outside_lower(self):
        self.assertEqual(check_partition_rate(replace(self.row, extracted_events=10))["status"],
                         "RECHECK_OUTSIDE_PARTITION_BOUNDS")

    def test_inside_not_verified(self):
        self.assertEqual(check_partition_rate(replace(self.row, extracted_events=30))["status"],
                         "WITHIN_BOUNDS_NOT_VERIFIED")

    def test_rounded_boundary_inclusive(self):
        row = replace(self.row, extracted_events=97, extracted_denominator=200)
        self.assertEqual(check_partition_rate(row)["status"], "WITHIN_BOUNDS_NOT_VERIFIED")

    def test_rounded_edge_outside(self):
        row = replace(self.row, extracted_denominator=1000, extracted_events=486)
        self.assertEqual(check_partition_rate(row)["status"], "RECHECK_OUTSIDE_PARTITION_BOUNDS")

    def test_three_groups(self):
        row = replace(self.row, groups=self.row.groups + (GroupRate("75", "0.5", "row C"),))
        self.assertEqual(check_partition_rate(row)["status"], "WITHIN_BOUNDS_NOT_VERIFIED")

    def test_incomplete_or_overlapping_partition(self):
        for flag in (None, False):
            self.assertEqual(check_partition_rate(replace(self.row, disjoint_exhaustive_groups=flag))["status"],
                             "HOLD_COMPARABILITY")

    def test_adjusted_estimates_or_pooled_rates(self):
        self.assertEqual(check_partition_rate(replace(self.row, crude_participant_proportions=False))["status"],
                         "HOLD_COMPARABILITY")

    def test_scope_and_endpoint(self):
        for field in ("same_population", "same_outcome_timepoint"):
            self.assertEqual(check_partition_rate(replace(self.row, **{field: None}))["status"],
                             "HOLD_COMPARABILITY")

    def test_missing_locator(self):
        self.assertEqual(check_partition_rate(replace(self.row, extracted_locator=""))["status"], "HOLD_SOURCE_LOCATOR")
        groups = (replace(self.row.groups[0], source_locator=" "), self.row.groups[1])
        self.assertEqual(check_partition_rate(replace(self.row, groups=groups))["status"], "HOLD_SOURCE_LOCATOR")

    def test_invalid_counts(self):
        for n, k in [(0, 0), (2, 3), (5, -1), (10, 1.5), (True, 1)]:
            with self.assertRaises(ValueError):
                check_partition_rate(replace(self.row, extracted_events=k, extracted_denominator=n))

    def test_invalid_rate_or_rounding(self):
        for p, tol in [("101", "0.5"), ("-2", "0.5"), ("5", "-1"), ("nan", "1")]:
            with self.assertRaises(ValueError):
                check_partition_rate(replace(self.row, groups=(GroupRate(p, tol, "A"), self.row.groups[1])))


if __name__ == "__main__":
    unittest.main()
