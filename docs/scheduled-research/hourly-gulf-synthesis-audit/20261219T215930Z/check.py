import csv
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('victor-endpoints.csv').open()))
for row in rows:
    d=[int(row[a])-int(row[b]) for a,b in [('vericiguat_full_events','vericiguat_28m_cumulative'),('placebo_full_events','placebo_28m_cumulative')]]
    assert all(x>=0 for x in d)
    print(row['panel'],d)
assert len(rows)==2
