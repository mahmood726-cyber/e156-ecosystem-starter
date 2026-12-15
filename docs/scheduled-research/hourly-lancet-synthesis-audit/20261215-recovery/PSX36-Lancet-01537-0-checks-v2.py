from math import sqrt
from statistics import NormalDist
from scipy.stats import fisher_exact, chi2_contingency
from fractions import Fraction
p,q=Fraction(2,235),Fraction(15,241)
d=float(p-q); se=sqrt(float(p*(1-p)/235+q*(1-q)/241))
for c in [.95,.99]:
 z=NormalDist().inv_cdf((1+c)/2); print(c,[round(100*x,4) for x in (d,d-z*se,d+z*se)])
print('Fisher',fisher_exact([[2,233],[15,226]]).pvalue,'Pearson',chi2_contingency([[2,233],[15,226]],correction=False).pvalue)
print('missing',2/940*100,26/964*100,28/1904*100)
print('threshold checks',28/1904<.05,26/964<.05)
print('injection arithmetic',480-461,2282-2264)
