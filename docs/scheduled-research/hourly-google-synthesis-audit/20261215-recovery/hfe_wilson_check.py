"""Independent arithmetic check, not a coverage study or rerun of HFE."""
from math import comb, sqrt
from statistics import mean, stdev, NormalDist
from fractions import Fraction

def family_pass(counts):
    product=Fraction(1)
    for c in counts:
        product*=Fraction(comb(6-c,4) if 6-c>=4 else 0,comb(6,4))
    return 1-product

def wilson(p,n=136):
    z=NormalDist().inv_cdf(.975); d=1+z*z/n
    center=(p+z*z/(2*n))/d
    half=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0,center-half),min(1,center+half)

assert family_pass([1,0,0,0])==Fraction(2,3)
assert family_pass([0,0,0,0])==0 and family_pass([6,0,0,0])==1
lo,hi=wilson(1)
assert round(100*lo,1)==97.3 and round(100*hi,1)==100.0
a=[Fraction(2,3)]*136
b=[Fraction(1)]*90+[Fraction(0)]*45+[Fraction(2,3)]
assert mean(a)==mean(b)==Fraction(2,3)
assert stdev(a)==0 and stdev(b)>0
print('Ceiling Wilson 95%:',[round(x*100,6) for x in (lo,hi)])
print('Synthetic same-mean Wilson 95%:',[round(x*100,6) for x in wilson(2/3)])
print('Synthetic empirical family mean SE, percentage points:',*[round(100*stdev(x)/sqrt(len(x)),6) for x in (a,b)])
print('All assertions passed')