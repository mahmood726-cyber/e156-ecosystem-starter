"""PSX-MAL-01: EFFORT reporting audit, NOT clinical analysis or replacement CIs.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13215974/ Table 3 and adjacent Results.
"""
from math import sqrt
from statistics import NormalDist
import json

LEVEL = 0.9755
ROWS = [('high-dose PQ', 24, 56, 43, 29, 58),
        ('TQ', 16, 72, 22, 13, 15),
        ('low-dose PQ', 13, 38, 34, 20, 52)]


def wilson(x, n, level):
    if not 0 <= x <= n or n <= 0 or not 0 < level < 1:
        raise ValueError('invalid binomial input')
    p = x / n
    z = NormalDist().inv_cdf((1 + level) / 2)
    den = 1 + z*z/n
    c = (p + z*z/(2*n))/den
    d = z*sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return c-d, c+d


def audit():
    rows = []
    for arm, x, n, point, lo, hi in ROWS:
        w = wilson(x, n, LEVEL)
        rounded = [round(100*v) for v in w]
        rows.append(dict(arm=arm, events=x, total_events=n, printed=[point, lo, hi],
                         contains_point=lo <= point <= hi,
                         wilson_diagnostic_percent=[100*v for v in w],
                         rounded_diagnostic=rounded,
                         matches_printed_bounds=rounded == [lo, hi]))
    paired = dict(overall=771, g6pd_ge6=609, g6pd_lt6=121,
                  subgroup_total=609+121, difference=771-609-121,
                  baseline_group_total=818+142, randomized=960)
    checks = [all(round(100*r['events']/r['total_events']) == r['printed'][0] for r in rows),
              [r['contains_point'] for r in rows] == [True, False, True],
              [r['matches_printed_bounds'] for r in rows] == [True, False, True],
              rows[1]['rounded_diagnostic'] == [13, 35],
              paired['baseline_group_total'] == paired['randomized'],
              paired['difference'] == 41]
    assert all(checks)
    return dict(status='HOLD; arithmetic diagnostic only; event independence not established',
                level=LEVEL, rows=rows, paired_hb=paired, checks_passed=sum(checks),
                checks_total=len(checks))


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
