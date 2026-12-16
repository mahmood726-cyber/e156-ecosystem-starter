"""Independent replay of public numerical case-study inputs. Human review pending."""
import numpy as np
import statsmodels
from statsmodels.stats.meta_analysis import effectsize_2proportions
reference=np.array([[285,2743,289,2708],[3,193,4,200],[59,541,77,521],[22,158,10,78]])
predictions={"GPT4":np.array([[301,2743,303,2708],[5,396,4,200],[59,541,77,521],[22,158,10,78]]),"Mistral":np.array([[301,2743,303,2708],[2,197,4,200],[59,541,77,521],[22,158,10,78]])}
saved={"GPT4":(.06977048289329027,.05928690483331071),"Mistral":(.09263587142904797,.07908324039973029)}
def raw(x):
    a,n,b,k=x.T
    return np.log(a*(k-b)/((n-a)*b))
def code(x):
    return effectsize_2proportions(*x.T,statistic="odds-ratio",zero_correction=.5)[0]
print("statsmodels",statsmodels.__version__)
for name,p in predictions.items():
    print(name,"field matches",np.mean(p==reference,axis=0),"exact",np.mean(np.all(p==reference,axis=1)))
    for f in (raw,code):
        d=f(reference)-f(p)
        mae=np.mean(abs(d)); signed=np.std(d)/2; absolute=np.std(abs(d))/2
        print(f.__name__,d,mae,signed,absolute,"sample absolute SE",np.std(abs(d),ddof=1)/2)
        if f is code: assert np.allclose([mae,signed],saved[name],rtol=0,atol=1e-10)
assert 10>8
