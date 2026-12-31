from pathlib import Path
import sqlite3,csv,json
root=Path(__file__).resolve().parent
db=root/'atlas.sqlite'
if db.exists(): db.unlink()
con=sqlite3.connect(db)
con.executescript((root/'schema.sql').read_text())
for tbl in ('sources','evidence'):
 with open(root/f'{tbl}.csv',encoding='utf-8') as f:
  rows=list(csv.DictReader(f))
  keys=rows[0].keys()
  con.executemany(f"INSERT INTO {tbl} ({','.join(keys)}) VALUES ({','.join('?' for _ in keys)})",[[v or None for v in row.values()] for row in rows])
con.commit()
assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
assert not con.execute('PRAGMA foreign_key_check').fetchall()
assert con.execute("SELECT value,qualifier FROM evidence WHERE id='E02'").fetchone()==(2000.0,'greater_than')
assert con.execute("SELECT COUNT(*) FROM feature_evidence WHERE source_id='S1' AND value IS NOT NULL").fetchone()[0]==0
assert con.execute("SELECT value FROM feature_evidence WHERE source_id='S4' AND subject='Probable V-shaped kites'").fetchone()==(32.0,)
assert con.execute("SELECT value,qualifier FROM evidence WHERE id='E15'").fetchone()==(8.0,'at_least')
assert con.execute("SELECT COUNT(*) FROM evidence WHERE value=0").fetchone()[0]==0
assert con.execute("SELECT COUNT(*) FROM evidence_with_provenance").fetchone()[0]==16
with open(root/'coverage.csv','w',encoding='utf-8') as f:
 w=csv.writer(f); w.writerow(['source_id','scope','feature_mentions','numeric_counts_available','numerical_counts_unpublished']);w.writerows(con.execute('SELECT * FROM count_availability ORDER BY source_id'))
result='PASS: database integrity, foreign keys, 16 source-linked records, strict and inclusive lower bounds, no invented zeros, source ownership, two independently sourced counts.'
(root/'test_results.txt').write_text(result+'\n',encoding='utf-8')
print(result)
