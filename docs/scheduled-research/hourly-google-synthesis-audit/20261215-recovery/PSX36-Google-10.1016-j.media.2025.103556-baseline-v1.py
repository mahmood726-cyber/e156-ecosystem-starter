"""Independent deterministic Fig. 6 endpoint reconstruction.
Run with --data /path/to/uncertain_ground_truth/data after cloning pinned commit
98349d8fefc5b45f0a2fa5f28fed98ded4225368. No data redistribution.
Use --self-test for synthetic exact arithmetic checks. This is not the original JAX notebook.
"""
import argparse, hashlib, json, math
from collections import Counter
from pathlib import Path
import numpy as np

SHAS = {
    'dermatology_selectors.json':'c0b43da95f85561b7059c55b4c439aa027b663d0',
    'dermatology_predictions0.txt':'53cbfcdc07d16d8e98cd9fb8bcd2c9c653f8bfc0',
    'dermatology_predictions1.txt':'be6418bcbb0033571571c3a208f88e32171ab49f',
    'dermatology_predictions2.txt':'44257f6d483d51014c5dffdb2efc465fba0f34b3',
    'dermatology_predictions3.txt':'57dfb51f775a779af90ebd40e1ae020df6209081',
}
EXPECTED = [
    [[1413,445,181,17539],[1409,449,185,17545]],
    [[1410,463,179,17591],[1413,461,185,17638]],
    [[1351,401,164,16539],[1353,408,166,16534]],
    [[1325,395,168,16532],[1320,396,176,16541]],
]

def blob_sha(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()

def get(path):
    data=path.read_bytes()
    assert blob_sha(data)==SHAS[path.name], f'Unexpected source bytes: {path}'
    return data

def scale_for(cases):
    return math.lcm(*(j*len(g) for c in cases for r in c for j,g in enumerate(r,1)))

def scores(case,K,scale):
    a=np.zeros(K,dtype=np.int64); b=a.copy()
    for reader in case:
        assert reader and len(set(sum(reader,[])))==len(sum(reader,[]))
        for j,g in enumerate(reader,1):
            assert g and all(type(i) is int and 0<=i<K for i in g)
            assert scale%(j*len(g))==0
            for i in g:
                a[i]+=scale//j
                b[i]+=scale//(j*len(g))
    assert a.sum()>0 and b.sum()>0
    return a,b

def rank(x):
    # Smallest class index wins ties, as documented for lax.top_k.
    return np.argsort(-x,kind='stable')

def measures(p,q):
    overlap=[len(set(p[:j])&set(q[:j])) for j in [1,2,3]]
    return np.array([int(q[0] in p[:3]),int(overlap[1]==2),int(overlap[2]==3),6*overlap[0]+3*overlap[1]+2*overlap[2]])

def self_test():
    # Three distinct conditions. Three readers: first ranks tied 0 and 1;
    # second ranks 2 first, then 1. Third ranks 2 first. Both formulas agree on
    # no-tie rankings, but on tied groups they assign different weight.
    case=[[[0,1]],[[2],[1]],[[2]]]
    a,b=scores(case,3,2)
    assert a.tolist()==[2,3,4] and b.tolist()==[1,2,4]
    # Verify per-block weights with mixed tied and singleton blocks.
    case=[[[0,1]],[[0,1]],[[2],[1]]]
    a,b=scores(case,3,2)
    assert a.tolist()==[4,5,2] and b.tolist()==[2,3,2]
    # Construct strict reversal by placing 0 in tied first block twice;
    # 2 is first for a third reader and second for a fourth (3 is first).
    case=[[[0,1,4]],[[0,5,6]],[[2]],[[3],[2]]]
    a,b=scores(case,7,6)
    assert rank(a)[0]==0 and rank(b)[0]==2
    assert measures([0,1,2],[0,1,2]).tolist()==[1,1,1,18]
    assert measures([0,1,2],[2,1,0]).tolist()==[1,0,1,9]
    assert measures([0,1,2],[3,4,5]).tolist()==[0,0,0,0]
    print('Synthetic tests passed.')

def main(path):
    d=json.loads(get(path/'dermatology_selectors.json'))
    n=len(d); assert n==1947
    counts=Counter(map(len,d)); assert counts=={1:25,2:132,3:359,4:434,5:289,6:374,7:97,8:85,9:68,10:84}
    scale=scale_for(d); assert scale==360
    A=[];B=[]; changed=ties_a=ties_b=unique_changed=0
    for c in d:
        a,b=scores(c,419,scale); ra,rb=rank(a),rank(b); A.append(ra);B.append(rb)
        ta=a[ra[0]]==a[ra[1]];tb=b[rb[0]]==b[rb[1]]
        changed+=ra[0]!=rb[0];ties_a+=ta;ties_b+=tb;unique_changed+=ra[0]!=rb[0] and not ta and not tb
    assert (changed,ties_a,ties_b,unique_changed)==(83,221,196,13)
    result={'n':n,'reader_histogram':dict(counts),'total_annotations':sum(k*v for k,v in counts.items()),'changed_top1':int(changed),'unique_changed_top1':int(unique_changed),'models':[]}
    for m in range(4):
        raw=get(path/f'dermatology_predictions{m}.txt')
        import io
        X=np.loadtxt(io.BytesIO(raw)); assert X.shape==(n,419) and np.isfinite(X).all() and (X>=0).all()
        out=np.zeros((2,4),dtype=np.int64)
        for x,a,b in zip(X,A,B):
            p=rank(x)
            out[0]+=measures(p,a);out[1]+=measures(p,b)
        assert out.tolist()==EXPECTED[m],(m,out)
        pct=(100*out/n/np.array([1,1,1,18])).tolist()
        result['models'].append({'model':'ABCD'[m],'counts_and_overlap18':out.tolist(),'percent':pct,'max_probability_sum_deviation':float(np.abs(X.sum(1)-1).max())})
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',type=Path);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    if a.self_test:self_test()
    if a.data:main(a.data)
    if not (a.self_test or a.data):p.error('Provide --data or --self-test')