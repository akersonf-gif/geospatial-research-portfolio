"""Rebuild aggregate data from the official licensed EAMENA archive.
No coordinates, record identifiers, or record-level attributes leave the input.
"""
import collections as C, csv, hashlib, json, sys, zipfile
from pathlib import Path
P=Path(__file__).parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else P/'source.zip'
assert hashlib.md5(source.read_bytes()).hexdigest()=='f0a816385d98356fe0462726cf45d514'
with zipfile.ZipFile(source) as z:
    f=json.load(z.open(z.namelist()[0]))['features']
assert len(f)==8560
ids=C.Counter(x['properties']['resourceid'] for x in f)
# Quarantine both rows of a duplicated resource: no arbitrary choice of geometry.
p=[x['properties'] for x in f if ids[x['properties']['resourceid']]==1]
assert len(p)==8558
def count(key):
    return C.Counter(str(x.get(key) or 'Not recorded') for x in p)
def emit(name, rows):
    with open(P/name,'w',newline='') as o:
        w=csv.writer(o);w.writerow(['category','records']);w.writerows(rows)
# Preserve source classifications exactly; multivalued fields remain distinct.
for key,name in [('ArchCert','archaeological_certainty.csv'),('FeatInterp','interpretation.csv'),('Period','period.csv'),('Condition','condition.csv'),('AssessType','assessment_type.csv')]:
    counts=count(key)
    # Report very uncommon values only as aggregate Other (privacy and legibility).
    out=[(k,v) for k,v in counts.most_common() if v>=10]
    other=sum(v for k,v in counts.items() if v<10)
    if other:out.append(('Other classifications (<10 each)',other))
    assert sum(v for _,v in out)==len(p)
    emit(name,out)
# Completeness is not quality, confidence, or a claim that an empty field means absence.
with open(P/'completeness.csv','w',newline='') as o:
    w=csv.writer(o);w.writerow(['field','populated','not_recorded','denominator'])
    for key in ['ArchCert','FeatInterp','Period','Condition','ThreatCat','GE_ImgDate','AssessType']:
        n=sum(x.get(key) not in (None,'') for x in p);w.writerow([key,n,len(p)-n,len(p)])
(P/'qa.json').write_text(json.dumps({'archive_md5':hashlib.md5(source.read_bytes()).hexdigest(),'input_features':len(f),'duplicate_unique_ids':sum(v>1 for v in ids.values()),'quarantined_rows':len(f)-len(p),'analyzed_unique_records':len(p)},indent=2))
