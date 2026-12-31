"""Retrieve public reference geometry and an aligned regional Copernicus GLO-30 DSM crop."""
from pathlib import Path
import urllib.request, hashlib,json,subprocess
from datetime import datetime,timezone
p=Path(__file__).resolve().parent
url='https://api.openstreetmap.org/api/0.6/map?bbox=37.9122,26.6215,37.9163,26.6302'
dem='https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N26_00_E037_00_DEM/Copernicus_DSM_COG_10_N26_00_E037_00_DEM.tif'
# Freeze the public OSM vector snapshot as a source file; no need for a later API call.
old=json.loads((p/'source.json').read_text()) if (p/'source.json').exists() else {}
now=datetime.now(timezone.utc).isoformat()
osm=p/'old_town.osm'
osm_retrieved=now if not osm.exists() else old.get('osm_retrieved',old.get('retrieved','unknown'))
if not osm.exists():osm.write_bytes(urllib.request.urlopen(url,timeout=30).read())
dest=p/'terrain.tif'
dem_retrieved=now if not dest.exists() else old.get('dem_retrieved',old.get('retrieved','unknown'))
if not dest.exists():
 subprocess.run(['gdalwarp','-q','-overwrite','-t_srs','EPSG:32637','-te_srs','EPSG:4326','-te','37.905','26.615','37.925','26.637','-tr','30','30','-r','bilinear','/vsicurl/'+dem,str(dest)],check=True)
meta=json.loads(subprocess.check_output(['gdalinfo','-json',str(dest)]))
prov={'osm_source':url,'osm_sha256':hashlib.sha256(osm.read_bytes()).hexdigest(),'dem_source':dem,'dem_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'dem_geo_transform':meta['geoTransform'],'dem_size':meta['size'],'dem_crs':'EPSG:32637, horizontal; Copernicus GLO-30 DSM nominal 30m vertical EGM2008','project_source':'https://imoteparchitects.com/projects/old-town/','chronicle_context':'https://www.chronicleheritage.com/2023/10/18/unearthing-history-chronicle-heritages-participation-in-the-inaugural-alula-world-archaeology-summit-2023/','retrieved':old.get('retrieved',now),'osm_retrieved':osm_retrieved,'dem_retrieved':dem_retrieved,'source_scope':'Public main pedestrian path, mapped in OSM; not a surveyed utility alignment, archaeological trench map, or verified AMSY project boundary.'}
if old.get('derived_geometry_sha256') and old.get('osm_sha256') == prov['osm_sha256']:
 prov['derived_geometry_sha256']=old['derived_geometry_sha256']
(p/'source.json').write_text(json.dumps(prov,indent=2))
print('PASS',meta['size'],meta['geoTransform'],prov['dem_sha256'])
