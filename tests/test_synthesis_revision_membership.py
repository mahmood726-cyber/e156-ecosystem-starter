"""Synthetic revision membership tests; no manuscript or correspondence data."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "revision_membership", Path(__file__).resolve().parents[1] /
    "scripts" / "synthesis_revision_membership.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def rec(ids, version="final", scope="included-display", **kwargs):
    return dict(version=version, locator="synthetic source", release="r2",
                scope=scope, ids=ids, verified=True, complete=True, **kwargs)

class RevisionMembershipTests(unittest.TestCase):
    def check(self, expected, displayed, linked=True):
        return m.revision_membership(expected, displayed, same_scope_verified=linked)
    def test_stale_included_display(self):
        a = self.check(rec(["X","Y"]), rec(["X","Y","Z"], "draft"))
        self.assertEqual((a["status"], a["unexpected"], a["analytical_impact"]),
                         ("REVIEW", ["Z"], "UNDETERMINED"))
    def test_equal_counts_do_not_imply_equal_membership(self):
        a = self.check(rec(["X","Y"]), rec(["X","Z"]))
        self.assertEqual((a["missing"],a["unexpected"]), (["Y"],["Z"]))
    def test_different_order_matches(self):
        self.assertEqual(self.check(rec(["X","Y"]),rec(["Y","X"]))["status"],"CONSISTENT")
    def test_outcome_scope_is_not_all_included_studies(self):
        self.assertEqual(self.check(rec(["X","Y"]), rec(["X"],scope="outcome-q"))["status"],"HOLD")
    def test_unknown_mapping_holds(self):
        self.assertEqual(self.check(rec(["X"]),rec(["X"]),False)["status"],"HOLD")
    def test_missing_artifact_holds(self):
        self.assertEqual(self.check(rec(["X"]),None)["status"],"HOLD")
    def test_incomplete_record_holds(self):
        self.assertEqual(self.check(rec(["X"]),{**rec(["X"]), "complete":False})["status"],"HOLD")
    def test_duplicate_ids_hold(self):
        self.assertEqual(self.check(rec(["X"]),rec(["X","X"]))["status"],"HOLD")
    def test_empty_complete_set_is_allowed(self):
        self.assertEqual(self.check(rec([]),rec([]))["status"],"CONSISTENT")
    def test_different_release_holds(self):
        self.assertEqual(self.check(rec(["X"]),{**rec(["X"]), "release":"r1"})["status"],"HOLD")
