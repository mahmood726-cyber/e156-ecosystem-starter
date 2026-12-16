"""Descriptive endpoint-direction audit; not a pooled or ITT effect estimate."""
import csv, json
from pathlib import Path
P = Path(__file__).resolve().parent

def summarize(r):
    out = {}
    for arm in ('teer', 'control'):
        n, d, x = (int(r[f'{k}_{arm}']) for k in ('assigned','assessed','le2'))
        if not 0 <= x <= d <= n or d == 0:
            raise ValueError('invalid nested counts')
        out[arm] = dict(assigned=n, assessed=d, le2=x, gt2=d-x,
                        assessed_fraction=d/n, le2_fraction=x/d,
                        gt2_fraction=(d-x)/d, not_assessed=n-d)
    a,b=out['teer'],out['control']
    out['rr_le2_observed']=a['le2_fraction']/b['le2_fraction'] if b['le2_fraction'] else None
    out['rr_gt2_observed']=a['gt2_fraction']/b['gt2_fraction'] if b['gt2_fraction'] else None
    out['ge2_identifiable']=False
    out['human_verified']=False
    return out

if __name__ == '__main__':
    with (P/'mr_direction_v32.csv').open() as f:
        result={r['trial']:summarize(r) for r in csv.DictReader(f)}
    print(json.dumps(result, indent=2))
