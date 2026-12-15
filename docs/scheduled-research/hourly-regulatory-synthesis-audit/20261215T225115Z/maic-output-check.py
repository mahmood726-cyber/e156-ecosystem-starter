from math import sqrt,erfc
for md,lo,hi in [(-1.01,-1.81,-.21),(-.88,-1.72,-.04)]:
    se=(hi-lo)/(2*1.959963984540054)
    print(md,se,erfc(abs(md/se)/sqrt(2)))
print(84/96,sqrt(96/84-1))
