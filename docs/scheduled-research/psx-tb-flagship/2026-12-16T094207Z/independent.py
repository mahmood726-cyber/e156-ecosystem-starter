# Independent scipy/math implementation; tested with these four count/CI tuples on 16 Dec 2026.
from scipy.stats import norm
import math
for x,n,y,m,l in [(16,137,56,137,96.6),(5,125,6,83,96.6),(27,115,56,137,95),(15,111,56,137,95)]:
 p=x/n;q=y/m;z=norm.ppf((1+l/100)/2);rd=p-q;s=math.sqrt(p*(1-p)/n+q*(1-q)/m);rr=p/q;se=math.sqrt(1/x-1/n+1/y-1/m);print(rd*100,(rd-z*s)*100,(rd+z*s)*100,rr,math.exp(math.log(rr)-z*se),math.exp(math.log(rr)+z*se))
