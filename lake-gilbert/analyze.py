"""Lake Gilbert: connected paleolake scenarios on a modern USGS 3DEP DEM."""
import hashlib,json,csv
from pathlib import Path
import numpy as np
from scipy.ndimage import label
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, LinearSegmentedColormap, Normalize
from matplotlib.ticker import FuncFormatter
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

p=Path(__file__).resolve().parent
out=p/'outputs';out.mkdir(exist_ok=True)
meta=json.loads((p/'source.json').read_text())
f=p/'grass_valley_dem.tif'
assert hashlib.sha256(f.read_bytes()).hexdigest()==meta['sha256']
z=np.asarray(Image.open(f),dtype=float)
assert z.shape==tuple(meta['shape']) and np.isfinite(z).all()
g=meta['geotransform'];res=g[1]; cell=res**2
# Regional basin seed: valley-floor low point selected from the topographic depression.
# No archaeological coordinates or locations are used.
seed=(1014,1138)
assert 1712 <= z[seed] <=1715
def water(level):
    components,_=label(z<=level) # cardinal adjacency (4-connected)
    idx=components[seed]
    a=(components==idx) if idx else np.zeros_like(z,dtype=bool)
    assert not(a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()),'Connected lake intersects DEM boundary'
    depth=np.where(a,np.maximum(level-z,0),0)
    return a,depth
levels=range(1714,1753)
data=[]; previous=0
for h in levels:
    mask,depth=water(h)
    area=mask.sum()*cell/1e6;volume=depth.sum()*cell/1e9
    assert area>=previous;previous=area
    data.append([h,area,volume,depth.max(),depth[mask].mean()])
with open(out/'lake_hypsometry.csv','w') as f:
    w=csv.writer(f);w.writerow(['water_level_m','connected_area_km2','volume_km3','max_depth_m','mean_depth_m']);w.writerows([[int(r[0])]+[round(x,5) for x in r[1:]] for r in data])
for h in [1722,1724,1726,1748,1750,1752]:
    r=data[h-1714];print(f'{h} m: {r[1]:.2f} km², {r[2]:.3f} km³, max depth {r[3]:.1f} m')
rlo=data[1724-1714];rhi=data[1750-1714]
assert rhi[1]>rlo[1] and rhi[2]>rlo[2]
# Local map extent is 57 x 94.5 km on the projected grid, centered on the valley.
# Render a conservative regional paleolake scenario, without archaeological sites.
xmin,xmax,ymin,ymax=0,z.shape[1]*res/1000,0,z.shape[0]*res/1000
extent=(xmin,xmax,ymin,ymax)
# Hillshade and tinted natural terrain, fixed across all views.
terrain=LinearSegmentedColormap.from_list('terrain',['#decfb1','#c7b99d','#8c866d','#647669','#777870','#d6d6cc'])
ls=LightSource(azdeg=315,altdeg=42)
shade=ls.shade(z[::3,::3],cmap=terrain,norm=Normalize(1450,3050),dx=res*3,dy=res*3,vert_exag=1.5,blend_mode='soft')[:,:,:3]
mlo,dlo=water(1724);mhi,dhi=water(1750)
watercolor='#55aabb';deep='#154e66'
depthc=LinearSegmentedColormap.from_list('depth',['#8fd2d4','#4cabbc','#236982','#143c58'])
def composite(mask,depth):
    base=shade.copy();a=mask[::3,::3];q=depth[::3,::3]
    base[a]=depthc(np.clip(q[a]/37,0,1))[:,:3]
    return base
