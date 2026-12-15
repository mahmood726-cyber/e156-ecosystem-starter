"""Independent aggregate reconstruction. Python 3 standard library. Run beside inputs.csv."""
import csv,math as m,json,pathlib
def model(rows):
    y=[];v=[];R=S=P=0
    for a,n,b,k in rows:
        assert 0<a<n and 0<b<k
        y.append(m.log(a*k/(b*n)));v.append(1/a-1/n+1/b-1/k)
        R+=a*k/(n+k);S+=b*n/(n+k);P+=((a+b)*n*k-a*b*(n+k))/(n+k)**2
    def ci(x,se,z=1.95996398454):return [m.exp(x+d*z*se) for d in [0,-1,1]]
    mh=m.log(R/S);w=[1/s for s in v];df=len(y)-1
    Q=sum(wi*(yi-mh)**2 for wi,yi in zip(w,y))
    tau=max(0,(Q-df)/(sum(w)-sum(i*i for i in w)/sum(w)))
    u=[1/(i+tau) for i in v];mean=sum(i*j for i,j in zip(u,y))/sum(u)
    out=dict(random=ci(mean,1/m.sqrt(sum(u))),fixedMH=ci(mh,m.sqrt(P/R/S)),Q=Q,tau2=tau,I2=max(0,100*(1-df/Q)) if Q else 0)
    if df in (1,2):
        scale=max(1,sum(i*(j-mean)**2 for i,j in zip(u,y))/df)
        out['modifiedHK']=ci(mean,m.sqrt(scale/sum(u)),12.706204736 if df==1 else 4.30265273)
    return out
if __name__=='__main__':
    rows={}
    for r in csv.DictReader(pathlib.Path(__file__).with_name('inputs.csv').open()):
        rows.setdefault(r['scenario'],[]).append([int(r[c]) for c in ('events_t','total_t','events_c','total_c')])
    print(json.dumps({k:model(v) for k,v in rows.items()},indent=2))
