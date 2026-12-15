"""Independent summary-level reconciliation; not a MAIC or economic model refit."""
import csv, math
from pathlib import Path
from itertools import product
rows=list(csv.DictReader(Path(__file__).with_name('itc.csv').open()))
for r in rows:
    m,l,h,p=map(float,(r['md'],r['lower'],r['upper'],r['published_p']))
    pval=lambda m,l,h: math.erfc(abs(m)/((h-l)/3.92)/math.sqrt(2))
    # Allow rounding to 2 decimals in all 3 fields and 3 decimals in p.
    # Search a grid including almost-open boundaries. This finds a witness,
    # not a fitted or recovered unrounded result.
    offsets=[-.004999]+[k/10000 for k in range(-49,50)]+[.004999]
    witness=None
    for a,b in product(offsets,repeat=2):
        ll,hh=l+a,h+b
        mm=(ll+hh)/2
        pp=pval(mm,ll,hh)
        if abs(mm-m)<.005 and abs(pp-p)<.0005:
            witness=(mm,ll,hh,pp);break
    assert witness is not None, r['comparison']
    print(f"{r['comparison']}: p from rounded inputs={pval(m,l,h):.8f}; compatible symmetric-Wald witness={tuple(round(v,8) for v in witness)}")
from decimal import Decimal as D
stable=D(76)/D(125)
remission=stable*D('.452')*D('.310')
return_active=(1-D('.7938'))/2
assert stable==D('.608') and remission.quantize(D('.0001'))==D('.0852') and return_active==D('.1031')
print(f"stable={stable}; remission={remission}; return to active (published linear conversion)={return_active}")
for name,vals in [('baseline',['0','42.1','51.8','5.5','.6']),('Ig-refractory',['0','27.4','58.5','9.8','4.3']),('post-response',['19.8','54.2','24','2.1','0'])]:
    s=sum(map(D,vals)); assert abs(s-100)<=D('.25');print(f'{name} displayed total={s}% (compatible with 0.1 pp rounding)')
assert 45*2==90
print('45 years = 90 six-month cycles. No transition matrices or hidden inputs inferred.')
