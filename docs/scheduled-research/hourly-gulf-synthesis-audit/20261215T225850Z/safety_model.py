"""Independent calculation. Run with Python 3 beside safety_inputs.csv."""
import csv,math
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name("safety_inputs.csv").open()))
def calc(rows):
    z=[tuple(int(r[k]) for k in ("events_t","n_t","events_c","n_c")) for r in rows]
    assert len(z)==2 and all(0<a<n and 0<b<m for a,n,b,m in z)
    y=[math.log(a/n/(b/m)) for a,n,b,m in z]
    v=[1/a-1/n+1/b-1/m for a,n,b,m in z]
    w=[1/x for x in v]
    mu=sum(i*j for i,j in zip(y,w))/sum(w)
    q=sum(j*(i-mu)**2 for i,j in zip(y,w))
    tau=max(0,(q-1)/(sum(w)-sum(i*i for i in w)/sum(w)))
    u=[1/(i+tau) for i in v]
    r=sum(i*j for i,j in zip(y,u))/sum(u)
    se=1/math.sqrt(sum(u))
    scale=max(1,sum(j*(i-r)**2 for i,j in zip(y,u)))
    return {"DL":[math.exp(r+i*1.95996398454*se) for i in (0,-1,1)],
            "modified_HK":[math.exp(r+i*12.706204736*se*math.sqrt(scale)) for i in (0,-1,1)],
            "tau2":tau,"trial_RD_per_1000":[1000*(a/n-b/m) for a,n,b,m in z]}
if __name__=="__main__":
    import json
    print(json.dumps({rows[i]["outcome"]:calc(rows[i:i+2]) for i in (0,2,4)} | {"Mixed definition stress test (invalid clinical pooling)":calc([rows[6],rows[3]])},indent=2))
