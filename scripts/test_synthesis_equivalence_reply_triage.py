"""Synthetic bookkeeping tests for the equivalence wording response-review guidance.

These tests exercise reviewer-attested records, not clinical truth or email authenticity.
Run: python scripts/test_synthesis_equivalence_reply_triage.py
"""
import unittest
from synthesis_v13_checks import feedback_recheck


def example(**changes):
    record = {
        "claim_id": "synthetic-01",
        "original_claim_reference": "synthetic question",
        "reply_reference": "synthetic response",
        "original_claim_reviewed": True,
        "reply_reviewed": True,
        "same_claim_verified": True,
        "original_item_kind": "CLARIFICATION_REQUEST",
        "outcome": "EXPLANATION_SUPPORTED",
        "sources_rechecked": True,
        "counterevidence_checked": True,
        "source_version": "synthetic current version",
        "source_locator": "synthetic results and methods",
        "recheck_reference": "synthetic comparison",
        "calculation_kind": "NOT_NEEDED",
    }
    record.update(changes)
    return feedback_recheck(record)


class EquivalenceReplyTriage(unittest.TestCase):
    def test_descriptive_clarification_not_error(self):
        r = example()
        self.assertEqual(r["status"], "RECONCILED")
        self.assertEqual(r["feedback_outcome"], "RESOLVED_ENQUIRY")

    def test_no_source_recheck_stays_hold(self):
        self.assertEqual(example(sources_rechecked=False)["status"], "HOLD")

    def test_unresolved_margin_stays_hold(self):
        self.assertEqual(example(outcome="UNRESOLVED")["status"], "HOLD")

    def test_refuted_actual_allegation_not_clarification(self):
        r = example(original_item_kind="ERROR_ALLEGATION")
        self.assertEqual(r["feedback_outcome"], "FALSE_POSITIVE_RECORDED")

    def test_formal_claim_concern_needs_review(self):
        r = example(original_item_kind="ERROR_ALLEGATION", outcome="CONCERN_PERSISTS")
        self.assertEqual(r["status"], "READY_FOR_INDEPENDENT_REVIEW")

    def test_method_discussion_not_error(self):
        self.assertEqual(example(outcome="METHODOLOGICAL_DISCUSSION")["status"], "DISCUSSION")


if __name__ == "__main__":
    unittest.main()
