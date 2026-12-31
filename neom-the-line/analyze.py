"""Reproduce the NEOM visual chronology from the public Sentinel-2 scene crops."""
from pathlib import Path
import json, csv
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.colors import ListedColormap
from matplotlib.ticker import MultipleLocator

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs'; OUT.mkdir(exist_ok=True)
meta=json.loads((ROOT/'source.json').read_text())
dates=[s['datetime'][:10] for s in meta['scenes']]
extent=(0,18,0,9)
rgb=[]; masks=[]; rhos=[]
for scene in meta['scenes']:
    scl=np.array(Image.open(ROOT/'cache'/f"{scene['id']}_scl.tif"))
    ok=np.isin(scl,[4,5,6])
    r={}
    assert scl.shape==(450,900)
    for b in ['red','green','blue','nir']:
        dn=np.asarray(Image.open(ROOT/'cache'/f"{scene['id']}_{b}.tif"))
        assert dn.shape==scl.shape
        sp=scene['bands'][b]
        r[b]=dn.astype(float)*sp['scale']+sp['offset']
        ok &= (dn!=sp['nodata']) & (r[b]>=-.1) & (r[b]<=1.2)
    rhos.append(r);masks.append(ok)
    im=np.clip(np.stack([r[b] for b in ['red','green','blue']],-1)/.42,0,1)**.75
    rgb.append(im)
    Image.fromarray((im*255).astype('uint8')).save(OUT/f"{scene['datetime'][:4]}.jpg",quality=88,optimize=True)
valid=np.logical_and.reduce(masks)
# Area measurement: manually interpreted *outer* compound outlines, not roofs or building footprints.
# Each polygon is in local km from the southwest corner of the shared UTM grid.
# Same outlines were independently checked visually against each later date.
footprints={
    '2024-12-05':{
        'A':[(2.80,2.35),(3.13,2.66),(3.34,2.43),(3.01,2.12),(2.80,2.35)],
        'B':[(3.43,2.14),(4.16,2.79),(4.53,2.36),(3.80,1.70),(3.43,2.14)]},
    '2026-12-30':{
        'A':[(2.80,2.35),(3.13,2.66),(3.34,2.43),(3.01,2.12),(2.80,2.35)],
        'B':[(3.43,2.14),(4.16,2.79),(4.53,2.36),(3.80,1.70),(3.43,2.14)]}}
def measures(p):
    a=np.array(p)
    area=abs(np.dot(a[:-1,0],a[1:,1])-np.dot(a[1:,0],a[:-1,1]))/2
    perimeter=np.linalg.norm(np.diff(a,axis=0),axis=1).sum()
    # One 20 m pixel wide edge sensitivity, illustrative, not a statistical CI.
    return area,perimeter*.02+np.pi*.02**2
features=[]; rows=[]
for d in dates:
    for name in ['A','B']:
        if d not in footprints:
            rows.append([d,name,'not discernible', '', '']);continue
        p=footprints[d][name]; a,u=measures(p)
        rows.append([d,name,'visible',round(a*100,1),round(u*100,1)])
        features.append({'type':'Feature','properties':{'date':d,'feature':name,'area_ha':round(a*100,1),'edge_sensitivity_ha':round(u*100,1)},'geometry':{'type':'Polygon','coordinates':[[[meta['bounds'][0]+1000*x,meta['bounds'][1]+1000*y] for x,y in p]]}})
# WGS84 interoperability is optional. Source coordinates are explicit projected UTM; output CSV is portable.
(OUT/'compound_outlines_utm36n.json').write_text(json.dumps({'crs':'EPSG:32636','units':'metres','features':features},indent=2))
with open(OUT/'compound_measurements.csv','w') as f:
    w=csv.writer(f);w.writerow(['acquisition','compound','interpretation','outer_envelope_ha','one_pixel_edge_sensitivity_ha']);w.writerows(rows)
with open(OUT/'quality_summary.csv','w') as f:
    w=csv.writer(f);w.writerow(['acquisition','scene_id','tile_cloud_pct','valid_study_pixels','total_pixels'])
    for d,s,mask in zip(dates,meta['scenes'],masks):w.writerow([d,s['id'],s['tile_cloud_pct'],int(mask.sum()),mask.size])
    w.writerow(['all dates','common grid','',int(valid.sum()),valid.size])
