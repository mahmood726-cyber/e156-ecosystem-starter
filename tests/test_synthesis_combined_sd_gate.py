import unittest
from dataclasses import replace
from fractions import Fraction
from scripts.synthesis_combined_sd_gate import ArmSummary, CombinedSummary, check_combined_sd

class TestCombinedSD(unittest.TestCase):
    def setUp(self):
        self.row = CombinedSummary(20, "1.5", "0.05", "review table",
            (ArmSummary(10,"20","5","0","0","A"),ArmSummary(10,"23","5","0","0","B")),
            True, True, True)

    def test_between_and_within(self):
        r=check_combined_sd(self.row)
        self.assertEqual(r['variance_nominal'],Fraction(495,19))
        self.assertEqual(r['status'],"RECHECK_SD_OUTSIDE_BOUNDS")
        self.assertEqual(r['model_impact'],"NOT_ESTABLISHED")

    def test_compatible_is_not_verified(self):
        self.assertEqual(check_combined_sd(replace(self.row,sd="5.1"))['status'],"COMPATIBLE_NOT_VERIFIED")

    def test_equal_arm_means_still_nonzero_sd(self):
        arms=(self.row.arms[0],replace(self.row.arms[1],mean="20"))
        r=check_combined_sd(replace(self.row,arms=arms))
        self.assertEqual(r['variance_nominal'],Fraction(450,19))

    def test_rounding_overlap(self):
        arms=tuple(replace(a,mean_tolerance="0.5",sd_tolerance="0.5") for a in self.row.arms)
        self.assertEqual(check_combined_sd(replace(self.row,sd="4.8",arms=arms))['status'],"COMPATIBLE_NOT_VERIFIED")

    def test_rounding_does_not_hide_large_gap(self):
        arms=tuple(replace(a,mean_tolerance="0.5",sd_tolerance="0.5") for a in self.row.arms)
        self.assertEqual(check_combined_sd(replace(self.row,arms=arms))['status'],"RECHECK_SD_OUTSIDE_BOUNDS")

    def test_unequal_three_arms(self):
        arms=(ArmSummary(3,"1","0","0","0","A"),ArmSummary(4,"2","0","0","0","B"),ArmSummary(5,"3","0","0","0","C"))
        r=check_combined_sd(replace(self.row,n=12,sd="0.8",arms=arms))
        self.assertEqual(r['variance_nominal'],Fraction(23,33))

    def test_hold_for_ambiguous_measure_or_population(self):
        for f in ("same_variable_unit_time_population","disjoint_exhaustive_arms","participant_sample_sd"):
            for val in (False,None):
                self.assertEqual(check_combined_sd(replace(self.row,**{f:val}))['status'],"HOLD_COMPARABILITY")

    def test_missing_locator(self):
        self.assertEqual(check_combined_sd(replace(self.row,locator=""))['status'],"HOLD_SOURCE_LOCATOR")

    def test_denominator_mismatch(self):
        self.assertEqual(check_combined_sd(replace(self.row,n=21))['status'],"HOLD_DENOMINATOR")

    def test_role_does_not_imply_impact(self):
        for role in ("UNKNOWN","DISPLAY_ONLY","MODEL_INPUT"):
            r=check_combined_sd(replace(self.row,analysis_use=role))
            self.assertEqual(r['analysis_use'],role)
            self.assertEqual(r['model_impact'],"NOT_ESTABLISHED")

    def test_invalid(self):
        for change in ({"n":True},{"sd":"-1"},{"sd_tolerance":"-0.1"},{"analysis_use":"ERROR"}):
            with self.assertRaises(ValueError): check_combined_sd(replace(self.row,**change))

    def test_negative_mean_valid(self):
        arms=tuple(replace(a,mean=str(int(a.mean)-50)) for a in self.row.arms)
        self.assertEqual(check_combined_sd(replace(self.row,arms=arms))['variance_nominal'],Fraction(495,19))

if __name__=="__main__": unittest.main()
