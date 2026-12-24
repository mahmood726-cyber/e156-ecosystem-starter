"""Experimental source-to-export reconciliation for already adjudicated identities.

No source extraction, fuzzy matching, correction, merge or published-error verdict.
Only compare exact, human-confirmed keys in a declared unchanged export context.
Numbers are decimal strings or integers; None denotes an explicit missing value.
"""
from decimal import Decimal, InvalidOperation

KEY_FIELDS = ("trial_id", "arm_or_contrast", "outcome", "timepoint", "component", "unit")


def _index(rows):
    indexed = {}
    for row in rows:
        if not isinstance(row, dict) or "value" not in row:
            raise ValueError("missing cell or value")
        key = tuple(row.get(field) for field in KEY_FIELDS)
        if any(not isinstance(x, str) or not x.strip() for x in key):
            raise ValueError("incomplete cell identity")
        if key in indexed:
            raise ValueError("duplicate cell identity")
        val = row["value"]
        if val is not None:
            if isinstance(val, bool) or not isinstance(val, (str, int)):
                raise ValueError("use an exact decimal string or integer")
            try:
                val = Decimal(val)
            except InvalidOperation as exc:
                raise ValueError("invalid decimal value") from exc
            if not val.is_finite():
                raise ValueError("nonfinite decimal value")
        indexed[key] = val
    return indexed


def reconcile(source, export, *, identities_verified=False, unchanged_context=False):
    """Return review flags for missing, new and changed keys; never auto-correct.

    Context confirmation means same population, estimand, model, data version and
    displayed precision. Deliberate rounding/transforms or uncertain identity
    require a separate reconciliation, not a numeric contradiction.
    """
    if identities_verified is not True or unchanged_context is not True:
        return {"status": "HOLD", "reason": "identity or export context unverified"}
    try:
        src, dst = _index(source), _index(export)
    except (TypeError, ValueError) as exc:
        return {"status": "HOLD", "reason": str(exc)}
    if not src:
        return {"status": "HOLD", "reason": "empty source set"}
    missing = sorted(src.keys() - dst.keys())
    extra = sorted(dst.keys() - src.keys())
    changed = sorted(k for k in src.keys() & dst.keys() if src[k] != dst[k])
    return {"status": "REVIEW" if missing or extra or changed else "CONSISTENT",
            "missing_keys": missing, "extra_keys": extra, "changed_keys": changed}
