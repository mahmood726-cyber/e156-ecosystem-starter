"""Independent aggregate-data replay. Not an AllMeta run or MAIC reproduction."""
from pathlib import Path
import csv
from scipy.stats import chi2_contingency
from statsmodels.stats.proportion import confint_proportions_2indep, proportion_confint
with (Path(__file__).parent/'advance-table2.csv').open() as f:
    for r in csv.DictReader(f):
        x,n,y,m=map(int,[r['active_events'],r['active_n'],r['placebo_events'],r['placebo_n']])
        rd=100*(x/n-y/m)
        lo,hi=[100*v for v in confint_proportions_2indep(x,n,y,m,method='newcomb',compare='diff')]
        p=chi2_contingency([[x,n-x],[y,m-y]],correction=True).pvalue
        # Allow 0.05 pp display rounding plus 0.005 pp prior rounding to two decimals.
        # EMA p54 prints -34.45 and -7.94; paper rounds these again.
        assert abs(rd-float(r['published_rd_pp'])) <= .055001
        assert abs(lo-float(r['published_ci_lo_pp'])) <= .055001
        assert abs(hi-float(r['published_ci_hi_pp'])) <= .055001
        assert abs(p-float(r['published_p'])) <= (.0050001 if r['scenario'].startswith('Composite') else .0000501)
        print(r['scenario'], f'RD={rd:.5f} pp; CI [{lo:.5f}, {hi:.5f}]; p={p:.8f}', 'arm Wilson CIs',*[tuple(100*v for v in proportion_confint(a,b,method='wilson')) for a,b in [(x,n),(y,m)]])
