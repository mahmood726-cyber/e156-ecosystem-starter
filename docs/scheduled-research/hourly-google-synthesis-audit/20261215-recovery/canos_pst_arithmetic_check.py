from fractions import Fraction as F

def bounds(a,b,step):
    a,b,h=F(a),F(b),F(step)/2
    assert b>h and a>h
    return (a-h)/(b+h),(a+h)/(b-h)

lo,hi=bounds('5.32','0.08','.01')
assert F('5.32')/F('.08')==F('66.5')
assert hi==71 and hi<F('75.5')
print('Speedup:',66.5,'rounding bounds:',float(lo),float(hi),'reported:',76)
lo,hi=bounds('140.9','146.0','.1')
rel_lo,rel_hi=100*(1-hi),100*(1-lo)
assert rel_hi<F('5.05')
assert F('146.0')-F('140.9')==F('5.1')
print('Relative LLmax reduction:',float(100*(1-F('140.9')/F('146.0'))),'rounding bounds:',float(rel_lo),float(rel_hi))
for a,b,expected in [('15.35','10.55',31),('24.19','19.05',21)]:
    r=100*(1-F(b)/F(a)); assert round(r)==expected; print('Positive control:',float(r),'rounds to',expected)
print('All exact arithmetic assertions passed. No raw run-level results tested.')