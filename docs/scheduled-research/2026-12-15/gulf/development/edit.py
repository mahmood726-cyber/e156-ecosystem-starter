from pathlib import Path
import csv,json
p=Path('page').read_text()
def rep(a,b):
 global p
 assert a in p,a
 p=p.replace(a,b)
rep('</style>','''body{background:#fffefa}header b{font-size:34px}h1{font-weight:500;letter-spacing:-.057em}.hero{padding-top:32px}.hero small{display:inline-block}nav{border-top:1px solid #c6cec9;padding-top:16px}nav a{font-weight:600;text-decoration:none}nav a:hover{text-decoration:underline}.bridge{display:flex;align-items:center;gap:10px;font:15px/1.7 system-ui;margin:20px 0}.bridge .wire{flex:1;border-top:3px solid #e5b900}.bridge strong{font:700 21px Georgia}select,button{min-height:44px;max-width:100%}#review label{display:block;margin:12px 0}#reason{width:100%;height:44px}#record{width:100%}#item{overflow-wrap:anywhere}#deep strong{font:34px Georgia;color:#11615c}#deep table tr:nth-child(odd){background:#f1f3ed}#deep table{font-size:16px}#deep td:last-child{text-align:right;font-weight:650}#deep th:last-child{text-align:right}#deep{margin:16px 0}#fields article:last-child:nth-child(3){grid-column:1/-1;max-width:510px}.grid{column-gap:5%;row-gap:10px}section{scroll-margin-top:10px}button:focus-visible,select:focus-visible,input:focus-visible,a:focus-visible{outline:3px solid #b45a09;outline-offset:2px} @media(max-width:580px){.bridge{font-size:12px;gap:5px}.bridge strong{font-size:16px}.hero h1{font-size:51px}#deep table{font-size:13px}.tag{font-size:10px}nav a{padding:6px 0}#review button{margin-top:8px}.grid{display:block}td,th{overflow-wrap:anywhere}select{font-size:16px}#fields input{font-size:16px}}</style>''')
rep('Which deaths count? | Synthesis 01','Vericiguat · Which deaths count? | Synthesis 01')
rep('<h1>','<div style="margin-top:24px"><small>Vericiguat　 /　 Heart failure with reduced ejection fraction</small></div><h1>')
rep('Audit the methods</a>','Check the search</a><a href="#depth">Test uncertainty</a><a href="#review">Review a record</a>')
rep('Pick a phase 3 endpoint.','Pick an outcome. The final three options add the smaller trial.')
rep('Phase three endpoint','Endpoint and study set')
rep('We have yet to establish whether dependence was modeled. The next analysis needs a single endpoint-specific visit and the original counts for each compatible arm.','The published handling of dependence remains unclear. Our sensitivity analysis combines the four dose groups once at 16 weeks.')
rep('<section id="methods"><small>05',Path('sections').read_text()+'<section id="methods"><small>06')
rep('06 / For','07 / For')
rep('Phase 2 · printed rows only','Phase 2 · sensitivity only')
rep('<details><summary>Retrospective',Path('search').read_text()+'<details><summary>Retrospective')
rep('with one degree of freedom','with k − 1 degrees of freedom')
p=p[:p.index('<details><summary>Safety, recurrent')]+'</section>'+p[p.index('<section id="reuse">'):]
rep('edition 0.1','edition 0.2')
rep('*(x-mu)**2)))','*(x-mu)**2))/(y.length-1))')
rep('y.length===2?ci(mu,Math.sqrt(s/sum(u)),12.706204736)','y.length<=3?ci(mu,Math.sqrt(s/sum(u)),y.length===2?12.706204736:4.30265273)')
rep('sc=[3,8,1,7,5]','sc=[3,8,1,7,5,9,10,11]')
rep("'All deaths']", "'All deaths','CV deaths · 3 trials','HF admission · 3 trials','Serious adverse events · registry']")
start=p.index("(i?'https://pubmed")
p=p[:start]+"""(+$('choice').value===11?'https://clinicaltrials.gov/study/NCT'+['02861534','05093933','01951625'][i]+'?tab=results':['https://doi.org/10.1056/NEJMoa1915928','https://pubmed.ncbi.nlm.nih.gov/40897189/','https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-002287-11/results'][i])+'">'+['VICTORIA','VICTOR','SOCRATES-REDUCED'][i]+(+$('choice').value===11?' · Registry SAE total':i===2?' · 16 weeks':' · Phase 3')+"""+p[p.index("' ↗</a></small>'+[[a,n"):]
rep('</script>',Path('ui').read_text()+'</script>')
Path('page2').write_text(p)
def read(n):return list(csv.reader(open('work/'+n+'.csv')))[1:]
q=[[[a,b,c] for a,b,c,*_ in read('screening')],[[r[2]+' · '+r[4],r[8],r[0]+' · row '+r[1]+' · '+r[9]+'<br><mark>'+r[5]+' / '+r[6]+'</mark>'] for r in read('extraction')]]
Path('work/queue.json').write_text(json.dumps(q))
