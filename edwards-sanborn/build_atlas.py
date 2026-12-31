from pathlib import Path
import os,csv,json
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
os.environ.setdefault('MPLCONFIGDIR','/tmp/edwards_mpl')
from osgeo import gdal
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, LightSource, Normalize
from matplotlib.cm import ScalarMappable
from matplotlib.patches import Rectangle
from qgis.core import *
from qgis.PyQt.QtGui import QColor
root=Path(__file__).resolve().parent
gdal.UseExceptions()
d=gdal.Open(str(root/'antelope_dem.tif')); z=d.ReadAsArray().astype(float)
gt=d.GetGeoTransform(); res=abs(gt[1]); extent=(gt[0]/1000,(gt[0]+gt[1]*d.RasterXSize)/1000,(gt[3]+gt[5]*d.RasterYSize)/1000,gt[3]/1000)
assert z.shape==(480,650) and np.isfinite(z).all() and 400<z.min()<1000 and z.max()>1500
gdal.DEMProcessing(str(root/'hillshade.tif'),str(root/'antelope_dem.tif'),'hillshade',computeEdges=True,creationOptions=['COMPRESS=DEFLATE'])
gdal.DEMProcessing(str(root/'slope.tif'),str(root/'antelope_dem.tif'),'slope',computeEdges=True,creationOptions=['COMPRESS=DEFLATE'])
with (root/'metrics.csv').open(newline='') as f:
 rows=list(csv.DictReader(f))
vals={r['metric']:int(r['value']) for r in rows}
assert len(vals)==len(rows) and all(v>=0 for v in vals.values())
assert vals['sites_initial_eligible']+vals['sites_new']==vals['sites_total']
assert vals['data_recovery']<=vals['sites_total']
assert vals['final_lease']<=vals['candidate_lease']<=vals['evaluated_area']
derived={'recovery_share_pct':100*vals['data_recovery']/vals['sites_total'],'new_share_pct':100*vals['sites_new']/vals['sites_total'],'final_share_of_evaluated_pct':100*vals['final_lease']/vals['evaluated_area'],'cell_size_m':res,'regional_elevation_min_m':float(z.min()),'regional_elevation_max_m':float(z.max()),'regional_median_m':float(np.median(z))}
(root/'derived.json').write_text(json.dumps(derived,indent=2))
app=QgsApplication([],False);app.initQgis()
project=QgsProject.instance();project.setCrs(QgsCoordinateReferenceSystem('EPSG:26911'));project.setFilePathStorage(Qgis.FilePathType.Relative);project.setTitle('Desert archives | Edwards solar archaeology')
for fn,label in [('hillshade.tif','Regional terrain hillshade (USGS)'),('slope.tif','Regional terrain slope (degrees)'),('antelope_dem.tif','USGS elevation — broad Antelope Valley context')]:
 l=QgsRasterLayer(str(root/fn),label);assert l.isValid()
 if fn=='antelope_dem.tif':
  shader=QgsColorRampShader();shader.setColorRampType(QgsColorRampShader.Interpolated);shader.setColorRampItemList([QgsColorRampShader.ColorRampItem(v,QColor(c),str(v)+' m') for v,c in [(500,'#c6ac83'),(750,'#e1d1ab'),(1000,'#9b9271'),(1400,'#7c8076'),(2050,'#eae7df')]])
  rs=QgsRasterShader();rs.setRasterShaderFunction(shader);l.setRenderer(QgsSingleBandPseudoColorRenderer(l.dataProvider(),1,rs))
 project.addMapLayer(l);project.layerTreeRoot().findLayer(l.id()).setItemVisibilityChecked(fn=='antelope_dem.tif')
 if fn=='antelope_dem.tif': project.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(l.extent(),l.crs()))
