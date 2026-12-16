import math
for a,b in [[1265,1197],[717,751],[345,281],[20,20],[233,193],[9,12],[255,224],[732,766]]:
 n=3049;r=a/b;s=math.sqrt(1/a+1/b-2/n);d=(a-b)/n;sd=math.sqrt((a/n)*(1-a/n)/n+(b/n)*(1-b/n)/n)
 print(a,b,r,math.exp(math.log(r)-1.96*s),math.exp(math.log(r)+1.96*s),d*100,(d-1.96*sd)*100,(d+1.96*sd)*100)
