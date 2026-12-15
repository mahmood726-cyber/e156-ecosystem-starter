"""Synthetic test of signed vs absolute residual dispersion; not a model rerun."""
from math import sqrt
from statistics import mean, pstdev, stdev

def calculate(residuals):
    a = list(map(abs,residuals)); n=len(a)
    mae=mean(a); se_signed=pstdev(residuals)/sqrt(n); se_abs=pstdev(a)/sqrt(n)
    return mae,se_signed,se_abs,(mae-1.96*se_signed,mae+1.96*se_signed),(mae-1.96*se_abs,mae+1.96*se_abs),stdev(a)/sqrt(n)

if __name__=='__main__':
    for name, r in [('equal_magnitude_opposite_sign',[-1,1,-1,1]),('unequal_magnitude',[-1,2,-3,4]),('same_sign',[1,2,3,4])]:
        print(name,calculate(r))
    assert calculate([-1,1,-1,1])[2]==0
    assert calculate([1,2,3,4])[1]==calculate([1,2,3,4])[2]
