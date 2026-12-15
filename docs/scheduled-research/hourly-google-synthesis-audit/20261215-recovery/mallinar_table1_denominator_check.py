from fractions import Fraction
from itertools import product
# Numeric transcription: Mallinar et al., Table 1, arXiv v2 and journal version.
rows = [
['59.18','75.16','59.15','42.47','69.42','74.00','68.84','66.00'],
['69.11','86.27','67.68','52.74','75.19','75.00','72.86','80.00'],
['70.19','85.62','71.34','52.74','77.44','79.00','76.38','78.00'],
['77.54','93.46','81.10','56.85','82.21','80.00','81.41','86.00'],
['75.16','93.46','80.49','50.00','80.95','80.00','81.41','81.00'],
['74.73','87.58','81.71','53.42','78.70','83.00','77.39','77.00']]
printed=[399,100,199,100,570,199,198,173]
preprint=[463,153,164,146,399,100,199,100]
def feasible(p,n):
    p=Fraction(p)
    k=round(p*n/100)
    return k if abs(Fraction(100*k,n)-p)<=Fraction(1,200) else None

def check(ns):
    return sum(feasible(p,n) is not None for r in rows for p,n in zip(r,ns))
print('Journal:',check(printed),'/48; preprint:',check(preprint),'/48')
assert check(preprint)==48
for row in rows:
    k=[feasible(p,n) for p,n in zip(row,preprint)]
    assert k[0]==sum(k[1:4]) and k[4]==sum(k[5:8])
    print(k)
# Exhaustive exact integer-feasibility search (bounded to largest reported cohort).
cols=list(zip(*rows))
candidates=[[n for n in range(1,571) if all(feasible(p,n) is not None for p in col)] for col in cols]
print('Candidates:',candidates)
for start in (0,4):
    valid=[x for x in product(*candidates[start:start+4]) if x[0]==sum(x[1:]) and all(feasible(r[start],x[0])==sum(feasible(r[start+i],x[i]) for i in (1,2,3)) for r in rows)]
    print('Consistent denominators:',valid)
    assert valid==[tuple(preprint[start:start+4])]
print('All tests passed.')