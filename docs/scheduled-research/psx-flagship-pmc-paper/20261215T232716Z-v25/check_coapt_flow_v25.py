import csv
from pathlib import Path
p=Path(__file__).with_name('coapt_flow_v25.csv')
rows=list(csv.DictReader(p.open()))
for arm,initial,expected in [('TEER',302,(78,12,3,209)),('control',312,(115,29,3,165))]:
    subset=[r for r in rows if r['arm']==arm]
    assert len(subset)==4
    active=initial
    totals=[0,0,0]
    for r in subset:
        assert int(r['starting'])==active and r['human_verified']=='false'
        counts=[int(r[k]) for k in ('death','withdrawal','lost')]
        active-=sum(counts)
        assert active==int(r['active_after'])
        totals=[x+y for x,y in zip(totals,counts)]
    assert (*totals,active)==expected
    print(arm,totals,active,'non-death termination proportion',sum(totals[1:])/initial)
print('PASS: flow conservation; NOT mortality completeness or human verification')
