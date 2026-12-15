"""Independent baseline replay only. Source: Zoa et al. Figs 2-4, DOI 10.1371/journal.pgph.0004387. No independence or primary-source validity implied."""
import csv, math
from pathlib import Path
import numpy as np
base=Path(__file__).parent
rows=list(csv.DictReader((base/'PSX36-Africa-10.1371-journal.pgph.0004387-forest-v02.csv').open()))
def replay(rows,measure):
    x=np.array([[int(r[k]) for k in ('a','n','b','m')] for r in rows],dtype=float)
    assert np.all(x[:,0]<=x[:,1]) and np.all(x[:,2]<=x[:,3])
    a,n,b,m=x.T
    cells=np.column_stack((a,n-a,b,m-b)); cells[np.any(cells==0,axis=1)]+=0.5
    a,c,b,d=cells.T; n=a+c; m=b+d
    if measure=='RR':
        y=np.log((a/n)/(b/m)); v=1/a-1/n+1/b-1/m
    else:
        y=np.log(a*d/(b*c)); v=1/a+1/b+1/c+1/d
    w=1/v; mean=np.average(y,weights=w); q=np.sum(w*(y-mean)**2); df=len(y)-1
    tau=max(0,(q-df)/(w.sum()-np.sum(w*w)/w.sum())); w=1/(v+tau)
    mu=np.average(y,weights=w); se=math.sqrt(1/w.sum()); out=np.exp([mu,mu-1.95996398454*se,mu+1.95996398454*se]); i2=max(0,1-df/q)*100 if q else 0
    return out,q,tau,i2,x.sum(axis=0)
if __name__=='__main__':
    print('IV-DL log effect, Wald interval; 0.5 to all cells of any zero-containing row. Not exact RevMan MH; no corrected pooling.')
    for name,subset,measure in [('SAE',[r for r in rows if r['outcome']=='SAE'],'RR'),*[(s,[r for r in rows if r['outcome']==s],'OR') for s in ('Death','Convulsion','Severe malaria','Pneumonia')],*[(f'SAE phase {p}',[r for r in rows if r['outcome']=='SAE' and r['phase']==p],'RR') for p in ('II','III')],('Figure 3 all outcomes (dependent; replay only)',[r for r in rows if r['figure']=='3'],'OR')]:
        out,q,tau,i2,total=replay(subset,measure)
        print(f'{name}: k={len(subset)}, {measure}={out[0]:.5f} ({out[1]:.5f}, {out[2]:.5f}); Q={q:.3f}; tau2={tau:.5f}; I2={i2:.2f}%; raw sums={total.astype(int).tolist()}')
