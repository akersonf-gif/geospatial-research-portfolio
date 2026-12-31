"""Public street geometry, 30m surface-context profile and hypothetical monitoring effort scenarios."""
from pathlib import Path
import json,csv,hashlib,math
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, LinearSegmentedColormap,Normalize
from matplotlib.patches import Rectangle,Polygon
p=Path(__file__).resolve().parent
out=p/'outputs';out.mkdir(exist_ok=True)
meta=json.loads((p/'source.json').read_text());geo=json.loads((p/'street_geometry.json').read_text())
assert hashlib.sha256((p/'terrain.tif').read_bytes()).hexdigest()==meta['dem_sha256']
assert hashlib.sha256((p/'street_geometry.json').read_bytes()).hexdigest()==meta['derived_geometry_sha256']
z=np.asarray(Image.open(p/'terrain.tif'),dtype=float)
assert tuple(z.shape)==tuple(meta['dem_size'][::-1]) and np.isfinite(z).all()
g=meta['dem_geo_transform'];left,top=g[0],g[3];res=g[1]
bottom=top-z.shape[0]*res;right=left+z.shape[1]*res
target=next(w for w in geo['ways'] if w['id']==geo['target_way'])
xy=np.array(target['utm'])[::-1] # public pedestrian way, north to south
segment=np.linalg.norm(np.diff(xy,axis=0),axis=1);chain=np.r_[0,np.cumsum(segment)];L=chain[-1]
assert 550<L<620
# Sample generalized DSM, NOT pavement elevation, using bilinear interpolation.
s=np.r_[np.arange(0,L,30.),L]
sample=np.column_stack([np.interp(s,chain,xy[:,0]),np.interp(s,chain,xy[:,1])])
cols=(sample[:,0]-left)/res-.5;rows=(top-sample[:,1])/res-.5
el=map_coordinates(z,[rows,cols],order=1,mode='nearest')
assert len(el)==len(s) and np.isfinite(el).all()
with open(out/'public_route_profile.csv','w') as f:
 w=csv.writer(f);w.writerow(['distance_along_public_path_m','generalized_surface_elevation_m']);w.writerows(zip(np.round(s,2),np.round(el,2)))
# 100m generalized documentation bins, not actual field records nor excavation units.
widths=[.5,1.,1.5,2.]
bins=np.r_[np.arange(0,L,100.),L]
with open(out/'route_documentation_bins.csv','w') as f:
 w=csv.writer(f);w.writerow(['illustrative_record_bin','from_m','to_m','length_m']);w.writerows([[i+1,round(a,2),round(b,2),round(b-a,2)] for i,(a,b) in enumerate(zip(bins,bins[1:]))])
with open(out/'illustrative_monitoring_effort.csv','w') as f:
 w=csv.writer(f);w.writerow(['assumed_trench_width_m','length_public_route_m','hypothetical_plan_area_m2']);w.writerows([[width,round(L,2),round(width*L,2)] for width in widths])
# These estimates quantify hypothetical field-record coverage, not verified pipe or trench geometry.
summary={'mapped_path_length_m':round(L,2),'published_wider_program_extent_m_approx':700,'path_vertices':len(xy),'surface_context_elevation_min_m':round(el.min(),1),'surface_context_elevation_max_m':round(el.max(),1),'hypothetical_100m_documentation_bins':len(bins)-1,'assumed_width_scenarios_m':widths}
summary.update({'endpoint_distance_m':round(float(np.linalg.norm(xy[-1]-xy[0])),2),'path_to_endpoint_ratio':round(float(L/np.linalg.norm(xy[-1]-xy[0])),3),'segment_count':len(segment),'median_digitized_segment_length_m':round(float(np.median(segment)),2)})
(out/'summary.json').write_text(json.dumps(summary,indent=2))
bg='#252b32';ink='#efe7d5';muted='#b7c7c1';gold='#efc581';teal='#d5a171'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.titlecolor':ink,'axes.labelcolor':ink,'xtick.color':muted,'ytick.color':muted})
cmap=LinearSegmentedColormap.from_list('earth',['#cebd99','#a49a80','#6b7668','#c4c3b5'])
shade=LightSource(azdeg=315,altdeg=45).shade(z,cmap=cmap,norm=Normalize(z.min(),z.max()),dx=res,dy=res,blend_mode='soft')[:,:,:3]
fig=plt.figure(figsize=(13.8,8),facecolor=bg)
gs=fig.add_gridspec(2,2,width_ratios=[1,1.18],height_ratios=[1,1],left=.05,right=.95,top=.84,bottom=.19,wspace=.17,hspace=.42)
ax=fig.add_subplot(gs[:,0]);b=fig.add_subplot(gs[0,1]);c=fig.add_subplot(gs[1,1])
x0,y0=391500,2945000
extent=[left-x0,right-x0,bottom-y0,top-y0]
ax.imshow(shade,extent=extent,origin='upper',interpolation='bilinear')
for w in geo['ways']:
 q=np.array(w['utm'])-[x0,y0]
 ax.plot(q[:,0],q[:,1],color='#ece7d6',alpha=.7,lw=1.1)
q=xy-[x0,y0];ax.plot(q[:,0],q[:,1],color='#253339',lw=7,solid_capstyle='round');ax.plot(q[:,0],q[:,1],color=gold,lw=4,solid_capstyle='round')
for k,d in enumerate(bins):
 pos=np.array([np.interp(d,chain,xy[:,i]) for i in [0,1]])-[x0,y0]
 ax.scatter(*pos,c=teal,edgecolors=bg,s=45,zorder=6);ax.text(pos[0]+18,pos[1],f'{d:.0f} m',fontsize=8,color='white',weight='bold',bbox={'facecolor':bg,'alpha':.65,'pad':1,'edgecolor':'none'})
