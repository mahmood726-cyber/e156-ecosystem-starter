import csv, pathlib, json
p=pathlib.Path(__file__).parent
rows=list(csv.DictReader((p/'figure1.csv').open()))
for r in rows:
 for k in ['month','risk','events']: r[k]=int(r[k])
checks=[]
for panel in 'CD':
 for arm in ['vericiguat','placebo']:
  for version in ['original','corrected']:
   a=[r for r in rows if (r['panel'],r['arm'],r['version'])==(panel,arm,version)]
   assert [r['month'] for r in a]==([0,5,10,15,20,25,30] if version=='original' else [0,4,8,12,16,20,24,28])
   assert all(x['risk']>=y['risk'] and x['events']<=y['events'] for x,y in zip(a,a[1:]))
   assert a[0]['risk']==(3053 if arm=='vericiguat' else 3052) and a[0]['events']==0
   checks.append({'panel':panel,'arm':arm,'version':version,'status':'pass'})
common=[]
for panel in 'CD':
 for arm in ['vericiguat','placebo']:
  for month in [0,20]:
   a,b=[next(r for r in rows if (r['panel'],r['arm'],r['version'],r['month'])==(panel,arm,v,month)) for v in ['original','corrected']]
   common.append({'panel':panel,'arm':arm,'month':month,'risk_delta':b['risk']-a['risk'],'event_delta':b['events']-a['events']})
assert all(r['event_delta']==0 for r in common)
assert [r['risk_delta'] for r in common if r['month']==20]==[0,0,11,18]
print(json.dumps({'series_checks':checks,'common_time_checks':common},indent=2))
