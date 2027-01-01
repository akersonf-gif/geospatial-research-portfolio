import csv
from pathlib import Path
import numpy as np, matplotlib.pyplot as plt
P=Path(__file__).parent
r=list(csv.DictReader(open(P/'rock_art_counts.csv')))
data={a['motif']:(int(a['early']),int(a['late'])) for a in r}
tot=np.sum(list(data.values()),axis=0)
assert tuple(tot)==(3508,62813)
selected=['Camel','Ibex','Cattle','Ostrich','Dog','Oryx','Bovid','Wild equid']
arr=np.array([data[x] for x in selected])
pct=arr/tot*100
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':'#eae4d4','axes.labelcolor':'#eae4d4','xtick.color':'#b7c6bd','ytick.color':'#eae4d4'})
fig,ax=plt.subplots(figsize=(13,8.8),facecolor='#142525');ax.set_facecolor('#142525');y=np.arange(len(selected))
for i, c in enumerate(['#d7a568','#93c4c0']):
 offset=(-.19 if i==0 else .19)
 ax.barh(y+offset,pct[:,i],height=.34,color=c,label=['Early','Late'][i])
 for j,x in enumerate(pct[:,i]):ax.text(x+.55,y[j]+offset,f'{x:.1f}%',va='center',fontsize=10,color='#f4eee0')
ax.set_yticks(y,selected);ax.invert_yaxis();ax.set_xlim(0,64);ax.set_xlabel('Share of all identifiable animal motifs in each period (row-sum denominator)')
for s in ax.spines.values():s.set_visible(False)
ax.grid(axis='x',alpha=.17);ax.set_axisbelow(True);ax.tick_params(axis='both',length=0)
ax.legend(loc='lower right',frameon=False,labelcolor='#eae4d4')
fig.subplots_adjust(left=.18,right=.94,top=.80,bottom=.23)
fig.text(.07,.92,'ANIMALS THROUGH TIME',fontsize=31,fontweight='bold')
fig.text(.071,.864,'AlUla rock art  |  Selected published motif categories',fontsize=16,color='#b7c6bd')
fig.text(.07,.143,'Early n = 3,508   |   Late n = 62,813 (sum of Table 1 rows; published total 62,809)',fontsize=12,fontweight='bold')
fig.text(.07,.105,'Only eight unmerged categories are shown. Counts are motifs, not panels or individual animals.\nThe four-record discrepancy is retained; percentages use recomputed row totals. No locations included.',fontsize=11,color='#b7c6bd')
fig.text(.07,.035,'Source: Guagnin et al. (2026), Arabian Archaeology and Epigraphy 37:43–69, Table 1. doi:10.1111/aae.70015\nIndependent AI-assisted visualization of published tabular counts; not Fallon’s original field data.',fontsize=10,color='#b7c6bd')
fig.savefig(P/'AlUla_Rock_Art_Published_Data.png',dpi=170,facecolor=fig.get_facecolor())
