"""Independent feasibility checks, not recovered run-level data.
Source: https://arxiv.org/html/2602.02660v3#S5 ; Tables 2, 7–9.
Assumptions: 3 runs of 75 competitions, sample SEM, nearest 0.1 pp.
"""
from itertools import combinations_with_replacement, permutations, product
from statistics import stdev
from functools import lru_cache
ROWS = {
'ML-Master': [93.3,1.3,44.9,1.2,4.4,.9,7.6,.4,17.3,.8,29.3,.8],
'R&D-Agent': [53.3,0,40.4,.9,6.7,1.5,12,.8,16.4,.9,35.1,.4],
'InternAgent': [96.4,.4,48.4,1.2,7.1,1.6,10.7,.8,18.7,.8,36.4,1.2],
'Famou-Agent': [96.9,1.2,51.6,1.2,8.4,.4,12.4,1.9,22.7,.8,43.6,.9],
'Leeroo': [50.7,1.3,50.7,1.3,14.2,1.2,15.1,.9,21.3,2,50.7,1.3],
'ML-Master 2.0': [95.6,1.2,63.1,1.2,11.1,.4,25.8,2.5,19.6,.9,56.4,2.5],
'AIDE 2.5': [84.4,.4,40,.8,5.8,.9,4.9,1.2,12.4,.9,23.1,.4],
'AIDE 3': [82.7,.8,48,0,4.9,.4,11.1,1.2,16.4,1.8,32.4,2.5],
'AIRA 2.5': [83.6,2.4,38.7,.8,2.7,.8,6.7,2.3,15.1,1.2,24.4,1.2],
'AIRA 3': [98.2,1.2,55.6,1.2,5.8,1.9,8,.8,24,1.5,37.8,2.5],
'MARS 2.5': [94.2,.4,52.4,.9,11.6,1.9,12.4,.9,19.1,.4,43.1,1.6],
'MARS 3': [98.7,0,65.8,1.6,9.3,0,15.6,1.2,31.1,.4,56,1.5],
'MARS+': [100,0,74.2,.9,12.4,1.9,16.4,1.2,33.8,.4,62.7,.8]}
SPLITS = [
[48.5,1.5,20.2,2.3,24.4,2.2],[68.2,2.6,21.1,1.5,22.2,2.2],[62.1,3,26.3,2.6,24.4,2.2],[62.1,1.5,36.8,1.5,33.3,0],[68.2,2.6,44.7,1.5,40,0],[75.8,1.5,50.9,3.5,42.2,2.2],[36.4,4.5,18.4,2.6,15.6,2.2],[53,6.1,26.3,3,17.8,2.2],[40.9,2.6,16.7,3.5,20,0],[56.1,1.5,29.8,3.8,31.1,4.4],[68.2,2.6,33.3,1.8,31.1,2.2],[74.2,1.5,52.6,3,37.8,2.2],[78.8,1.5,60.5,1.5,44.4,2.2]]
@lru_cache(None)
def lookup(n):
    out={}
    for v in combinations_with_replacement(range(n+1),3):
        key=(round(sum(v)*100/(3*n),1),round(stdev(v)*100/(n*3**.5),1))
        out.setdefault(key,[]).append(v)
    return out

def compatible_partition(parts,total):
    for a,b,c in product(*parts):
        for p,q in product(set(permutations(b)),set(permutations(c))):
            if tuple(sorted(x+y+z for x,y,z in zip(a,p,q))) in total:
                return (a,p,q)
    return None

if __name__=='__main__':
    cells=medals=splits=0
    for (name, row), sub in zip(ROWS.items(),SPLITS):
        d=[lookup(75).get(tuple(row[i:i+2]),[]) for i in range(0,12,2)]
        cells+=sum(bool(x) for x in d)
        m=compatible_partition(d[2:5],d[5]); medals+=bool(m)
        parts=[lookup(n).get(tuple(sub[i:i+2]),[]) for n,i in zip([22,38,15],[0,2,4])]
        s=compatible_partition(parts,d[5]);splits+=bool(s)
        print(name, 'medal partition', m, 'difficulty partition', s)
    print('Table 2 mean/SEM pairs:',cells,'/78; medal rows:',medals,'/13; difficulty Any Medal rows:',splits,'/13')
    assert (cells,medals,splits)==(78,13,13)