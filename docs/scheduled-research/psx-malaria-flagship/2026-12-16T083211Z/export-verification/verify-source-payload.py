from pathlib import Path
import hashlib, json
p=Path(__file__).with_name('synthetic-source-payload.json')
b=p.read_bytes()
assert len(b)==307
assert hashlib.sha256(b).hexdigest()=='4c7ab97c89123d8bc29b719bdd63cf056d9d49f61f02c3e0a1e9c3000d2e1b9b'
x=json.loads(b.decode('utf-8',errors='strict'))
assert x['ledger_blob']=='SYNTHETIC-NOT-VALID' and x['records']==[]
assert x['status']=='synthetic fixture — not a human decision; no final approval'
print(json.dumps({'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'status':'source-payload verification only; not browser download or human sign-off'}))
