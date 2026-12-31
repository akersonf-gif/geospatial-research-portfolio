from pathlib import Path
import os,sqlite3,math
os.environ.setdefault('MPLCONFIGDIR','/tmp/NEOM-atlas')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,Polygon
import numpy as np
root=Path(__file__).resolve().parent
con=sqlite3.connect(root/'atlas.sqlite')
get=lambda key: con.execute("SELECT value FROM evidence WHERE id=?",(key,)).fetchone()[0]
bg='#222220'; ink='#f2e7d3'; muted='#c9bfb0'; gold='#e3b279'; teal='#dba786'; dark='#33312d'
fig=plt.figure(figsize=(14,10),facecolor=bg)
fig.text(.045,.952,'THE STONES\nBETWEEN TWO WORLDS',fontsize=33,fontweight='bold',color=ink,linespacing=.99,va='top')
fig.text(.955,.945,'NEOM / 2022–23 LAND SURVEYS',ha='right',fontsize=11,color=teal,fontweight='bold')
fig.text(.955,.911,'Archaeological evidence atlas',ha='right',fontsize=13,color=muted)
fig.text(.045,.827,'01  /  SURVEY AT SCALE',color=gold,fontsize=11,fontweight='bold')
for x,num,label in [(0.045,f'{int(get("E01")):,}','km² covered'),(.365,f'>{int(get("E02")):,}','sites documented'),(.68,str(int(get("E03"))),'land surveys')]:
 fig.add_artist(Rectangle((x,.678),.275,.125,transform=fig.transFigure,facecolor=dark,edgecolor='#695f51',lw=.8))
 fig.text(x+.015,.754,num,color=ink,fontsize=36,fontweight='bold',va='center');fig.text(x+.015,.696,label,color=muted,fontsize=12)
fig.text(.045,.645,'02  /  READING THE STONE LANDSCAPE',color=gold,fontsize=11,fontweight='bold')
fig.text(.955,.645,'Original schematic symbols • not actual surveyed features • not to scale',ha='right',color=muted,fontsize=9)
rng=np.random.default_rng(32)
def stone(ax,x,y,r=.085):
 a=np.linspace(0,2*np.pi,7,endpoint=False); rr=r*rng.uniform(.8,1.18,len(a)); pts=np.c_[x+rr*np.cos(a),y+rr*np.sin(a)]
 ax.add_patch(Polygon(pts,closed=True,facecolor='#d4a774',edgecolor='#755d47',lw=.45))
def ring(ax,r=.65,n=22,center=(0,0)):
 for a in np.linspace(0,2*np.pi,n,endpoint=False):stone(ax,center[0]+r*np.cos(a),center[1]+r*np.sin(a),.084)
def cairn(ax,x=0,y=0,r=.43):
 for row in np.linspace(-r,r,7):
  for col in np.linspace(-r,r,7):
   if row*row+col*col<r*r:stone(ax,x+row+rng.uniform(-.035,.035),y+col+rng.uniform(-.035,.035),.085)
def figure(ax,kind):
 if kind=='cairn':cairn(ax)
 if kind=='circle':ring(ax)
 if kind=='ringed':ring(ax);cairn(ax,r=.22)
 if kind=='pendant':cairn(ax,y=.48,r=.28);[stone(ax,0,-.1-i*.2,.1) for i in range(4)]
 if kind=='enclosure':ring(ax,.66,25);cairn(ax,x=.59,r=.20)
 if kind=='mustatil':
  for t in np.linspace(-.8,.8,13):
   stone(ax,t,.35,.075);stone(ax,t,-.35,.075)
  for t in np.linspace(-.35,.35,6):
   stone(ax,-.8,t,.085);stone(ax,.8,t,.085)
 ax.set_xlim(-1.03,1.03);ax.set_ylim(-1.0,1.0);ax.set_aspect('equal');ax.axis('off')
names=[('cairn','Stone cairn','NEOM model example'),('circle','Stone circle','NEOM model example'),('ringed','Ringed cairn','Independent EAMENA'),('pendant','Pendant cairn','Independent EAMENA'),('enclosure','Ringed enclosure','Independent EAMENA'),('mustatil','Possible mustatil','Independent EAMENA')]
for i,(kind,name,src) in enumerate(names):
 x=.045+i*.153
 fig.add_artist(Rectangle((x,.381),.143,.237,transform=fig.transFigure,facecolor=dark,edgecolor=teal if i<2 else '#695f51',lw=1.25))
 ax=fig.add_axes([x+.01,.449,.122,.145],facecolor=dark);ax.set_zorder(5);figure(ax,kind)
 fig.text(x+.009,.424,name,color=ink,fontsize=11,fontweight='bold')
 fig.text(x+.009,.398,src,color=teal if i<2 else muted,fontsize=8)
fig.text(.045,.345,'03  /  WHAT THE PUBLIC RECORD CAN TELL US',color=gold,fontsize=11,fontweight='bold')
fig.add_artist(Rectangle((.045,.108),.452,.207,transform=fig.transFigure,facecolor=dark,edgecolor='#695f51'))
fig.add_artist(Rectangle((.51,.108),.445,.207,transform=fig.transFigure,facecolor=dark,edgecolor='#695f51'))
fig.text(.061,.283,'Confirmed survey evidence',color=teal,fontsize=14,fontweight='bold')
fig.text(.061,.245,'•  2 named stone typologies in the model abstract\n•  0 published per-type counts in that abstract\n•  More than 2,000 sites, not an exact total\n•  Broader research: Paleolithic to Late Islamic',fontsize=11.5,color=ink,va='top',linespacing=1.55)
fig.text(.526,.283,'Why it matters',color=teal,fontsize=14,fontweight='bold')
fig.text(.526,.245,'The survey explores links between Arabia and the Levant.\nThe lack of a public site-by-site inventory limits what\nwe can quantify. Morphology alone cannot establish\na site’s date or function; field verification is essential.',fontsize=11.5,color=ink,va='top',linespacing=1.55)
fig.text(.045,.062,'DATA STEWARDSHIP  /  16 source-linked evidence records · 4 references · 0 invented site records · SQLite + Python',color=gold,fontsize=10,fontweight='bold')
fig.text(.045,.034,'Sources: Crawford et al. (2025), Jameson et al. (2025), Jansen van Rensburg et al. (2023), Fradley & Gyngell (2022). Comparative evidence is separate.',fontsize=8.8,color=muted)
fig.savefig(root/'NEOM_Evidence_Atlas.jpg',dpi=170,facecolor=bg);fig.savefig(root/'NEOM_Evidence_Atlas.pdf',dpi=170,facecolor=bg)
