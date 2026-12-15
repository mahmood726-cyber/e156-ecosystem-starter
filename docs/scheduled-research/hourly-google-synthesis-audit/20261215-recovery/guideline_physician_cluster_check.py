"""Synthetic allocation sensitivity; NOT a reconstruction of actual physician data."""
from math import sqrt
N=[95,52,53]; K=[21,7,4]; G=9
# Fixed near-balanced physician assignments, rotated across strata.
caps=[[n//G + int((i-offset)%G < n%G) for i in range(G)] for n,offset in zip(N,[0,5,3])]
def allocate(concentrated):
    out=[]
    for h,(c,k) in enumerate(zip(caps,K)):
        a=[0]*G
        for _ in range(k):
            eligible=[i for i in range(G) if a[i]<c[i]]
            i=min(eligible) if concentrated else min(eligible,key=lambda i:(a[i]/c[i],(i-h*3)%G))
            a[i]+=1
        out.append(a)
    return out
p=[k/n for k,n in zip(K,N)]
naive=sqrt(sum(n*q*(1-q) for n,q in zip(N,p)))/sum(N)
def cluster_se(a):
    score=[sum(a[h][i]-caps[h][i]*p[h] for h in range(3)) for i in range(G)]
    return sqrt(G/(G-1)*sum(s*s for s in score))/sum(N)
for label,c in [('diffuse',False),('concentrated',True)]:
    a=allocate(c)
    assert [sum(row) for row in a]==K
    assert all(0<=x<=cap for row,cr in zip(a,caps) for x,cap in zip(row,cr))
    print(label, 'unchanged counts:',a,'cluster SE:',cluster_se(a),'scenario SE:',naive)
assert cluster_se(allocate(True))>naive>cluster_se(allocate(False))
print('Same published strata; total unchanged',sum(K), '/',sum(N))
print('Physician capacities:',caps)