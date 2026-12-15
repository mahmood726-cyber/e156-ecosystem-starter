import contextlib,io,runpy,json,copy
from pathlib import Path
p=Path(__file__).parent
with contextlib.redirect_stdout(io.StringIO()):
 d=runpy.run_path(str(p.parent/'20261215T221904Z'/'reconstruction.py'))
fit,rows=d['fit'],d['rows']
def change(updates):
 r=copy.deepcopy(rows)
 for x in r:
  if x['trial'] in updates:x.update(updates[x['trial']])
 return r
scenarios=[('Rossen week-12 clinical',change({'Rossen 2015':dict(ea=7,eb=8)}),[[2.58,1.43,4.66],[2.93,1.29,6.65],[.38,.18,.84],[1.80,.97,3.36]]),('Three stricter endpoints',change({'Costello 2019':dict(ea=12,eb=3),'Haifer 2022':dict(ea=8,eb=3),'Paramsothy 2017':dict(ea=11,eb=3)}),[[3.66,1.65,8.14],[3.56,1.13,11.18],[.34,.14,.80],[1.80,.97,3.36]])]
for n in [21,23]:scenarios.append((f'FACTU conditional n={n}',rows+[dict(trial='FACTU',a='Lower',ea=12,na=n,b='STD',eb=8,nb=22,week=12)],None))
out=[]
for name,rr,expected in scenarios:
 r=fit(rr);r.update(scenario=name,expected=expected,matches=None if expected is None else [all(round(a,2)==b for a,b in zip(x,z)) for x,z in zip(r['estimates'],expected)]);out.append(r)
print(json.dumps(out,indent=2))
