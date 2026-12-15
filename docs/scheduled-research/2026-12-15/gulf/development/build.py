import csv,json,html,pathlib
from pathlib import Path
d={}
for r in csv.DictReader(open('work/inputs.csv')):d.setdefault(r['scenario'],[]).append([int(r[k]) for k in ('events_t','total_t','events_c','total_c')])
print(list(d))
files={k:Path('work/'+k).read_text() for k in ['inputs.csv','extraction.csv','screening.csv','model.py','protocol.md','results.json','advanced.py','advanced.json','amendment.md','queue.json']}
p=Path('page2').read_text().replace('PROTOCOL',html.escape(files['protocol.md'])).replace('DATASET',json.dumps(d)).replace('ARTIFACTS',json.dumps(files))
Path('Vericiguat_Reconstruction_02.html').write_text(p)
Path('test.js').write_text(p.split('<script>')[1].split('const $=')[0]+"""
let result=JSON.parse(files['results.json'])
for(let [k,rows] of Object.entries(data))for(let [metric,values] of Object.entries(model(rows)))if(values)values.forEach((x,i)=>require('node:assert')(Math.abs(x-result[k][metric][i])<1e-10))
console.log('Cross checks passed')
""")
Path('full.js').write_text(p.split('<script>')[1].split('</script>')[0])
