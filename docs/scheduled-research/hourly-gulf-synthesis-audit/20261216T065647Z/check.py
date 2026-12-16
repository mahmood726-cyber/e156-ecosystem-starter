import math,json
for label,a,c in [('primary',717,751),('study',732,766)]:
 n=3049;rr=a/c;se=math.sqrt(1/a+1/c-2/n);rd=(a-c)/n;sd=math.sqrt((a/n)*(1-a/n)/n+(c/n)*(1-c/n)/n)
 print(label,100*a/n,100*c/n,rr,math.exp(math.log(rr)-1.96*se),math.exp(math.log(rr)+1.96*se),1000*rd,1000*(rd-1.96*sd),1000*(rd+1.96*sd))
