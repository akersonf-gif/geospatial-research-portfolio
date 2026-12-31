import xml.etree.ElementTree as ET,json,hashlib
from pathlib import Path
from osgeo import osr
p=Path(__file__).resolve().parent
r=ET.parse(p/'old_town.osm').getroot()
a=osr.SpatialReference();a.ImportFromEPSG(4326);a.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
b=osr.SpatialReference();b.ImportFromEPSG(32637);ct=osr.CoordinateTransformation(a,b)
nodes={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in r.findall('node')}
ways=[]
for w in r.findall('way'):
 tags={t.get('k'):t.get('v') for t in w.findall('tag')}
 if 'highway' not in tags:continue
 coords=[nodes[n.get('ref')] for n in w.findall('nd')]
 pp=[ct.TransformPoint(*xy)[:2] for xy in coords]
 ways.append({'id':w.get('id'),'version':w.get('version'),'highway':tags['highway'],'lonlat':coords,'utm':pp})
d={'attribution':'© OpenStreetMap contributors, ODbL 1.0','source':'https://www.openstreetmap.org/copyright','crs':'EPSG:32637','ways':ways,'target_way':'330952068'}
# derived public road geometry only; remove raw editor identities and unrelated data
(p/'street_geometry.json').write_text(json.dumps(d,indent=2))
m=json.loads((p/'source.json').read_text());m['derived_geometry_sha256']=hashlib.sha256((p/'street_geometry.json').read_bytes()).hexdigest();(p/'source.json').write_text(json.dumps(m,indent=2))
print('PASS: projected',len(ways),'public highway features')
