import numpy as np
# Figure 2, indexed PDF p4, order accuracy,F1,precision,recall,specificity
rows={'KIMI2':[.87,.46,.32,.84,.87],'KIMI1':[.88,.48,.33,.87,.88],'GPT2':[.85,.44,.29,.85,.85],'GPT1':[.86,.44,.30,.85,.86],'DSR2':[.90,.51,.37,.81,.90],'DSR1':[.91,.55,.40,.86,.91],'DS2':[.83,.42,.27,.90,.83],'DS1':[.84,.43,.28,.90,.84]}
full={'KIMI2':[.63,.67,.58,.79,.47],'KIMI1':[.64,.68,.59,.79,.49],'GPT2':[.67,.65,.66,.63,.69],'GPT1':[.68,.66,.68,.64,.72],'DSR2':[.64,.71,.58,.91,.40],'DSR1':[.62,.69,.57,.88,.38],'DS2':[.73,.73,.72,.74,.73],'DS1':[.71,.70,.69,.72,.69]}
def solve(n, rows):
    candidates={k:[] for k in rows}
    for p in range(1,n):
        for k, (acc,f1,prec,rec,spec) in rows.items():
            tp=np.arange(max(0,int(np.floor((rec-.005)*p))),min(p,int(np.ceil((rec+.005)*p)))+1)[:,None]
            tn=np.arange(max(0,int(np.floor((spec-.005)*(n-p)))),min(n-p,int(np.ceil((spec+.005)*(n-p))))+1)[None,:]
            fp=n-p-tn; fn=p-tp
            with np.errstate(divide='ignore',invalid='ignore'):
                vals=np.broadcast_arrays((tp+tn)/n,2*tp/(2*tp+fp+fn),tp/(tp+fp),tp/p,tn/(n-p))
            # closed endpoints deliberately conservative re tie rounding
            ok=np.logical_and.reduce([abs(v-target)<=.005+1e-12 for v,target in zip(vals,rows[k])]); a,b=np.where(ok)
            candidates[k].extend((p,int(tp[i,0]),int(tn[0,j])) for i,j in zip(a,b))
    common=set.intersection(*(set(x[0] for x in v) for v in candidates.values()))
    print('N=',n,'common positive counts',sorted(common))
    for k,v in candidates.items():
        ps=sorted(set(x[0] for x in v)); print(k,len(v),'positive range', (min(ps),max(ps)) if ps else None,'example',v[:1])
    return candidates,common
if __name__=='__main__':
    solve(3550,rows);solve(233,full)
