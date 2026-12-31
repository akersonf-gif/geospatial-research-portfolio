"""Retrieve actual NOAA Digital Coast lidar rasters and align their horizontal grids.
Uses GDAL CLI; native vertical heights already NAVD88 metres, so do not retransform.
"""
from pathlib import Path
from urllib.request import urlretrieve
import subprocess,json,hashlib
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parent
CACHE=ROOT/'cache'; CACHE.mkdir(exist_ok=True)
BASE='https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/dem/'
COLLECTIONS={
'2010':('USACE_NY_DEM_2010_9442','9442','https://www.fisheries.noaa.gov/inport/item/66263','EPSG:4269'),
'2013':('USACE_Long_Isl_NY_DEM_2013_9411','9411','https://www.fisheries.noaa.gov/inport/item/65565','EPSG:6318'),
'2022':('USACE_NJ_NY_DEM_2022_9851','9851','https://www.fisheries.noaa.gov/inport/item/70179','EPSG:6347')}
# Public Old Inlet area. Not tied to any archaeological feature or field coordinates.
BBOX=(-72.9115,40.7165,-72.8795,40.7316) # catalog filter
BOUNDS=[676600,4509400,679000,4511000]  # fixed NAD83 UTM18N, 2.4 x 1.6 km
RES=2 # work in metres, deliberately coarsen nominal 1m source products
def run(args): subprocess.run(args,check=True)
def retrieve(url,path):
    if not path.exists():urlretrieve(url,path)
    return path
def intersection(b):
    return b[0]<BBOX[2] and b[2]>BBOX[0] and b[1]<BBOX[3] and b[3]>BBOX[1]
def year(yr):
    d,i,record,srs=COLLECTIONS[yr]
    cat=BASE+d+'/stac/noaa_item_collection_m'+i+'.json'
    j=json.loads(retrieve(cat,CACHE/(yr+'.json')).read_text())
    items=[f for f in j['features'] if intersection(f['bbox'])]
    print(yr,len(items),flush=True)
    assets=[]
    for f in items:
        a=f['assets']['data']; url=a['href']; filename=url.split('/')[-1]
        assets.append({'id':f['id'],'url':url,'acquisition':{k:v for k,v in f['properties'].items() if k in ('datetime','start_datetime','end_datetime')},'bbox':f['bbox'],'shape':a.get('proj:shape')})
    # Range reads of Cloud Optimized GeoTIFFs; locally cached full tiles are optional.
    # GDAL warps each tile independently onto shared 2m grid, combining valid cells only.
    out=CACHE/(yr+'_aligned.tif')
    if not out.exists():
        # Explicit input horizontal CRS prevents GDAL mistakenly applying a vertical transformation.
        run(['gdalwarp','-q','-overwrite','-novshift','-s_srs',srs,'-t_srs','EPSG:26918','-te',*map(str,BOUNDS),'-tr',str(RES),str(RES),'-tap','-r','bilinear','-dstnodata','-9999','-co','COMPRESS=DEFLATE',*['/vsicurl/'+a['url'] for a in assets],str(out)])
    info=json.loads(subprocess.check_output(['gdalinfo','-json',out]))
    assert info['size']==[1200,800],info['size']
    return {'year':yr,'metadata':record,'stac_catalog':cat,'source_horizontal_crs':srs,'vertical_datum':'NAVD88 metres','assets':assets,'aligned_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'aligned_transform':info['geoTransform']}
if __name__=='__main__':
  with ThreadPoolExecutor(3) as pool: out=list(pool.map(year,COLLECTIONS))
  (ROOT/'source.json').write_text(json.dumps({'title':'Old Inlet LiDAR snapshots','bounds_utm18n':BOUNDS,'analysis_crs':'EPSG:26918','cell_size_m':RES,'datasets':out},indent=2))
