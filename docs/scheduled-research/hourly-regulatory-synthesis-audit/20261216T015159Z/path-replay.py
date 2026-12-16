"""Independent PATH Table 2 reproduction; no AllMeta or individual data."""
import csv, math
from pathlib import Path
from fractions import Fraction
from math import comb
def C(n,k):
    return comb(n,k) if 0 <= k <= n else 0
def fisher(a,n,b,m):
    return Fraction(sum(C(n,i)*C(m,a+b-i) for i in range(max(0,a+b-m),a+1)),C(n+m,a+b))
def trend(ns,xs):
    k=sum(xs); obs=xs[1]+2*xs[2]
    return Fraction(sum(C(ns[0],i)*C(ns[1],j)*C(ns[2],k-i-j) for i in range(ns[0]+1) for j in range(ns[1]+1) if 0<=k-i-j<=ns[2] and j+2*(k-i-j)<=obs),C(sum(ns),k))
def wilson(a,n):
    z=1.959963984540054; p=a/n; d=1+z*z/n
    mid=(p+z*z/(2*n))/d
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return mid-half,mid+half
with (Path(__file__).parent/"path-table2.csv").open() as f:
    for row in csv.reader(f):
        if row[0]=="analysis": continue
        label=row[0]; p,np,l,nl,h,nh=map(int,row[1:])
        print(label, "trend", float(trend([np,nl,nh],[p,l,h])), "Fisher", [float(fisher(l,nl,p,np)),float(fisher(h,nh,p,np)),float(fisher(h,nh,l,nl))], "RD", [l/nl-p/np,h/nh-p/np,h/nh-l/nl], "Wilson", [wilson(a,n) for a,n in [(p,np),(l,nl),(h,nh)]])
assert round(float(trend([57,57,58],[36,22,19])),4)==.0007
assert 36+22+19==77 and 32+19+11==62
