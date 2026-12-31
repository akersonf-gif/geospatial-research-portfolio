"""Measured terrain change using aligned NOAA Digital Coast elevation surfaces."""
from pathlib import Path
import numpy as np,json,csv,base64,warnings
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm, ListedColormap
from matplotlib.patches import Patch
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs';OUT.mkdir(exist_ok=True)
meta=json.loads((ROOT/'source.json').read_text())
years=[2010,2013,2022];res=meta['cell_size_m'];cellarea=res**2
z=np.stack([np.asarray(Image.open(ROOT/'cache'/f'{y}_aligned.tif')).astype('float64') for y in years])
z[z==-9999]=np.nan
assert z.shape==(3,800,1200)
valid=np.isfinite(z);common=valid.all(axis=0)
# fixed 3-date coverage, not a coastline delineation
thr=.5
thresholds=[0,.25,.5,.75,1,2,3]
area_rows=[]
for i,y in enumerate(years):
    for t in thresholds:
        area_rows.append([y,t,int((common&(z[i]>=t)).sum()),round((common&(z[i]>=t)).sum()*cellarea/1e4,4)])
def write_csv(name,header,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
write_csv('elevation_area.csv',['survey_year','threshold_m_NAVD88','pixels_on_fixed_common_coverage','area_ha'],area_rows)
rows=[]
pair_indices=[(0,1),(1,2),(0,2)]
for i,j in pair_indices:
    d=z[j]-z[i]
    # fixed common footprint where both dates are above 0.5 m
    land=common&(z[i]>=thr)&(z[j]>=thr)
    for t in [.3,.5,.75,1.0]:
        neg=land&(d<-t);pos=land&(d>t)
        rows.append([years[i],years[j],t,int(land.sum()),round(land.sum()*cellarea/1e4,4),
                     round(np.median(d[land]),4),round(neg.sum()*cellarea/1e4,4),round(pos.sum()*cellarea/1e4,4),
                     round((d[neg]*cellarea).sum(),2),round((d[pos]*cellarea).sum(),2)])
write_csv('change_sensitivity.csv',['from_year','to_year','absolute_change_threshold_m','paired_above_0_5m_cells','paired_above_0_5m_ha','median_delta_m','lowering_ha','raising_ha','lowering_volume_m3_signed','raising_volume_m3'],rows)
# Profile through published Old Inlet general location; grid easting 677800, and two neighboring profiles ±400m.
cols=[400,600,800]; ydist=(np.arange(z.shape[1])+0.5)*res
# array row 0 north; increasing y dist south to north
profiles=[]
for col in cols:
    # median within 10 m wide swath to reduce individual-cell noise; require >=3 valid cells.
    strip=z[:,:,col-2:col+3][:,::-1,:]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',RuntimeWarning)
        p=np.nanmedian(strip,axis=2)
    p[np.isfinite(strip).sum(axis=2)<3]=np.nan
    profiles.append(p)
write_csv('profiles.csv',['easting_utm_m','northing_utm_m','z2010_m_NAVD88','z2013_m_NAVD88','z2022_m_NAVD88'],[[676600+(col+.5)*res,4509400+yy,*[round(v,3) if np.isfinite(v) else '' for v in p[:,idx]]] for col,p in zip(cols,profiles) for idx,yy in enumerate(ydist)])
assert common.sum()>100000
assert all(np.isfinite(z[i][common]).all() for i in range(3))
# visual design
bg='#122c33'; ink='#f7f1dc'; muted='#a8ccc9'; gold='#efbf72'
terrain=LinearSegmentedColormap.from_list('coast',['#0b293b','#247e8c','#cce6cf','#edcf94','#cf955b','#865448','#f8f5d1'],N=256)
terrain.set_bad('#263b46')
delta=LinearSegmentedColormap.from_list('delta',['#9b351d','#ed8658','#f6edda','#73c5cb','#1e667d']);delta.set_bad('#263b46')
labels=['AUG 2010 • before Sandy','SEP 2013 • open inlet','NOV 2022 • near closure']
extent=(0,2.4,0,1.6)
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.labelcolor':ink,'axes.titlecolor':ink,'text.color':ink,'xtick.color':muted,'ytick.color':muted})
def mapframe(ax):
    ax.set_xticks(np.arange(0,2.41,.6));ax.set_yticks([0,.4,.8,1.2,1.6]);ax.tick_params(length=0,labelsize=7)
    ax.set_xlabel('Easting from window origin (km)',fontsize=8);ax.set_ylabel('Northing (km)',fontsize=8)
    ax.plot([.08,.58],[.09,.09],lw=3,c='white');ax.text(.08,.125,'500 m',fontsize=8,color='white',weight='bold')
    ax.annotate('N',xy=(2.29,1.5),xytext=(2.29,1.34),ha='center',color='white',arrowprops={'arrowstyle':'->','color':'white'})
def footer(fig,txt,y=.014):fig.text(.5,y,txt,ha='center',fontsize=9,color=muted)
def title(fig,t,subtitle):
    fig.text(.5,.972,t,ha='center',va='top',fontsize=23,weight='bold')
    fig.text(.5,.925,subtitle,ha='center',va='top',fontsize=11,color=muted)
# Main timeline topography plus extent-preserving threshold mask
fig,axs=plt.subplots(2,3,figsize=(15.2,10.1),facecolor=bg)
title(fig,'FIRE ISLAND  |  THE LIFE OF A BREACH','Old Inlet, New York  ·  three airborne LiDAR surveys  ·  2.4 × 1.6 km fixed window')
for i,ax in enumerate(axs[0]):
    im=ax.imshow(z[i],extent=extent,cmap=terrain,vmin=-5,vmax=6,interpolation='nearest')
    mapframe(ax); ax.set_title(labels[i],weight='bold',fontsize=12)
    ax.text(.04,1.5,'Great South Bay',fontsize=9,color='white',weight='bold')
    ax.text(1.55,.12,'Atlantic Ocean',fontsize=8,color='white',weight='bold')
    if i>0:ax.annotate('Old Inlet area',xy=(1.2,.79),xytext=(.25,1.22),color='white',fontsize=9,arrowprops={'arrowstyle':'->','color':'white'})
cm=ListedColormap(['#368e9c','#e3be7c']);cm.set_bad('#263b46')
for i,ax in enumerate(axs[1]):
    area=(common&(z[i]>=thr)).sum()*cellarea/1e4
    m=np.where(common,(z[i]>=thr).astype(float),np.nan)
    ax.imshow(m,extent=extent,cmap=cm,vmin=0,vmax=1,interpolation='nearest')
    for col in cols:ax.axvline((col+.5)*res/1000,color='white',alpha=.65,lw=.8,ls='--')
    mapframe(ax);ax.set_title(f'{area:.2f} ha ≥ +0.50 m NAVD88',fontsize=11,weight='bold')
fig.subplots_adjust(top=.875,bottom=.16,hspace=.28,wspace=.28,left=.055,right=.97)
cb=fig.colorbar(im,ax=axs[0],orientation='horizontal',location='bottom',fraction=.05,pad=.24,aspect=48)
cb.set_label('Survey elevation (m NAVD88)')
fig.legend(handles=[Patch(facecolor='#e3be7c',label='≥ 0.50 m'),Patch(facecolor='#368e9c',label='< 0.50 m'),Patch(facecolor='#263b46',label='No shared coverage')],loc='lower center',bbox_to_anchor=(.5,.065),ncols=3,frameon=False,labelcolor=ink)
footer(fig,'Dark slate = no data. Lower row uses identical 1.057 km² coverage; elevation threshold is not a legally defined shoreline.')
fig.savefig(OUT/'fire_island_timeline.jpg',dpi=105,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
# Difference terrain + cross section science plate
fig,axs=plt.subplots(2,2,figsize=(13.5,9.5),facecolor=bg)
title(fig,'FROM EROSION TO REBUILDING','Fixed overlap · elevation differences and transects, not storm-only attribution')
for ax,(i,j) in zip(axs[0],pair_indices[:2]):
    d=np.where(common,z[j]-z[i],np.nan)
    p=ax.imshow(d,extent=extent,cmap=delta,norm=TwoSlopeNorm(vmin=-3,vcenter=0,vmax=3))
    mapframe(ax);ax.set_title(f'{years[i]} → {years[j]} | Δz (m)',weight='bold',fontsize=12)
    for col in cols:ax.axvline((col+.5)*res/1000,color='white',alpha=.6,lw=.7,ls='--')
for ax,col,prof in zip(axs[1],cols[1:],profiles[1:]):
    ax.set_facecolor('#1d3b43')
    for i,y in enumerate(years):ax.plot(ydist/1000,prof[i],lw=1.75,label=str(y),color=[gold,'#e47b65','#78d3d3'][i])
    ax.axhline(.5,color='white',ls=':',lw=.8);ax.set_ylim(-5,7);ax.set_xlim(0,1.6);ax.set_title(f'Transect at E = {676600+(col+.5)*res:.0f} m',weight='bold')
    ax.set_xlabel('Distance northward (km)');ax.set_ylabel('Elevation (m NAVD88)');ax.grid(alpha=.15);ax.legend(frameon=False)
fig.subplots_adjust(top=.875,bottom=.10,hspace=.43,wspace=.28,left=.08,right=.97)
cb=fig.colorbar(p,ax=axs[0],orientation='horizontal',location='bottom',fraction=.05,pad=.26,aspect=45);cb.set_label('Elevation change (m) • red: lowering | blue: raising')
footer(fig,'Profiles are medians of five neighboring 2 m cells; missing input data remain visible as gaps. Difference colors saturate at ±3 m.')
fig.savefig(OUT/'fire_island_change.jpg',dpi=110,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
# 3D perspective, honest vertical exaggeration; same x,y,z scales.
fig=plt.figure(figsize=(15,6.5),facecolor=bg)
title(fig,'THE TERRAIN IN THREE DIMENSIONS','Same map extent, elevations, viewing angle and color scale  ·  exaggerated relief reveals dunes and inlet form')
# sample 8m for rendering only
xx,yy=np.meshgrid((np.arange(0,1200,4)+.5)*2/1000,(1599-np.arange(0,800,4)*2)/1000)
for i in range(3):
    ax=fig.add_subplot(1,3,i+1,projection='3d',facecolor=bg)
    surface=z[i,::4,::4]
    ax.plot_surface(xx,yy,surface,cmap=terrain,vmin=-5,vmax=6,rcount=200,ccount=300,linewidth=0,antialiased=False)
    ax.set_title(labels[i],weight='bold');ax.set_zlim(-6,7);ax.set_box_aspect((2.4,1.6,.37));ax.set_zticks([-5,0,5]);ax.tick_params(labelsize=7,pad=1)
    ax.view_init(27,-73);ax.set(xlim=(0,2.4),ylim=(0,1.6),xlabel='E (km)',ylabel='N (km)',zlabel='')
    ax.set_xticks([0,1,2]);ax.set_yticks([0,.8,1.6]);ax.grid(False)
    for axis in (ax.xaxis,ax.yaxis,ax.zaxis):axis.pane.set_facecolor('#263b46')
fig.subplots_adjust(top=.87,bottom=.10,left=.025,right=.92,wspace=.13)
footer(fig,'Approx. 28× vertical exaggeration; elevations retain original metre values. 8 m rendering samples from 2 m analysis grid; gaps remain gaps.')
fig.savefig(OUT/'fire_island_3d.jpg',dpi=110,facecolor=bg,pil_kwargs={'quality':90});plt.close(fig)
# Statistical elevation area sensitivity plate
fig,ax=plt.subplots(1,2,figsize=(12.5,5.8),facecolor=bg)
title(fig,'A MEASURABLE COASTLINE TRANSFORMATION','Terrain area on a fixed footprint & thresholded elevation change over persistent higher ground')
for a in ax:
    a.set_facecolor('#1d3b43');a.grid(alpha=.17)
for i,y in enumerate(years):
    subset=np.array([r[1:] for r in area_rows if r[0]==y])
    ax[0].plot(subset[:,0],subset[:,2],marker='o',lw=2,c=[gold,'#e47b65','#78d3d3'][i],label=str(y))
ax[0].set(xlabel='Elevation cut-off (m NAVD88)',ylabel='Area above threshold (ha)',title='Threshold sensitivity');ax[0].legend(frameon=False)
sel=[r for r in rows if r[2]==.5]
xs=np.arange(3)
ax[1].bar(xs-.18,[-r[6] for r in sel],.36,color='#e47b65',label='Lowering')
ax[1].bar(xs+.18,[r[7] for r in sel],.36,color='#78d3d3',label='Raising')
ax[1].set_xticks(xs,[f'{r[0]}–{r[1]}' for r in sel]);ax[1].axhline(0,c='white',lw=.7);ax[1].set(ylabel='Area (ha, signed for display)',title='Absolute change >0.50 m')
ax[1].legend(frameon=False)
fig.subplots_adjust(top=.79,bottom=.19,left=.09,right=.97,wspace=.34)
footer(fig,'Threshold 0.50 m is a pragmatic sensitivity screen, not a statistically calibrated detection limit. See complete CSV for other thresholds.')
fig.savefig(OUT/'fire_island_metrics.jpg',dpi=110,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
# interactive canvas assets, downsample display independently; map indicators not additional geoprocessing
for i,y in enumerate(years):
    for kind,arr,cmap,low,high in [('elev',z[i],terrain,-5,6),('above',np.where(common,(z[i]>=thr).astype(float),np.nan),cm,0,1)]:
        rgba=cmap(np.ma.masked_invalid((arr-low)/(high-low)),bytes=True)
        Image.fromarray(rgba[:,:,:3]).resize((900,600),Image.Resampling.NEAREST).save(OUT/f'{kind}_{y}.jpg',quality=90,optimize=True)
report={'common_pixels':int(common.sum()),'common_area_ha':float(common.sum()*cellarea/1e4),'survey_valid_cells':{str(y):int(valid[i].sum()) for i,y in enumerate(years)},'area_at_0_5_ha':{str(r[0]):r[3] for r in area_rows if r[1]==.5},'change_at_0_5':sel}
(OUT/'metrics.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2));print('PASS: common footprint, threshold sensitivity, 3D surfaces, transects, maps, and reproducible outputs')