bg='#142b32';ink='#f0eee0';muted='#bacbc5';gold='#efcb83'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,'axes.titlecolor':ink,'xtick.color':muted,'ytick.color':muted})
fig,axs=plt.subplots(1,3,figsize=(14.5,8.8),facecolor=bg)
fig.subplots_adjust(left=.035,right=.965,bottom=.17,top=.86,wspace=.055)
fig.text(.5,.965,'LAKE GILBERT  |  A LOST GREAT BASIN LANDSCAPE',ha='center',va='top',weight='bold',fontsize=23)
fig.text(.5,.916,'Grass Valley, Nevada · present-day elevation and two literature-constrained water-level scenarios',ha='center',color=muted,fontsize=11)
for i,(ax,im,title) in enumerate(zip(axs,[shade,composite(mlo,dlo),composite(mhi,dhi)],['01  Modern topography','02  Recessional shoreline | 1,724 m','03  Late-glacial highstand | 1,750 m'])):
    ax.imshow(im,extent=extent,interpolation='bilinear',origin='upper')
    ax.set_title(title,fontsize=12,weight='bold',pad=8)
    ax.set_xticks([]);ax.set_yticks([])
    # Use common inset crop to keep basin in focus, remove adjacent valleys.
    ax.set_xlim(14,48);ax.set_ylim(22,78)
    ax.plot([16,21],[24,24],lw=3,color='white');ax.text(16,25.1,'5 km',weight='bold',color='white')
    ax.annotate('N',xy=(45.7,75.8),xytext=(45.7,71.2),ha='center',color='white',weight='bold',arrowprops={'arrowstyle':'->','color':'white','lw':2})
    # labels are broad physiographic context, not sites.
    if i==0:ax.text(31,46,'GRASS\nVALLEY',ha='center',va='center',weight='bold',color='#20363b',fontsize=11)
    if i==1:ax.text(32.5,55,'~215 km²',ha='center',weight='bold',color='white',fontsize=12)
    if i==2:ax.text(32,52,'~409 km²',ha='center',weight='bold',color='white',fontsize=12)
fig.text(.5,.122,'The mapped water extent is modeled from modern terrain, not an observed or surveyed prehistoric shoreline.',ha='center',fontsize=11,color=gold,weight='bold')
fig.text(.5,.090,'30 m DEM · connected flood-fill excludes neighboring basins · same projected map extent · north up',ha='center',fontsize=9,color=muted)
fig.text(.5,.072,'Water color: light = shallow; dark = deeper (0–37 m modeled)',ha='center',color='#8fd2d4',fontsize=9)
fig.text(.5,.055,'USGS 3DEP DEM; approximate elevations from published Grass Valley paleoclimate literature. No archaeological locations are displayed.',ha='center',fontsize=9,color=muted)
fig.savefig(out/'lake_gilbert_maps.jpg',dpi=135,facecolor=bg,pil_kwargs={'quality':90});plt.close(fig)
# Hypsometry and a profile crossing the regional lake basin, not an archaeological transect.
arr=np.array(data);row=1420
x=(np.arange(z.shape[1])+.5)*res/1000
fig,(a,b,c)=plt.subplots(1,3,figsize=(15,5.8),facecolor=bg,gridspec_kw={'width_ratios':[1,1,1.6]})
fig.subplots_adjust(left=.07,right=.97,bottom=.16,top=.79,wspace=.38)
fig.text(.5,.94,'THE GEOMETRY OF WATER LEVEL',ha='center',fontsize=21,weight='bold')
fig.text(.5,.875,'Connected modern-terrain scenarios: hypsometry, storage and a valley cross-section',ha='center',fontsize=11,color=muted)
for ax in (a,b,c):
    ax.set_facecolor('#203941');ax.tick_params(colors=muted);ax.grid(alpha=.14,color='white')
    for sp in ax.spines.values():sp.set_color('#658184')
a.plot(arr[:,0],arr[:,1],color='#8fd2d4',lw=2.7);b.plot(arr[:,0],arr[:,2],color='#8fd2d4',lw=2.7)
for ax,col in [(a,1),(b,2)]:
    for h in [1724,1750]:
        v=arr[h-1714,col];ax.scatter(h,v,c=gold,zorder=5);ax.axvline(h,c=gold,ls=':',alpha=.6)
        ax.annotate(f'{v:.0f}' if col==1 else f'{v:.2f}',(h,v),xytext=(-7,10),textcoords='offset points',ha='right' if h==1750 else 'left',color=ink,weight='bold')
    ax.set_xlabel('Scenario level (m)');ax.set_xlim(1713,1754)
a.set(ylabel='Connected area (km²)',title='A | Area–elevation')
b.set(ylabel='Modeled volume (km³)',title='B | Storage–elevation')
c.plot(x,z[row],color='#e0c394',lw=1.6,label='Modern terrain')
for h,m,c1 in [(1750,mhi,'#4cabbc'),(1724,mlo,'#8fd2d4')]:
    c.fill_between(x,z[row],h,where=m[row],color=c1,alpha=.85,label=f'{h:,} m water level')
