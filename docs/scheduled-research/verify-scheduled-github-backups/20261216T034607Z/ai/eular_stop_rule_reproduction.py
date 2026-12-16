"""Conditional logical bound from Bischof et al. pp 5–6; not raw simulation output."""
from math import ceil, log
failures = {'fraction': {'hand OA','knee OA'}, 'streak': {'foot OA',"Still's disease"}, 'combined': {'hand OA','foot OA'}}
union = set.union(*failures.values())
assert len(union)==4
assert all(len(s)==2 for s in failures.values())
print('Each separate rule:',38/40)
print('Earliest trigger success upper bound (matched runs/thresholds):',(40-len(union))/40)
print('Five successes, exact one-sided 95% lower bound (iid):', .05**(1/5))
print('All-success n needed for lower bound >=.95:',ceil(log(.05)/log(.95)))
print('Pooled savings:',132668/202177,'mean screened:',(202177-132668)/45,'hours:',132668/120)
