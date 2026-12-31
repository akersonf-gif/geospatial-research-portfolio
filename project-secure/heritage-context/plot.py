from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon
from matplotlib.lines import Line2D

OUT=Path(__file__).resolve().parent
BG='#f4e9d7'; INK='#28251f'; MUTED='#736252'; COPPER='#a04b32'; GOLD='#d3a25f'; DARK='#3c3129'; CREAM='#fff8ed'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':INK,'axes.facecolor':BG,'figure.facecolor':BG,'svg.fonttype':'none'})
fig=plt.figure(figsize=(15,10),dpi=180)
ax=fig.add_axes([0,0,1,1]); ax.set(xlim=(0,15),ylim=(0,10)); ax.axis('off')
def txt(x,y,s,size=12,color=INK,weight='normal',**kwargs):
    return ax.text(x,y,s,fontsize=size,color=color,fontweight=weight,va='center',**kwargs)
def panel(x,y,w,h,c):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.025,rounding_size=.18',facecolor=c,edgecolor='none'))
# page title and subtitle
ax.plot([.6,14.4],[9.68,9.68],lw=2.5,color=COPPER)
txt(.6,9.35,'C U L T U R A L   H E R I T A G E   /   A L U L A   /   2 0 2 4',11,COPPER,'bold')
txt(.6,8.85,'Protecting a living landscape',35,INK,'bold')
txt(.63,8.35,'PROJECT SECURE  •  Regional context & documented protection programme',16,MUTED)
# left schematic
panel(.6,1.4,6.72,6.47,'#e2c9a8')
txt(.92,7.49,'01    THE HERITAGE CORRIDOR',15,INK,'bold')
txt(.92,7.10,'Public landmarks  /  schematic north–south order',10,MUTED)
# abstract escarpment patterns -- not terrain
for i in range(7):
    yy=np.linspace(1.72,6.64,130)
    xx=1.10+i*.22+.18*np.sin(yy*1.8+i*.24)+.08*np.sin(yy*4.2+i*.14)
    ax.plot(xx,yy,color='#b78d63',alpha=.38,lw=1.3)
    xx=6.0+i*.13+.18*np.sin(yy*2.2+i*.24)+.07*np.sin(yy*5.2+i*.14)
    ax.plot(xx,yy,color='#b78d63',alpha=.38,lw=1.3)
# diagram valley spine; not actual wadi location
ys=np.linspace(2.35,6.5,120); xs=3.1+.26*np.cos(ys*1.52)
ax.plot(xs,ys,color='#9c8564',lw=18,alpha=.22,solid_capstyle='round')
ax.plot(xs,ys,color=DARK,lw=2,linestyle=(0,(2,4)))
ax.annotate('',xy=(1.32,6.56),xytext=(1.32,6.05),arrowprops=dict(arrowstyle='-|>',color=DARK,lw=1.6)); txt(1.32,6.77,'N',12,DARK,'bold',ha='center')
for n,(name,desc,y) in enumerate([('Hegra','UNESCO World Heritage city',6.35),('Jabal Ikmah','Rock inscriptions & rock art',5.03),('Dadan','Ancient kingdom & settlement',3.79),('AlUla Old Town','Historic oasis settlement',2.45)]):
    x=3.1+.26*np.cos(y*1.52)
    ax.plot([x,3.7],[y,y],lw=1.2,color=DARK)
    ax.add_patch(Circle((x,y),.125,facecolor=CREAM,edgecolor=COPPER,lw=2.3,zorder=5))
    txt(3.82,y+.10,name,15,INK,'bold')
    txt(3.82,y-.22,desc,10.5,MUTED)
txt(.94,1.77,'Illustrative diagram • no coordinates or fence alignments',10,MUTED)
# right: quantitative asset grid
panel(7.54,1.4,6.88,6.47,DARK)
txt(7.9,7.49,'02    DOCUMENTED PROGRAMME SCOPE',15,CREAM,'bold')
txt(7.9,6.80,'39',55,CREAM,'bold'); txt(9.59,6.95,'heritage assets',19,CREAM,'bold'); txt(9.61,6.59,'reported by Chronicle Heritage',11,'#d8c8ae')
# circles actual counts
for i in range(39):
    x=8.04+(i%13)*.466; y=5.88-(i//13)*.44
    ax.add_patch(Circle((x,y),.147,facecolor=GOLD if i<22 else '#c47a60',edgecolor='none'))
for x,c,n,l in [(8.05,GOLD,'22','Phase 1'),(11.22,'#c47a60','17','Phase 2')]:
    ax.add_patch(Circle((x,4.55),.10,facecolor=c,edgecolor='none')); txt(x+.18,4.55,n,18,CREAM,'bold'); txt(x+.80,4.55,l,12,CREAM)
ax.plot([7.92,14.05],[4.12,4.12],color='#82715f',lw=.8)
txt(7.9,3.76,'What was being protected?',13,CREAM,'bold')
for i,s in enumerate(['Historic railway stations','Ottoman castles & forts','Rock art sites','Tombs & settlements']):
    x=7.96+(i%2)*3.13; y=3.24-(i//2)*.60
    ax.add_patch(Circle((x,y),.044,facecolor=GOLD,edgecolor='none')); txt(x+.16,y,s,11.5,CREAM)
txt(7.9,1.88,'Each dot = one asset in the reported scope, not a location.',10.5,'#e0c7ac')
# clear explanatory footer
txt(.62,1.10,'HOW TO READ THIS',11,COPPER,'bold')
txt(.62,.77,'The left diagram introduces well-known public heritage landmarks. The right counts the 39 assets reported for SECURE.',11,INK)
txt(.62,.48,'The public sources do not establish that these four landmarks were part of SECURE. This is not an inventory or a map of fence installations.',11,INK)
txt(.62,.19,'Sources: Chronicle Heritage, Project SECURE HIA (2024), p. 1  •  RCU, Journey Through Time Masterplan  •  Rakan Alanazi, IAIA24, slides 14 & 24',8.7,MUTED)
for ext in ('png','svg'):
    fig.savefig(OUT/f'project_secure_heritage_context.{ext}',dpi=200,facecolor=BG)
plt.close(fig)
