import hashlib,json,math
from pathlib import Path
root=Path(__file__).parent
checks=json.loads((root/'checks.json').read_text())
assert hashlib.sha256((root/'odin-source-review.html').read_bytes()).hexdigest()==checks['html_sha256']
for r in checks['source_payload_checks']:
    b=(root/(r['state']+'.json')).read_bytes()
    assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
    d=json.loads(b)
    assert d['source']['withdrawal']['events']==0 and d['sourceVersionHold'] and not d['searchComplete'] and not d['releaseAllowed'] and d['humanSignoffs']==0
    assert (d['scenario'] is None)==(r['state']=='invalid')
    if d['scenario']: assert math.isclose(d['scenario']['differencePP'],(d['scenario']['withdrawalEvents']/90-2/86)*100,abs_tol=1e-12)
    print(r['state'],len(b),r['sha256'],'SOURCE PAYLOAD ONLY')
