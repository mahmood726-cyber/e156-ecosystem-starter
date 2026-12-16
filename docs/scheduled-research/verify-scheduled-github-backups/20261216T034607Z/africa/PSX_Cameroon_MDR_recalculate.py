import math, csv
from pathlib import Path
rows={'new':[('Bercion 1995',3,516),('Kuaban 1998',6,437),('Noeske 1998',6,436),('Assam-Assam 2009',2,13),('Koro 2009',6,437),('Kuaban 2010',6,426),('Sidze 2011',4,517),('Pefure-Yone 2012',2,46),('Abanda 2016',7,79),('Mbuh 2017_1',19,435),('Mbuh 2017_2',0,3)],'previous':[('Kuaban 1997',27,566),('Kuaban 1998',17,129),('Noeske 1998',17,124),('Assam-Assam 2009',3,19),('Noeske 2009',26,216),('Kuaban 2010',2,19),('Sidze 2011',2,59),('Abanda 2016',42,169),('Mbuh 2017_1',67,123),('Mbuh 2017_2',0,45)]}
def dl(a):
    y=[]; v=[]
    for _,x,n in a:
        c=.5 if x==0 or x==n else 0
        y.append(math.log((x+c)/(n-x+c)));v.append(1/(x+c)+1/(n-x+c))
    w=[1/t for t in v]; m=sum(i*j for i,j in zip(w,y))/sum(w); q=sum(i*(j-m)**2 for i,j in zip(w,y)); t=max(0,(q-len(a)+1)/(sum(w)-sum(i*i for i in w)/sum(w))); w=[1/(i+t) for i in v]; m=sum(i*j for i,j in zip(w,y))/sum(w); se=math.sqrt(1/sum(w)); inv=lambda x:100/(1+math.exp(-x)); return tuple(round(inv(x),3) for x in (m,m-1.96*se,m+1.96*se))
def scenario(a,g):
    return [(s,x,130 if g=='new' and s=='Assam-Assam 2009' else 98 if g=='previous' and s=='Kuaban 1997' else n) for s,x,n in a if s!='Mbuh 2017_1']
if __name__=='__main__':
    for g,a in rows.items():
        print(g,'published inputs',sum(n for _,_,n in a),dl(a),'illustrative',sum(n for _,_,n in scenario(a,g)),dl(scenario(a,g)))
    with Path(__file__).with_name('PSX_Cameroon_MDR_inputs.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['group','study','events','total','scenario']);
        for g,a in rows.items():
            for key,b in [('published_figure',a),('illustrative',scenario(a,g))]:
                w.writerows((g,s,x,n,key) for s,x,n in b)