ax.set(xlim=(0,630),ylim=(70,840),xticks=[],yticks=[])
ax.set_title('A  |  Public pedestrian route · chainage',loc='left',fontsize=13,weight='bold')
ax.plot([25,125],[100,100],lw=3,color='white');ax.text(25,115,'100 m',color='white',weight='bold')
ax.annotate('N',xy=(590,805),xytext=(590,735),ha='center',color='white',weight='bold',arrowprops={'arrowstyle':'->','color':'white','lw':2})
for a in (b,c):
 a.set_facecolor('#353e48');a.grid(alpha=.13,color='white')
 for sp in a.spines.values():sp.set_color('#667381')
b.plot(s,el,c=teal,lw=2.7,marker='o',ms=3)
b.set(xlabel='Chainage (m)',ylabel='DSM elevation (m)',title='B  |  Generalized surface context (30 m grid)')
b.text(.02,.03,'Not street grade, pipe invert, or actual trench depth.',transform=b.transAxes,fontsize=9,color=gold)
c.bar(np.arange(1,len(segment)+1),segment,color=teal)
c.axhline(np.median(segment),ls='--',color=gold,label='Median segment')
c.set(xlabel='Public OSM segment (north to south)',ylabel='Length (m)',title='C  |  Digitized route segments')
c.set_xticks(np.arange(1,len(segment)+1));c.legend(loc='upper right',facecolor='#353e48',edgecolor='#667381',labelcolor=ink,framealpha=1)
fig.text(.5,.96,'BENEATH THE SOUQ',ha='center',va='top',weight='bold',fontsize=28)
fig.text(.5,.902,'AlUla Old Town  |  Public street geometry, terrain context and measured route geometry',ha='center',fontsize=12,color=muted)
fig.text(.5,.085,f'{L:.0f} m mapped pedestrian path  •  {len(xy)} vertices  •  19 buildings restored and 40+ shops activated in wider program (IMOTEP)',ha='center',color=gold,weight='bold')
fig.text(.5,.05,'© OpenStreetMap contributors (ODbL) · Copernicus GLO-30 DSM · OSM digitization geometry, not a surveyed utility or excavation route',ha='center',fontsize=9,color=muted)
fig.savefig(out/'old_town_street_atlas.jpg',dpi=135,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
# Original conceptual section: explicitly hypothetical layout, no physical pipe alignment or archaeological feature asserted.
fig,ax=plt.subplots(figsize=(12,5.4),facecolor=bg)
fig.subplots_adjust(left=.03,right=.97,top=.80,bottom=.15)
ax.set_facecolor(bg);ax.set_xlim(0,12);ax.set_ylim(-1.8,3.5);ax.axis('off')
# illustrative street/earthen walls
ax.add_patch(Rectangle((0,-1.5),12,1.5,color='#92744e'));ax.add_patch(Rectangle((0,-.12),12,.15,color='#c6ae86'))
for x in [0,9.4]:
 ax.add_patch(Rectangle((x,0),2.6,.36,color='#a39779'));ax.add_patch(Rectangle((x,.36),2.6,2.7,color='#ab8058'))
 for y in np.arange(.55,3.0,.34):ax.plot([x+.05,x+2.55],[y,y],color='#c79972',lw=1)
ax.add_patch(Rectangle((4.6,-1.15),2.8,1.17,facecolor='#2c3638',edgecolor=gold,lw=2,linestyle='--'))
for y in [-.42,-.79,-1.2]:
 ax.plot([2.9,4.6],[y,y+.07],color='#e4c99a',lw=1.5);ax.plot([7.4,9.1],[y+.07,y],color='#e4c99a',lw=1.5)
ax.add_patch(plt.Circle((6,-.89),.17,edgecolor=teal,facecolor='none',lw=3))
ax.annotate('Historical fabric',xy=(1.3,2.0),xytext=(3.4,2.9),ha='center',color=ink,arrowprops={'arrowstyle':'->','color':gold})
ax.annotate('Illustrative utility excavation',xy=(5.2,-.65),xytext=(6,1.65),ha='center',color=ink,arrowprops={'arrowstyle':'->','color':gold})
ax.annotate('Potential deposits: document only if encountered',xy=(3.8,-.72),xytext=(3.5,-1.62),ha='center',color=ink,fontsize=10,arrowprops={'arrowstyle':'->','color':gold})
ax.annotate('Utility (schematic)',xy=(6,-.89),xytext=(8.6,-1.62),ha='center',color=ink,fontsize=10,arrowprops={'arrowstyle':'->','color':teal})
ax.text(6,2.4,'PUBLIC STREET',ha='center',color=gold,weight='bold')
fig.text(.5,.94,'CONSERVATION ABOVE  |  ARCHAEOLOGY BELOW',ha='center',weight='bold',fontsize=21)
fig.text(.5,.865,'Original conceptual cross-section illustrating the monitoring context; not to scale',ha='center',color=muted,fontsize=11)
fig.text(.5,.06,'No actual trench dimensions, utility location, stratigraphy, discoveries or site-specific methods are represented.',ha='center',fontsize=10,color=muted)
fig.savefig(out/'conceptual_monitoring_section.jpg',dpi=130,facecolor=bg,pil_kwargs={'quality':92});plt.close(fig)
print(json.dumps(summary,indent=2));print('PASS: real route, source raster hash, projected length, finite profile, measured route and profile')
