from fractions import Fraction as F
from math import isclose
w,c=643,641
aw,ac=590,568
ew,ec=26,22
r=[F(ew+i,w)-F(ec+j,c) for i in range(w-aw+1) for j in range(c-ac+1)]
checks={'observed':isclose(float(F(ew,aw)-F(ec,ac)),0.005335402243972311,abs_tol=1e-12),'min':isclose(float(min(r)),-0.10777046945019325,abs_tol=1e-12),'max':isclose(float(max(r)),0.08854021345923821,abs_tol=1e-12),'neither':isclose(float(F(ew,w)-F(ec,c)),0.006114085932022041,abs_tol=1e-12),'both':isclose(float(F(ew+w-aw,w)-F(ec+c-ac,c)),-0.02534434192297709,abs_tol=1e-12),'enumeration':len(r)==3996}
print(checks);assert all(checks.values())
print('MRI evaluable / randomized:',float(F(aw+ac,w+c)))
print('MRI evaluable / randomized minus indexed deaths:',float(F(aw+ac,w+c-17)))
print('implied denominator if same numerator and 97.4% rounded:',[n for n in range(1158,1285) if round(100*1158/n,1)==97.4])
print('reported all-stroke RR reversed:',1/.72,1/2.25,1/.23)
