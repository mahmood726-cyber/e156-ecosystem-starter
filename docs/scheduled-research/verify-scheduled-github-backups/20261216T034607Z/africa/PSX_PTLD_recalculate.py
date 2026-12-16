import csv, math, pathlib
rows=list(csv.DictReader(open(pathlib.Path(__file__).with_name('PSX_PTLD_figure2.csv'))))
def dl(data):
    y=[float(r['estimate']) for r in data]; v=[((float(r['upper'])-float(r['lower']))/3.92)**2 for r in data]
    w=[1/x for x in v]; sw=sum(w); m=sum(a*b for a,b in zip(w,y))/sw
    q=sum(a*(b-m)**2 for a,b in zip(w,y)); c=sw-sum(a*a for a in w)/sw
    t=max(0,(q-len(y)+1)/c); w=[1/(x+t) for x in v]; m=sum(a*b for a,b in zip(w,y))/sum(w); se=math.sqrt(1/sum(w))
    return m,m-1.96*se,m+1.96*se,t,100*max(0,(q-len(y)+1)/q)
print('Printed inputs:',dl(rows))
new=[r.copy() for r in rows]; p=200/219*100; se=100*math.sqrt((p/100)*(1-p/100)/219)
new[5].update(estimate=p,lower=p-1.96*se,upper=p+1.96*se)
print('Mpagama substitution:',dl(new))
print('Exclude Mpagama:',dl([r for i,r in enumerate(rows) if i!=5]))
print('Total figure participants:',sum(int(r['total']) for r in rows))
print('Pairwise approximate p:',math.erfc(abs(54.99-38.12)/math.hypot((78.20-31.77)/3.92,(48.97-27.28)/3.92)/math.sqrt(2)))