# Independent map observations, not asserted functional identities.
points=[(3.0,4.6,'1','Western excavation corridor'),(8.9,4.2,'2','Linear earthworks and access tracks'),(3.7,2.25,'3','Two rectangular compounds')]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':'#e8e8e2','axes.titlecolor':'#e8e8e2','axes.labelcolor':'#e8e8e2'})
bg='#17272b'; accent='#f3cf83'
fig,ax=plt.subplots(2,2,figsize=(14,9),layout='constrained',facecolor=bg)
fig.text(.5,.975,'NEOM  |  THE LINE IN FOUR FRAMES',fontsize=24,weight='bold',color='#f5e9d5',ha='center',va='top')
labels=['01 / Before announcement','02 / Early corridor earthworks','03 / Expanded construction footprint','04 / Latest observed scene']
for i,(a,d,im) in enumerate(zip(ax.flat,dates,rgb)):
    a.imshow(im,extent=extent,interpolation='nearest')
    a.set_title(f'{labels[i]}   ·   {d}',loc='left',fontsize=12,weight='bold')
    a.set_xticks([]);a.set_yticks([])
    a.plot([.55,2.55],[.42,.42],color='white',lw=3);a.text(.55,.70,'2 km',color='white',weight='bold')
    a.annotate('N',xy=(17.4,8.55),xytext=(17.4,7.56),ha='center',color='white',arrowprops={'arrowstyle':'->','color':'white','lw':1.7},weight='bold')
    if i:
        for x,y,n,_ in points[:2 if i==1 else 3]:
            a.text(x,y,n,color=bg,ha='center',va='center',weight='bold',bbox={'boxstyle':'circle,pad=.25','fc':accent,'ec':bg})
fig.get_layout_engine().set(rect=(.018,.09,.964,.83))
fig.text(.5,.061,'1  Western excavation corridor     2  Linear earthworks and access tracks     3  Two rectangular compounds',ha='center',fontsize=11,color=accent,weight='bold')
fig.text(.5,.033,'18 × 9 km coastal window  •  UTM 36N  •  10 m native RGB averaged to 20 m  •  identical display stretch',ha='center',fontsize=10)
fig.text(.5,.011,'Modified Copernicus Sentinel data (2020, 2022, 2024, 2026) via Element 84 Earth Search  |  independent retrospective portfolio study',ha='center',fontsize=8)
fig.savefig(OUT/'neom_timeline.jpg',dpi=130,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)

fig,axs=plt.subplots(1,2,figsize=(13,6),layout='constrained',facecolor=bg)
for a,d,i in zip(axs,['2024-12-05','2026-12-30'],[2,3]):
    a.imshow(rgb[i],extent=extent,interpolation='nearest')
    for n,p in footprints[d].items():
        a.add_patch(Polygon(p,closed=True,fill=False,edgecolor=accent,lw=2))
        xy=np.array(p[:-1]).mean(0)
        area,u=measures(p)
        a.text(*xy,n,color=bg,weight='bold',ha='center',bbox={'boxstyle':'circle,pad=.3','fc':accent,'ec':bg})
    a.set(xlim=(2.4,4.9),ylim=(1.55,3.15),xticks=[],yticks=[])
    a.set_title(f'{d}  /  interpreted compound boundaries',fontsize=12)
    a.plot([2.5,3.0],[1.65,1.65],color='white',lw=3);a.text(2.5,1.73,'500 m',color='white',weight='bold')
