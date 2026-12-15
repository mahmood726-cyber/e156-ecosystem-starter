"""Reconstructed receipt comparator v0.21; not a new execution of upstream JS."""
import json, math, numpy as np
from pathlib import Path
from analysis import load, calc, Z
P=Path(__file__).parent

def verify():
    rows=load(); receipt=json.loads((P/'allmeta_core_receipt_v20.json').read_text()); bus=json.loads((P/'allmeta_PROVISIONAL_import.json').read_text())
    expected=[[r['study'],*[float(r[k]) for k in ('hr','ci_lower','ci_upper')]] for r in rows]
    assert receipt['trial_inputs']==expected and receipt['ci_level']==.95
    assert receipt['blob_sha']==receipt['computed_git_blob_sha']
    y=np.log([r[1] for r in expected]); se=np.array([math.log(r[3]/r[2])/(2*Z) for r in expected]); v=se**2
    assert [r['label'].split(' [')[0] for r in bus['studies']]==[r[0] for r in expected]
    assert np.allclose(y,[r['est'] for r in bus['studies']],rtol=0,atol=1e-12)
    assert np.allclose(se,[r['se'] for r in bus['studies']],rtol=0,atol=1e-12)
    scopes=[('all',calc(y,v),receipt['full'])]+[(r[0],calc(np.delete(y,i),np.delete(v,i)),receipt['leave_one_out'][r[0]]) for i,r in enumerate(expected)]
    delta=[]
    for name,py,js in scopes:
        for method in ('REML_modified_HK','REML_Wald','common_effect'):
            dif=max(abs(np.log(py[method])-np.log(js[method]['HR']))); assert dif<1e-6,(name,method,dif);delta.append(float(dif))
            assert abs(py['Q']-js[method]['Q'])<1e-6
            assert abs((0 if method=='common_effect' else py['tau2'])-js[method]['tau2'])<1e-6
    return {'fits':len(delta),'max_abs_log_difference':max(delta),'scope':'Fresh Python comparison against recovered v0.20 receipt; no new JS execution'}
if __name__=='__main__': print(json.dumps(verify(),indent=2))
