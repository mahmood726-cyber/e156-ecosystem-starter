import unittest
from dataclasses import replace
from scripts.synthesis_safety_interval import SafetyInterval, assess


class SafetyIntervalTests(unittest.TestCase):
    def setUp(self):
        self.example = SafetyInterval("RR", 1.15, .72, 1.84, .95, True, True)

    def test_nonsignificant_does_not_establish_equivalence(self):
        r = assess(self.example)
        self.assertTrue(r["reported_interval_includes_null"])
        self.assertEqual(r["harm_side_reported_bound"], 1.84)
        self.assertFalse(r["equivalence_assessed"])
        self.assertEqual(r["threshold_status"], "HOLD_NO_VERIFIED_THRESHOLD")

    def test_reported_upper_bound_beyond_threshold(self):
        r = assess(replace(self.example, harm_threshold=1.3, threshold_verified=True))
        self.assertEqual(r["threshold_status"], "REPORTED_INTERVAL_EXTENDS_BEYOND_THRESHOLD")

    def test_lower_is_harm_no_reciprocal_conversion(self):
        r = assess(replace(self.example, higher_is_harm=False,
                           harm_threshold=.8, threshold_verified=True))
        self.assertEqual(r["harm_side_reported_bound"], .72)
        self.assertEqual(r["threshold_status"], "REPORTED_INTERVAL_EXTENDS_BEYOND_THRESHOLD")

    def test_rounded_boundary_abstains(self):
        r = assess(replace(self.example, harm_threshold=1.84, threshold_verified=True))
        self.assertEqual(r["threshold_status"], "HOLD_UNVERIFIED_ENDPOINT_PRECISION")

    def test_exact_boundary_not_within(self):
        r = assess(replace(self.example, harm_threshold=1.84,
                           threshold_verified=True, exact_endpoints_verified=True))
        self.assertEqual(r["threshold_status"], "BOUND_AT_THRESHOLD")

    def test_exact_bound_within_not_safety_proof(self):
        r = assess(replace(self.example, harm_threshold=2., threshold_verified=True,
                           exact_endpoints_verified=True))
        self.assertEqual(r["threshold_status"], "EXACT_BOUND_WITHIN_THRESHOLD_NOT_SAFETY_PROOF")
        self.assertFalse(r["equivalence_assessed"])

    def test_rd_null_and_scale(self):
        r = assess(SafetyInterval("RD", .02, -.0, .05, .90, True, True))
        self.assertTrue(r["reported_interval_includes_null"])
        self.assertEqual(r["harm_side_reported_bound"], .05)

    def test_missing_source(self):
        self.assertEqual(assess(replace(self.example, source_and_scope_verified=False)),
                         {"status": "HOLD_SOURCE_OR_SCOPE"})

    def test_invalid_inputs(self):
        for s in (replace(self.example, lower=float("nan")),
                  replace(self.example, confidence_level=95),
                  replace(self.example, lower=2.0),
                  replace(self.example, lower=0.0)):
            self.assertTrue(assess(s)["status"].startswith("HOLD_"))

    def test_unverified_or_wrong_direction_threshold(self):
        self.assertEqual(assess(replace(self.example, harm_threshold=1.2))["threshold_status"],
                         "HOLD_NO_VERIFIED_THRESHOLD")
        self.assertEqual(assess(replace(self.example, harm_threshold=.8,
                                        threshold_verified=True))["threshold_status"],
                         "HOLD_INVALID_HARM_THRESHOLD")

    def test_point_outside_bound_holds_not_false_claim(self):
        self.assertEqual(assess(replace(self.example, estimate=2.1))["status"],
                         "HOLD_ESTIMATE_INTERVAL_RELATION")


if __name__ == "__main__":
    unittest.main()
