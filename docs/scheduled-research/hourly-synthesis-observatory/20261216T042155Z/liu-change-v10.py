from scipy.stats import t
from itertools import product
from math import sqrt
def calc(a,b,s1,s2,equal=False):
    n1,n2=35,37
    v1,v2=s1*s1/n1,s2*s2/n2
    if equal:
        df=n1+n2-2
        se=sqrt(((n1-1)*s1*s1+(n2-1)*s2*s2)/df*(1/n1+1/n2))
    else:
        df=(v1+v2)**2/(v1*v1/(n1-1)+v2*v2/(n2-1))
        se=sqrt(v1+v2)
    d=a-b
    q=t.ppf(.975,df)
    return d,se,df,d-q*se,d+q*se,2*t.sf(abs(d/se),df)
for equal in [False,True]:
    print(equal,calc(2.39,2.64,1.53,1.26,equal))
    ps=[calc(*x,equal)[-1] for x in product(*[(a-.005,a+.005) for a in [2.39,2.64,1.53,1.26]])]
    print(min(ps),max(ps))