table=QgsVectorLayer(str(root/'metrics.csv'),'Published archaeological counts (no locations)','ogr');assert table.isValid();project.addMapLayer(table)
assert project.write(str(root/'Desert_Archives.qgz'))
# clean, editorial layout 
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titleweight':'bold','text.color':'#42372b','axes.labelcolor':'#42372b','xtick.color':'#655748','ytick.color':'#655748'})
fig=plt.figure(figsize=(16,10),facecolor='#f7f3eb')
fig.text(.05,.930,'DESERT ARCHIVES',fontsize=34,fontweight='bold',color='#35271f')
fig.text(.05,.887,'Edwards Sanborn  /  archaeology at the edge of renewable energy',fontsize=15,color='#765e4a')
fig.text(.95,.940,'01  /  CULTURAL RESOURCE MANAGEMENT',ha='right',fontsize=9,fontweight='bold',color='#a67344')
fig.text(.05,.853,'Independent GIS portfolio study · Statistical Research, Inc. fieldwork context · Public evidence only',fontsize=10)
ax=fig.add_axes([.05,.325,.56,.49]);cmap=LinearSegmentedColormap.from_list('sand',['#b89972','#e2c8a0','#b5a58b','#7d6a5a','#a99a85','#f1e9dc'])
shade=LightSource(azdeg=315,altdeg=43).shade(z,cmap=cmap,vert_exag=2,dx=res,dy=res,blend_mode='soft')
ax.imshow(shade,extent=extent,origin='upper');ax.set_xlabel('Easting (km), NAD83 / UTM 11N');ax.set_ylabel('Northing (km)');ax.set_title('01  |  Antelope Valley regional terrain',loc='left',pad=12)
ax.text(.02,.025,'USGS 3DEP · ~113 m exported grid\nNot a site or project boundary map',transform=ax.transAxes,fontsize=9,bbox=dict(fc='#f7f3eb',ec='none',alpha=.9,pad=5))
ax.annotate('N',xy=(.965,.92),xytext=(.965,.81),xycoords='axes fraction',ha='center',arrowprops=dict(arrowstyle='-|>',color='#35271f'),color='#35271f',fontweight='bold')
x=extent[1]-13;y=extent[2]+2;ax.plot([x,x+10],[y,y],color='#35271f',lw=3);ax.text(x+5,y+1,'10 km',ha='center',fontsize=8)
for sp in ax.spines.values():sp.set_color('#c8c3b8')
cbar=fig.colorbar(ScalarMappable(norm=Normalize(vmin=z.min(),vmax=z.max()),cmap=cmap),cax=fig.add_axes([.22,.267,.23,.013]),orientation='horizontal')
cbar.set_label('Elevation (m), before relief shading',fontsize=9);cbar.outline.set_visible(False);cbar.ax.tick_params(labelsize=8,length=2)
a=fig.add_axes([.65,.65,.30,.17]);labels=['Evaluated','Candidate lease','Actual area'];n=[vals[k] for k in ('evaluated_area','candidate_lease','final_lease')];a.barh(labels,n,color=['#b8a58d','#b68c62','#9d4b33']);a.invert_yaxis();a.set_xlim(0,max(n)*1.167);a.set_title('02  |  Development land decisions',loc='left');a.set_xlabel('Acres');a.set_facecolor('#f7f3eb')
for i,v in enumerate(n):a.text(v+100,i,f'{v:,}',va='center',fontweight='bold')
for s in a.spines.values():s.set_visible(False)
a.tick_params(length=0)
initial=vals['sites_initial_eligible']; new=vals['sites_new']; recovery=vals['data_recovery']; total=vals['sites_total']
b=fig.add_axes([.65,.38,.30,.18]);b.barh(['Reported total'],[initial],color='#b68c62',label='Initial eligible / contributing');b.barh(['Reported total'],[new],left=[initial],color='#9d4b33',label='Newly identified');b.barh(['Data recovery'],[recovery],color='#5c4841');b.invert_yaxis();b.set_xlim(0,total*1.108);b.set_title('03  |  Archaeological investigation',loc='left');b.set_xlabel('Reported sites');b.set_facecolor('#f7f3eb')
for s in b.spines.values():s.set_visible(False)
b.tick_params(length=0);b.text(initial/2,.09,str(initial),ha='center',va='center',color='white',fontweight='bold');b.text(initial+new/2,.09,str(new),ha='center',va='center',color='white',fontweight='bold');b.text(recovery/2,1,str(recovery),ha='center',va='center',color='white',fontweight='bold');b.text(initial/2,-.13,'initial eligible',ha='center',va='center',color='white',fontsize=8);b.text(initial+new/2,-.13,'newly identified',ha='center',va='center',color='white',fontsize=8)
fig.text(.65,.295,f'{derived["recovery_share_pct"]:.1f}%  /  data recovery share',fontsize=15,fontweight='bold',color='#9d4b33')
fig.text(.65,.262,f'{recovery} of {total} reported sites; not a measure of sites destroyed.',fontsize=9)
fig.text(.05,.205,'04  |  Evidence to mitigation',fontsize=13,fontweight='bold')
steps=[('IDENTIFY',f'{total} reported sites'),('CONSULT','Tribal and agency review'),('AVOID / RECOVER',f'{vals["treatment_exclusions"]} treatment exclusions;\n{recovery} data recovery sites'),('COMMUNICATE','2025 SRI public StoryMap')]
for i,(title,sub) in enumerate(steps):
 x=.05+i*.23;fig.add_artist(Rectangle((x,.078),.215,.105,transform=fig.transFigure,facecolor='#e6dfd1',edgecolor='none'))
 fig.text(x+.012,.153,title,fontsize=10,fontweight='bold',color='#35271f');fig.text(x+.012,.104,sub,fontsize=10,linespacing=1.35)
fig.text(.05,.035,'Sources: DoD Cultural Resources Update, Summer 2023 pp. 2–3; SRI Edwards Story Map (2025); USGS 3DEP. No site locations or private records. Counts are program-level.',fontsize=9,color='#655748')
fig.savefig(root/'Desert_Archives_Atlas.jpg',dpi=160,facecolor=fig.get_facecolor());fig.savefig(root/'Desert_Archives_Atlas.pdf',dpi=160,facecolor=fig.get_facecolor());plt.close(fig)
print('PASS: 3 raster layers + nonspatial public counts, source grid and all aggregate arithmetic verified.')
# Avoid QGIS shutdown errors (objects held by singleton)
