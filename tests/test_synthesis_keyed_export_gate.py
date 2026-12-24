"""Fictional, deterministic source-export checks; not prospective validation."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "keyed", Path(__file__).resolve().parents[1] / "scripts" / "synthesis_keyed_export_gate.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def cell(trial, value, component="mean", **kw):
    r = dict(trial_id=trial, arm_or_contrast="treatment", outcome="fictional outcome",
             timepoint="week 12", component=component, unit="fictional unit", value=value)
    r.update(kw)
    return r

def check(a,b, **kw):
    options = dict(identities_verified=True, unchanged_context=True)
    options.update(kw)
    return m.reconcile(a,b,**options)

class KeyedExportTests(unittest.TestCase):
    def test_reordered_rows_are_consistent(self):
        a=[cell("t1","1.2"),cell("t2","3.0"),cell("t3","4.1")]
        self.assertEqual(check(a,list(reversed(a)))["status"],"CONSISTENT")
    def test_rotated_column_is_flagged_by_identity(self):
        a=[cell("t1","1.2"),cell("t2","3.0"),cell("t3","4.1")]
        b=[cell("t1","4.1"),cell("t2","1.2"),cell("t3","3.0")]
        self.assertEqual(len(check(a,b)["changed_keys"]),3)
    def test_mean_sd_component_swap(self):
        a=[cell("t1","2.1"),cell("t1","0.7","sd")]
        b=[cell("t1","0.7"),cell("t1","2.1","sd")]
        self.assertEqual(len(check(a,b)["changed_keys"]),2)
    def test_missing_and_explicit_zero_are_distinct(self):
        self.assertEqual(check([cell("t1",None)],[cell("t1",0)])["status"],"REVIEW")
    def test_missing_key_is_not_zero(self):
        self.assertEqual(len(check([cell("t1",0)],[])["missing_keys"]),1)
    def test_duplicate_key_holds_instead_of_overwriting(self):
        a=[cell("t1",3)]
        self.assertEqual(check(a,a+a)["status"],"HOLD")
    def test_same_values_distinct_trials_remain_distinct(self):
        a=[cell("t1",3),cell("t2",3)]
        self.assertEqual(check(a,a)["status"],"CONSISTENT")
        self.assertEqual(len(check(a,[cell("t1",3)])["missing_keys"]),1)
    def test_different_timepoint_flagged_as_keys_not_values(self):
        a=[cell("t1",3)]
        r=check(a,[cell("t1",3,timepoint="week 24")])
        self.assertEqual((len(r["missing_keys"]),len(r["extra_keys"]),len(r["changed_keys"])),(1,1,0))
    def test_uncertain_identity_holds(self):
        a=[cell("t1",3)]
        self.assertEqual(check(a,a,identities_verified=False)["status"],"HOLD")
    def test_transformed_export_holds(self):
        a=[cell("t1",3)]
        self.assertEqual(check(a,a,unchanged_context=False)["status"],"HOLD")
    def test_numeric_representation_equivalence(self):
        self.assertEqual(check([cell("t1","3.00")],[cell("t1",3)])["status"],"CONSISTENT")
    def test_nonfinite_or_incomplete_inputs_hold(self):
        a=[cell("t1",3)]
        for value in ("NaN","Infinity",False):
            self.assertEqual(check(a,[cell("t1",value)])["status"],"HOLD")
        self.assertEqual(check(a,[cell("t1",3,unit="")])["status"],"HOLD")
    def test_empty_source_holds(self):
        self.assertEqual(check([],[])["status"],"HOLD")

if __name__ == "__main__":
    unittest.main()
