import csv,collections as C
from pathlib import Path
P=Path(__file__).parent
rows=list(csv.DictReader(open(P/'source_table.csv')))
assert len(rows)==51 and len(set(r['source_row'] for r in rows))==39
bronze=[r for r in rows if r['era']=='BC' and int(r['older_cal_year'])>=1200]
assert len(bronze)==40
assert sum(r['irsf_flag']=='true' for r in bronze)==4
assert all(int(r['older_cal_year'])>=int(r['younger_cal_year']) for r in rows if r['era']=='BC')
# For AD the first value is earlier and the second later; source field names apply to BC only.
summary=C.Counter(r['reported_tomb_type'] for r in bronze)
with open(P/'bronze_age_type_counts.csv','w',newline='') as o:
 w=csv.writer(o);w.writerow(['reported_tomb_type','determinations']);w.writerows(summary.most_common())
print('51 determinations / 39 table rows / 40 Bronze Age determinations / 4 footnote-b flags')
