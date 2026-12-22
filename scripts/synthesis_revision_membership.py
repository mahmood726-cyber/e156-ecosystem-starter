"""Experimental caller-verified membership comparison for revision sweeps."""
from collections.abc import Mapping

def revision_membership(expected, displayed, *, same_scope_verified=False):
    """Compare two *complete* canonical ID sets from the same intended release.

    Records: version, locator, release, scope, ids (list of unique nonblank
    strings), verified, complete. The scopes must identify the same specific
    included-study display or outcome analysis, not the entire review versus
    a single outcome. Different artifact versions are allowed (stale artifacts
    are the use case); a caller must establish the intended release and scope.
    This does not authenticate sources, adjudicate eligibility, or establish
    analytical impact.
    """
    def answer(status, **kwargs):
        return {"status": status, "analytical_impact": "UNDETERMINED", **kwargs}

    if same_scope_verified is not True:
        return answer("HOLD", reason="scope or intended release not independently mapped")
    for record in (expected, displayed):
        if not isinstance(record, Mapping):
            return answer("HOLD", reason="missing evidence record")
        if record.get("verified") is not True or record.get("complete") is not True:
            return answer("HOLD", reason="incomplete or unverified record")
        if any(not isinstance(record.get(k), str) or not record[k].strip()
               for k in ("version", "locator", "release", "scope")):
            return answer("HOLD", reason="missing artifact identity")
        ids = record.get("ids")
        if not isinstance(ids, list) or any(not isinstance(i, str) or not i.strip()
                                          or i != i.strip() for i in ids):
            return answer("HOLD", reason="invalid ID ledger")
        if len(ids) != len(set(ids)):
            return answer("HOLD", reason="duplicate IDs or unresolved unit mapping")
    if any(expected[k] != displayed[k] for k in ("release", "scope")):
        return answer("HOLD", reason="different intended release or scope")
    a, b = set(expected["ids"]), set(displayed["ids"])
    missing, unexpected = sorted(a-b), sorted(b-a)
    return answer("REVIEW" if missing or unexpected else "CONSISTENT",
                  missing=missing, unexpected=unexpected,
                  expected_locator=expected["locator"], displayed_locator=displayed["locator"],
                  expected_version=expected["version"], displayed_version=displayed["version"])
