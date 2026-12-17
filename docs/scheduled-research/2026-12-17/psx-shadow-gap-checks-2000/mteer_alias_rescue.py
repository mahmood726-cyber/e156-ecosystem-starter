import argparse, retrieval_checks as r, json
from pathlib import Path
b=r.C['mteer'][0]
population, intervention=b.split(' AND ',1)
expansion=intervention[:-1]+' OR "percutaneous repair"[tiab] OR "percutaneous mitral valve repair"[tiab] OR "MITRA-FR"[tiab])'
args=argparse.ArgumentParser();args.add_argument('route_snapshot',type=Path);a=args.parse_args();source=json.loads(a.route_snapshot.read_text())['lanes']['mteer']
anchors=sorted({p for g in source['groups'] for p in g['pmids']})
criterion=' OR '.join(x+'[uid]' for x in anchors)
variants={'baseline_control':f'({b}) AND ({criterion})','expand_control':f'({population} AND {expansion}) AND ({criterion})'}
out={'scope':'Post-hoc vocabulary check against known anchors only; not validation and not applied to any screening decision.','topic':'M-TEER','anchors':anchors,'routes':{}}
for k,q in variants.items():
 try: out['routes'][k]=r.search(q)
 except Exception as e:out['routes'][k]={'term':q,'error':str(e)}
Path('mteer-vocabulary-rescue-2026-12-17.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:v.get('ids',v.get('error')) for k,v in out['routes'].items()})
