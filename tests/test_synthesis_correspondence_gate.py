import sys
import unittest
from pathlib import Path
from dataclasses import replace
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from synthesis_correspondence_gate import RoutingInput, recommend_route


class TestAdvisoryRouting(unittest.TestCase):
    def setUp(self):
        self.base = RoutingInput(True, True, journal_route_verified=True)

    def test_routine_author_first(self):
        self.assertEqual(recommend_route(self.base), "author_only")

    def test_allowed_direct_journal_copy(self):
        self.assertEqual(recommend_route(replace(self.base, author_first=False)),
                         "author_and_journal")

    def test_no_guessed_journal_route(self):
        self.assertEqual(recommend_route(replace(self.base, author_first=False,
                         journal_route_verified=False)), "author_only")

    def test_insufficient_evidence(self):
        self.assertEqual(recommend_route(replace(self.base, source_supported=False)), "hold")

    def test_opt_out_overrides_urgency(self):
        self.assertEqual(recommend_route(replace(self.base, opted_out=True,
                         urgent_manual_review=True)), "hold")

    def test_prior_contact_waits(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         days_since_author_attempt=13)), "wait")

    def test_elapsed_wait_requires_manual_review(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         days_since_author_attempt=14)), "manual_editorial_review")

    def test_reply_awaiting_source_recheck(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         author_replied=True, days_since_author_attempt=30)), "wait")

    def test_rechecked_unresolved_reply(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         author_replied=True, unresolved_reply=True, days_since_author_attempt=3)),
                         "manual_editorial_review")

    def test_custom_waiting_interval(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         days_since_author_attempt=14, waiting_days=21)), "wait")

    def test_author_bounce_is_not_author_resend(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         author_bounced=True)), "manual_editorial_review")

    def test_editor_already_contacted(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         author_bounced=True, editor_already_contacted=True)), "wait")

    def test_resolved(self):
        self.assertEqual(recommend_route(replace(self.base, resolved=True)), "closed")

    def test_unverified_author(self):
        self.assertEqual(recommend_route(replace(self.base, author_verified=False)), "hold")

    def test_no_verified_route_after_wait(self):
        self.assertEqual(recommend_route(replace(self.base, duplicate_or_prior_contact=True,
                         journal_route_verified=False, days_since_author_attempt=14)), "hold")

    def test_invalid_time(self):
        with self.assertRaises(ValueError):
            recommend_route(replace(self.base, days_since_author_attempt=-1))


if __name__ == "__main__":
    unittest.main()
