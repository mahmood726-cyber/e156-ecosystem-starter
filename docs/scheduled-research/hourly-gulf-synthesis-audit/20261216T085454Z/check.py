from math import log,exp,sqrt
from statistics import NormalDist
z=NormalDist().inv_cdf(.975)
v1=[3,4,2,1,3]; v2=[4,3,2,3,1]; order=[1,0,2,4,3]; v3=[3,4,2,1,3]; ema=[3,3,2,1,3]
assert [v2[order.index(i)] for i in range(5)] == v1 == v3
assert sum(v3)==13 and sum(ema)==12
assert sum(x!=y for x,y in zip(v2,v3))==4
for a in [10,9]:
 b,c,d=363,3,92
 r=(a/b)/(c/d); se=sqrt(1/a-1/b+1/c-1/d)
 print(a,r,exp(log(r)-z*se),exp(log(r)+z*se),1000*(a/b-c/d))
