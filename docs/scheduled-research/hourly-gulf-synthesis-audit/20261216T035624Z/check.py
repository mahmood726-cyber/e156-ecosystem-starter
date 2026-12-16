# Independent arithmetic cross-check, Python standard library
import math
for a,n,c,m in [[11,363,3,92],[10,363,3,92],[9,363,3,92],[5,91,3,92],[4,91,3,92],[3,91,3,92]]:
 p,q=a/n,c/m;s=math.sqrt(1/a-1/n+1/c-1/m);d=p-q;t=math.sqrt(p*(1-p)/n+q*(1-q)/m);z=1.959963984540054
 print([round(x,12) for x in [p/q,math.exp(math.log(p/q)-z*s),math.exp(math.log(p/q)+z*s),d,d-z*t,d+z*t]])