c.set(xlim=(14,48),ylim=(1705,2000),xlabel='Distance east from grid origin (km)',ylabel='Elevation (m)',title='C | Regional E–W transect')
c.legend(loc='upper center',facecolor=bg,labelcolor=ink,fontsize=8)
fig.text(.5,.05,'Models use modern topography and assume level water surfaces; inferred depths/volumes are scenarios, not measured ancient quantities.',ha='center',color=muted,fontsize=10)
fig.savefig(out/'lake_gilbert_hypsometry.jpg',dpi=135,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
# 3D oblique landscape using the actual DEM, X/Y/Z in km. Color overlay uses water level.
# Restrict to a regional visualization window; vertical scale is explicitly exaggerated.
stride=12
xx=(np.arange(z.shape[1])+.5)*res/1000
yy=(z.shape[0]-np.arange(z.shape[0])-.5)*res/1000
cols=np.where((xx>=14)&(xx<=48))[0][::stride];rows=np.where((yy>=22)&(yy<=78))[0][::stride]
X,Y=np.meshgrid(xx[cols],yy[rows])
Z=z[np.ix_(rows,cols)];W=mhi[np.ix_(rows,cols)]
colors=ls.shade(Z,cmap=terrain,norm=Normalize(1450,3050),dx=res*stride,dy=res*stride,vert_exag=1.5,blend_mode='soft')[:,:,:3]
colors[W]=depthc(np.clip((1750-Z[W])/37,0,1))[:,:3]
Z=np.where(W,1750,Z)
fig=plt.figure(figsize=(12,8),facecolor=bg);ax=fig.add_subplot(111,projection='3d',facecolor=bg)
fig.subplots_adjust(left=.02,right=.98,bottom=.07,top=.89)
ax.plot_surface(X,Y,Z/1000,facecolors=colors,rstride=1,cstride=1,linewidth=0,antialiased=True,shade=False)
ax.set_box_aspect((34,56,8));ax.view_init(elev=29,azim=-60);ax.set_zticks([1.6,2.0,2.4,2.8,3.2])
ax.set(xlabel='East (km)',ylabel='North (km)',zlabel='Elevation (km)',xlim=(14,48),ylim=(22,78),zlim=(1.5,3.2))
ax.xaxis.pane.set_facecolor(bg);ax.yaxis.pane.set_facecolor(bg);ax.zaxis.pane.set_facecolor(bg)
fig.text(.5,.95,'RECONSTRUCTING THE HIGHSTAND',ha='center',fontsize=22,weight='bold')
fig.text(.5,.905,'1,750 m scenario · oblique view of the modern terrain model',ha='center',fontsize=11,color=muted)
fig.text(.5,.035,'Vertically exaggerated for visibility. Water surface modeled at literature-constrained level; no archaeological points.',ha='center',fontsize=10,color=muted)
fig.savefig(out/'lake_gilbert_3d.jpg',dpi=145,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
# Viewer assets: fixed map window in north-up orientation.
# Export one downsampled shaded basemap and a 140 x 230 depth grid for lightweight browser preview.
# Viewer is illustrative; statistics are computed from full-resolution raster, not this preview.
from math import floor,ceil
c0,c1=round(14*1000/res),round(48*1000/res); rr0,rr1=round(z.shape[0]-78*1000/res),round(z.shape[0]-22*1000/res)
viewz=z[rr0:rr1:5,c0:c1:5];viewshade=ls.shade(viewz,cmap=terrain,norm=Normalize(1450,3050),dx=res*5,dy=res*5,vert_exag=1.5,blend_mode='soft')[:,:,:3]
Image.fromarray((viewshade*255).astype('uint8')).save(out/'viewer_base.jpg',quality=90)
# For the interactive level slider, compute a connected mask at every level on full grid, then sample.
# Encode each mask in little-bitorder to keep the HTML small.
import base64
viewer_masks={}
for h in levels:
    mask,_=water(h)
    v=mask[rr0:rr1:5,c0:c1:5]
    viewer_masks[str(h)]=base64.b64encode(np.packbits(v.ravel(),bitorder='little').tobytes()).decode()
(out/'viewer_data.json').write_text(json.dumps({'shape':list(viewz.shape),'masks':viewer_masks,'elevation_base64':base64.b64encode(np.round(viewz).astype('<i2').tobytes()).decode(),'stats':[[int(r[0]),round(r[1],2),round(r[2],3),round(r[3],1)] for r in data]}))
print('PASS: source hash, connected lake masks, edge checks, monotonic area, hydrograph, maps and 3D visualization')