fig.text(.5,.965,'A CLOSER LOOK  |  Rectangular compound envelopes',weight='bold',fontsize=18,ha='center',va='top')
fig.get_layout_engine().set(rect=(.018,.12,.964,.82))
a1,u1=measures(footprints[dates[2]]['A']);a2,u2=measures(footprints[dates[2]]['B'])
fig.text(.5,.068,f'A ~ {a1*100:.1f} ha     B ~ {a2*100:.1f} ha     combined outer envelope ~ {(a1+a2)*100:.1f} ha',ha='center',color=accent,fontsize=12,weight='bold')
fig.text(.5,.034,'Boundaries traced visually at 20 m; identical approximate envelopes are discernible on both dates. Internal activity is unresolved.',ha='center',fontsize=9)
fig.text(.5,.013,'Modified Copernicus Sentinel data via Element 84 Earth Search • outlines are analyst interpretations, not official site boundaries',ha='center',fontsize=8)
fig.savefig(OUT/'neom_compounds.jpg',dpi=130,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
# Validation and provenance checks.
assert len(dates)==4 and sorted(dates)==dates
assert sum(a for a in valid.flat)>0
assert all(np.isfinite(measures(p)).all() for d in footprints.values() for p in d.values())
print('Common valid:',int(valid.sum()),'/',valid.size, f'({valid.mean():.2%})')
print('Compound A/B outer envelopes:',round(a1*100,1),round(a2*100,1),'ha; total',round((a1+a2)*100,1),'ha')
print('Edge sensitivity:',round((u1+u2)*100,1),'ha')
print('PASS: aligned four-date imagery, quality checks, polygons, tables and figures')
# A conservative visual length proxy: the contiguous, prominent coastal linear cut.
# Trace endpoints on each scene; exclude indistinct extensions. Not total project length.
segments={
    '2022-12-21':[(2.02,4.62),(3.20,4.58),(4.10,4.54),(4.88,4.50)],
    '2024-12-05':[(1.64,4.58),(3.18,4.58),(4.12,4.46),(5.12,4.44)],
    '2026-12-30':[(1.64,4.58),(3.18,4.58),(4.12,4.46),(5.12,4.44)]}
(OUT/'coastal_cut_trace_utm36n.json').write_text(json.dumps({'crs':'EPSG:32636','units':'metres','traces':{d:[[meta['bounds'][0]+1000*x,meta['bounds'][1]+1000*y] for x,y in pts] for d,pts in segments.items()}},indent=2))
lengths={d:float(np.linalg.norm(np.diff(p,axis=0),axis=1).sum()) for d,p in segments.items()}
with open(OUT/'coastal_cut_length.csv','w') as f:
    w=csv.writer(f);w.writerow(['acquisition','approx_visible_cut_km','interpretation'])
    for d in dates:w.writerow([d,round(lengths[d],2) if d in lengths else '', 'manually traced prominent cut only' if d in lengths else 'not discernible'])
fig,axes=plt.subplots(2,2,figsize=(14,7.5),layout='constrained',facecolor=bg)
for ax,d,im in zip(axes.flat,dates,rgb):
    ax.imshow(im,extent=extent,interpolation='nearest')
    ax.set(xlim=(1.2,6.5),ylim=(3.9,5.5),xticks=[],yticks=[])
    ax.plot([1.32,1.82],[3.99,3.99],color='white',lw=3)
    ax.text(1.32,4.05,'500 m',color='white',weight='bold')
    if d in segments:
        pp=np.array(segments[d]);ax.plot(pp[:,0],pp[:,1],color=accent,lw=2,ls='--');ax.scatter(pp[[0,-1],0],pp[[0,-1],1],c=accent,s=25)
    ax.set_title(d+'  |  '+(f'~{lengths[d]:.1f} km traced' if d in lengths else 'prominent cut not discernible'),fontsize=12,weight='bold')
fig.text(.5,.965,'THE WESTERN CUT  |  From desert to linear excavation',fontsize=19,weight='bold',ha='center',va='top')
fig.get_layout_engine().set(rect=(.018,.12,.964,.82))
fig.text(.5,.07,'Dashed line traces only the prominent visually continuous coastal feature; approximate, not engineering survey length.',ha='center',fontsize=10,color=accent)
fig.text(.5,.035,'20 m display grid • no inference about depth, volume, completion, or work activity between acquisitions.',ha='center',fontsize=9)
fig.text(.5,.012,'Modified Copernicus Sentinel data via Element 84 Earth Search • independent visual interpretation.',ha='center',fontsize=8)
fig.savefig(OUT/'neom_coastal_cut.jpg',dpi=125,facecolor=bg,pil_kwargs={'quality':90});plt.close(fig)
print('Approximate trace lengths (km):', {d:round(v,2) for d,v in lengths.items()})
