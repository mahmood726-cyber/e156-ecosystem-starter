"""Advisory correspondence routing: no network, email, or automatic escalation."""
from dataclasses import dataclass
from typing import Literal

Route = Literal["hold", "author_only", "author_and_journal", "wait",
                "manual_editorial_review", "closed"]


@dataclass(frozen=True)
class RoutingInput:
    source_supported: bool
    author_verified: bool
    journal_route_verified: bool = False
    author_first: bool = True
    opted_out: bool = False
    duplicate_or_prior_contact: bool = False
    author_bounced: bool = False
    editor_already_contacted: bool = False
    author_replied: bool = False
    unresolved_reply: bool = False  # only after independent source recheck
    resolved: bool = False
    days_since_author_attempt: int = 0
    waiting_days: int = 14
    urgent_manual_review: bool = False


def recommend_route(record: RoutingInput) -> Route:
    """Return a recommendation for human review, never permission to send.

    'author_first' records the applicable journal/publisher preference, not a
    universal publisher policy. Waiting intervals are configurable.
    """
    if record.days_since_author_attempt < 0 or record.waiting_days < 0:
        raise ValueError("waiting interval and elapsed days cannot be negative")
    if record.resolved:
        return "closed"
    if not record.source_supported or record.opted_out:
        return "hold"
    if record.editor_already_contacted:
        return "wait"  # do not send a duplicate escalation
    if record.urgent_manual_review:
        return "manual_editorial_review" if record.journal_route_verified else "hold"
    if record.duplicate_or_prior_contact:
        if record.author_bounced:
            # Never work around a rejected address by resending automatically.
            return "manual_editorial_review" if record.journal_route_verified else "hold"
        if record.author_replied:
            if not record.unresolved_reply:
                return "wait"  # reply not yet adjudicated or closed
            return "manual_editorial_review" if record.journal_route_verified else "hold"
        if record.days_since_author_attempt < record.waiting_days:
            return "wait"
        # Unanswered or substantively unresolved enquiries may be assessed
        # by a reviewer after the applicable waiting period, not auto-sent.
        return "manual_editorial_review" if record.journal_route_verified else "hold"
    if not record.author_verified:
        return "hold"
    if record.author_first or not record.journal_route_verified:
        return "author_only"
    return "author_and_journal"
