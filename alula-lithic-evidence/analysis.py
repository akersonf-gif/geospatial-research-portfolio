from pathlib import Path
import csv,json
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
P=Path(__file__).parent
def load():
    with (P/'data/metrics.csv').open() as f: m={r['metric']:float(r['value']) for r in csv.DictReader(f)}
    with (P/'data/evidence.csv').open() as f: e=list(csv.DictReader(f))
    assert len(e)==4 and m['Considerable significance']+m['Some significance']==22
    assert e[2]['explicit_minimum']=='' and m['Confirmed Paleolithic tools']==6
    return m,e
def summarize(m):
    n=m['Considerable significance']+m['Some significance']
    return {'higher_significance_sites':int(n),'considerable_pct':round(100*m['Considerable significance']/n,1),'some_pct':round(100*m['Some significance']/n,1),'new_sites_per_km2':round(m['New sites']/m['Study area'],2),'features_per_km2':round(m['Recorded features']/m['Study area'],2)}
def figure(m,e,s):
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':'#f2e9da'})
    fig=plt.figure(figsize=(14,8),facecolor='#192921')
    fig.text(.06,.92,'FROM STONE TO STORY',fontsize=28,weight='bold')
    fig.text(.06,.875,'Stone, Water & the HIA Decision • AlUla Site 3 | Published evidence',fontsize=13,color='#c5d6bb')
    for i,(value,label) in enumerate([('2.85','km² study area'),('60','new sites'),('264','features'),('≥6','confirmed Paleolithic tools')]):
        x=.06+i*.235
        fig.text(x,.77,value,fontsize=36,weight='bold',color='#e9c38e')
        fig.text(x,.73,label,fontsize=11)
    ax=fig.add_axes([.06,.31,.42,.35],facecolor='#192921')
    ax.barh([1,0],[6,16],color=['#dda16c','#92b7a2'],height=.56)
    ax.set_xlim(0,22);ax.set_ylim(-.6,1.6)
    ax.set_yticks([1,0],['Considerable','Some'])
    ax.tick_params(colors='#f2e9da',length=0);ax.set_xticks([0,5,10,15,20]);ax.grid(axis='x',alpha=.13)
    for spine in ax.spines.values(): spine.set_visible(False)
    for i,v in enumerate([6,16]): ax.text(v+.3,1-i,f'{v} ({v/22:.1%})',va='center',fontsize=12)
    ax.set_title('22 higher-significance sites only',loc='left',color='#f2e9da',pad=12)
    fig.text(.56,.65,'DIAGNOSTIC EVIDENCE',weight='bold',color='#e9c38e')
    for i,(r,note) in enumerate(zip(e,['2 identified specimens','1 example; attribution tentative','Confirmed presence; count unknown','No diagnostic material reported'])):
        y=.59-i*.091
        fig.text(.56,y,r['material_or_evidence'],weight='bold')
        fig.text(.56,y-.029,f"{r['period']} · {r['certainty']} · {note}",fontsize=10,color='#c5d6bb')
    fig.text(.06,.21,'Survey evidence  →  Chronological inference  →  Possible paleolake landscape  →  Recommend avoidance',fontsize=16,weight='bold',color='#e9c38e')
    fig.text(.06,.15,'At least 22 Paleolithic-related sites; overlap with the significance subset is not documented.',fontsize=11)
    fig.text(.06,.09,'Source: Doherty, Quartermaine & Tremblay (2023), Site 3, pp. 236–237. Counts are team-level findings.',fontsize=10,color='#c5d6bb')
    fig.text(.06,.06,'Independent source audit • No artifact measurements, coordinates or absolute dating inferred.',fontsize=10,color='#c5d6bb')
    fig.savefig(P/'outputs/lithic_evidence.jpg',dpi=150,facecolor=fig.get_facecolor(),bbox_inches='tight',pad_inches=.3)
    plt.close(fig)
if __name__=='__main__':
    m,e=load();s=summarize(m)
    (P/'outputs/summary.json').write_text(json.dumps(s,indent=2)+'\n')
    figure(m,e,s)
