import csv, matplotlib.pyplot as plt
from pathlib import Path
P=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(12.5,6.2),facecolor='#f7f7f4')
a=list(csv.DictReader(open(P/'archaeological_certainty.csv'))); n=sum(int(x['records']) for x in a)
b=list(csv.DictReader(open(P/'completeness.csv')))
for ax in axs:
 ax.set_facecolor('#f7f7f4');ax.spines[['top','right','left']].set_visible(False);ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True);ax.tick_params(axis='y',length=0)
axs[0].barh([x['category'].replace('Other classifications (<10 each)','Other / missing') for x in a],[int(x['records'])/n*100 for x in a],color='#b08a59');axs[0].invert_yaxis();axs[0].set_title('Archaeological certainty',loc='left',fontweight='bold');axs[0].set_xlim(0,100);axs[0].set_xlabel('% of analyzed records')
lookup={'ArchCert':'Archaeological certainty','FeatInterp':'Feature interpretation','Period':'Period','Condition':'Condition','ThreatCat':'Threat category','GE_ImgDate':'Imagery date','AssessType':'Assessment type'}
pct=[int(x['populated'])/n*100 for x in b];axs[1].barh([lookup[x['field']] for x in b],pct,color='#527a7b');axs[1].invert_yaxis();axs[1].set_xlim(0,100);axs[1].set_title('Field completeness',loc='left',fontweight='bold');axs[1].set_xlabel('% populated')
fig.suptitle('WESTERN NAFUD | Survey record quality',fontweight='bold',fontsize=22,x=.1,ha='left')
fig.text(.1,.91,'8,558 unique analyzed records • 2 rows quarantined for duplicate ID • chiefly desk-based',fontsize=12)
fig.subplots_adjust(left=.25,right=.96,top=.80,bottom=.19,wspace=.85)
fig.text(.10,.07,'Source: Fradley & EAMENA 2025, Zenodo 16992682 (CC BY 4.0). Independent AI-assisted analysis.\nConfidence is not ground-truth accuracy; blank fields are not evidence of absence. No coordinates shown.',fontsize=10)
fig.savefig(P/'quality.png',dpi=150,facecolor=fig.get_facecolor())
