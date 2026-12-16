"""Candidate-only gate. Verifies supplied source bytes, not authenticity or human review."""
from hashlib import sha256
from datetime import date
import re
from source_version_gate_v33 import classify as classify_v33


def valid_bytes(meta, raw):
    digest = meta.get('sha256')
    return (isinstance(raw, bytes) and bool(raw)
            and isinstance(digest, str) and re.fullmatch(r'[a-f0-9]{64}', digest)
            and sha256(raw).hexdigest() == digest)


def classify(record, original_bytes=None, current_bytes=None):
    result = classify_v33(record)
    if not result.endswith('_candidate'):
        return result
    original, current = record['original'], record['current']
    if not valid_bytes(original, original_bytes) or not valid_bytes(current, current_bytes):
        return 'hold_source_bytes_unverified'
    try:
        old_date = date.fromisoformat(original['version_date'])
        new_date = date.fromisoformat(current['version_date'])
        if new_date < old_date:
            return 'hold_version_order'
    except (ValueError, KeyError, TypeError):
        return 'hold_version_date_unverified'
    if original_bytes == current_bytes and record['comparison'] == 'corrected':
        return 'hold_identical_bytes_claimed_correction'
    evidence = record.get('check_evidence') or {}
    for key in ('publisher_notices', 'corrected_figure_or_table', 'supplements', 'registry_history'):
        item = evidence.get(key) or {}
        if not isinstance(item.get('locator'), str) or not item['locator'].strip():
            return 'hold_check_evidence_missing'
        if not isinstance(item.get('rationale'), str) or not item['rationale'].strip():
            return 'hold_check_evidence_missing'
    return result
