"""Conservative classification of a historical discrepancy; never releases science."""

def classify(record):
    original = record.get('original') or {}
    current = record.get('current') or {}
    if not original.get('version_id') or not current.get('version_id') or original['version_id'] == current['version_id']:
        return 'hold_missing_distinct_provenance'
    if not original.get('locator') or not current.get('locator'):
        return 'hold_missing_locator'
    checks = record.get('checks') or {}
    required = ('publisher_notices','corrected_figure_or_table','supplements','registry_history')
    if any(checks.get(k) not in ('checked','documented_not_applicable') for k in required):
        return 'hold_version_check_incomplete'
    if current.get('access') != 'direct_authoritative' or not current.get('version_date') or not current.get('sha256'):
        return 'hold_current_version_unverified'
    if record.get('comparison') == 'corrected':
        return 'resolved_historical_candidate'
    if record.get('comparison') == 'persists':
        return 'current_discrepancy_candidate'
    return 'hold_comparison_unresolved'
