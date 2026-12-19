"""Independent summary-level check. Not AllMeta or a fitted Cox model."""
import math,itertools
h,l,u=.269,.138,.523
def p(h,l,u):
    se=(math.log(u)-math.log(l))/(2*1.959963984540054)
    return math.erfc(abs(math.log(h))/se/math.sqrt(2))
corners=[p(*x) for x in itertools.product([h-.0005,h+.0005],[l-.0005,l+.0005],[u-.0005,u+.0005])]
assert round(p(h,l,u),4)==.0001
assert round(min(corners),4)==round(max(corners),4)==.0001
print("p",p(h,l,u),"rounding range",min(corners),max(corners))
print("crude event fractions",13/48,32/47,"difference",13/48-32/47)
