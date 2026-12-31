"""Download exact public source scenes and aligned native-grid crops."""
import json, pathlib, hashlib, urllib.request
from osgeo import gdal
gdal.UseExceptions()
gdal.SetConfigOption('GDAL_DISABLE_READDIR_ON_OPEN','EMPTY_DIR')
gdal.SetConfigOption('CPL_VSIL_CURL_ALLOWED_EXTENSIONS','.tif')
p=pathlib.Path(__file__).resolve().parent
cache=p/'cache';cache.mkdir(exist_ok=True)
bounds=[657640,3110820,675640,3119820] # UTM 36N, 18 x 9 km
ids=['S2A_36RXS_20201221_0_L2A','S2A_36RXS_20221221_0_L2A','S2B_36RXS_20241205_0_L2A','S2C_36RXS_20261230_0_L2A']
scenes=[]
prior=json.loads((p/'source.json').read_text()) if (p/'source.json').exists() else None
for scene in ids:
 url='https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/'+scene
 f=json.load(urllib.request.urlopen(url,timeout=30))
 entry={'id':scene,'datetime':f['properties']['datetime'],'tile_cloud_pct':f['properties']['eo:cloud_cover'],'stac_url':url,'bands':{}}
 for b in ['red','green','blue','nir','scl']:
  a=f['assets'][b]
  path=cache/f'{scene}_{b}.tif'
  if not path.exists():
   ds=gdal.Open('/vsicurl/'+a['href'])
   gt=ds.GetGeoTransform()
   assert gt[1]==(20 if b=='scl' else 10)
   assert all(abs((v-o)/gt[1]-round((v-o)/gt[1]))<1e-6 for v,o in [(bounds[0],gt[0]),(bounds[3],gt[3])])
   # Average native 10 m values to a shared 20 m grid for efficient display.
   gdal.Translate(str(path),ds,projWin=[bounds[0],bounds[3],bounds[2],bounds[1]],xRes=20,yRes=20,resampleAlg='nearest' if b=='scl' else 'average',format='GTiff',creationOptions=['COMPRESS=DEFLATE'])
  # Verify crop dimensions and alignment, including cached crops.
  ds_crop=gdal.Open(str(path)); assert (ds_crop.RasterXSize,ds_crop.RasterYSize)==(900,450)
  assert ds_crop.GetGeoTransform()==(bounds[0],20.,0.,bounds[3],0.,-20.)
  entry['bands'][b]={'url':a['href'],**a['raster:bands'][0],'crop_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
  if prior:
   old=next(s for s in prior['scenes'] if s['id']==scene)['bands'][b]
   if old['crop_sha256']!=entry['bands'][b]['crop_sha256']: print('NOTE: crop byte hash differs from archived snapshot; check provider or GDAL encoding version.')
  print(scene,b,flush=True)
 scenes.append(entry)
json.dump({'crs':'EPSG:32636','bounds':bounds,'grid_m':20,'native_rgb_nir_m':10,'native_scl_m':20,'scenes':scenes,'attribution':'Contains modified Copernicus Sentinel data (2020, 2022, 2024, 2026), via Element 84 Earth Search.'},open(p/'source.json','w'),indent=2)
