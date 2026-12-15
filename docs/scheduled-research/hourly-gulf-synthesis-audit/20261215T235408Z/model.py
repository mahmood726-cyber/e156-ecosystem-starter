"""Independent crude registry contrasts; invalid scenarios are demonstrations only."""
import csv, math, pathlib
rows=list(csv.DictReader(pathlib.Path(__file__).with_name('registry.csv').open()))
def sumactive(key): return sum(int(r[key]) for r in rows[1:])
def rr(a,n,b,m):
    r=(a/n)/(b/m)
    se=math.sqrt(1/a-1/n+1/b-1/m)
    return [r,math.exp(math.log(r)-1.95996398454*se),math.exp(math.log(r)+1.95996398454*se),100*(a/n-b/m)]
assert sumactive('exposed')==363
assert sumactive('randomized')==364
for label,a,n,b,m in [
('any dose people',sumactive('nonserious_hypotension_people'),363,6,92),
('INVALID occurrences',sumactive('nonserious_hypotension_occurrences'),363,6,92),
('INVALID denominator',28,364,6,92),
('any dose SAE',sumactive('any_serious_ae_people'),363,30,92),
('10 mg people',14,91,6,92),
('INVALID 10 mg occurrences',17,91,6,92)]:
    print(label,rr(a,n,b,m))
