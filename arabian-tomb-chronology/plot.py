import csv,matplotlib.pyplot as plt
from pathlib import Path
P=Path(__file__).parent
r=[x for x in csv.DictReader(open(P/'source_table.csv')) if x['era']=='BC' and int(x['older_cal_year'])>=1200]
r.sort(key=lambda x:(x['reported_tomb_type'], -int(x['older_cal_year'])))
fig,ax=plt.subplots(figsize=(12,12),facecolor='#f8f7f4');ax.set_facecolor('#f8f7f4')
for i,x in enumerate(r):
 lo,hi=int(x['younger_cal_year']),int(x['older_cal_year']);ax.hlines(i,lo,hi,color='#9c5744' if x['irsf_flag']=='true' else '#527a7b',lw=3);ax.plot([lo,hi],[i,i],'|',color='#333',ms=5)
ax.set_yticks(range(len(r)),[x['reported_tomb_type'].replace('Ringed Cairn/Tower','Ringed cairn/tower').replace('Tower/Ringed Tower','Tower/ringed tower') for x in r],fontsize=7.5);ax.invert_yaxis();ax.set_xlim(3000,1100);ax.set_xlabel('Calibrated years BCE (reported 95.4% intervals)');ax.grid(axis='x',alpha=.18);ax.spines[['top','right','left']].set_visible(False)
fig.suptitle('DATED REMAINS | Bronze Age tomb types',fontsize=20,fontweight='bold',x=.38,y=.97);fig.text(.1,.924,'40 published determinations | red = author table footnote b (IRSF threshold flag)',fontsize=12)
fig.subplots_adjust(left=.40,right=.96,top=.89,bottom=.12)
fig.text(.1,.043,'Thomas et al. (2025), Table 1, DOI: 10.1111/aae.12267. Independent AI-assisted visualization.\nDates refer to sampled remains, not construction or independent tomb counts. Four table flags vs three reported in narrative.',fontsize=10)
fig.savefig(P/'chronology.png',dpi=150,facecolor=fig.get_facecolor())
