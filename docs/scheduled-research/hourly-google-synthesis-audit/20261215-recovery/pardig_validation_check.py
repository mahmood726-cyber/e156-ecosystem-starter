from fractions import Fraction as F
from itertools import product
# Synthetic two-point distribution: 80% zero, 20% 10 mm/h.
prob=[F(4,5), F(1,5)]; y=[0,10]
def loss(a,power): return sum(p*abs(x-a)**power for p,x in zip(prob,y))
mean=sum(p*x for p,x in zip(prob,y)); median=0
assert mean==2 and loss(mean,2)==16 and loss(median,2)==20
assert loss(mean,1)==F(16,5) and loss(median,1)==2
assert all(loss(mean,2)<=loss(F(i,10),2) and loss(median,1)<=loss(F(i,10),1) for i in range(101))
# Station cohorts, reported in A.6 and A.10.7, not assumed nested for inference.
n=36678; m=26957
print('Conditional mean, median:',mean,median,'MSE:',loss(mean,2),loss(median,2),'MAE:',loss(mean,1),loss(median,1))
print('Cohort count difference:',n-m, 'relative to larger count:',float(F(n-m,n))*100)
# Synthetic station-average undefined CSI example, not PARDIG data.
def csi(tp,fp,fn): return F(tp,tp+fp+fn) if tp+fp+fn else None
a=[csi(1,0,0),csi(0,1,0)]; b=[csi(1,0,0),csi(0,0,0)]
def available_average(xs):
    v=[x for x in xs if x is not None]; return sum(v)/len(v)
assert available_average(a)==F(1,2) and available_average(b)==1
assert a[0]==b[0]==1
# Positive verification: two published F1 differences calculated from CSI; 2-decimal rounding.
def f1(c): return 2*c/(1+c)
for a,b,reported in [(F(37,100),F(26,100),F(13,100)),(F(12,100),F(1,100),F(19,100))]:
    diff=f1(a)-f1(b); assert abs(diff-reported)<F(1,200); print('F1 difference:',float(diff))
print('All checks passed.')