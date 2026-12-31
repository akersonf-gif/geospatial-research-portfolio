from pathlib import Path
import csv,json,itertools
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
P=Path(__file__).parent
ELEMENTS=['Fe','Rb','Sr','Y','Zr','Nb']
BG='#f5eee1'; INK='#3c2d24'; MUTED='#705d50'; COPPER='#a75c35'; DARK='#69432e'; PALE='#e1bd98'
def load():
    with (P/'data/source_groups.csv').open() as f:s=list(csv.DictReader(f))
    with (P/'data/artifact_classes.csv').open() as f:a=list(csv.DictReader(f))
    n=np.array([int(r['n']) for r in s])
    mean=np.array([[float(r[k+'_mean']) for k in ELEMENTS] for r in s])
    sd=np.array([[float(r[k+'_sd']) for k in ELEMENTS] for r in s])
    assert sum(n)==203 and mean.shape==(7,6) and np.all(sd>0)
    for r in a:
        assert int(r['total'])==sum(int(r[k] or 0) for k in ['FGV','obsidian','CCS','remainder_unspecified'])
    return s,a,n,mean,sd
def distances(n,mean,sd):
    # Univariate standardized mean differences using pooled within-group SD.
    # Equal element weighting, no covariance assumed: descriptive screening only.
    vals=np.zeros((len(n),len(n),mean.shape[1]))
    for i,j in itertools.combinations(range(len(n)),2):
        pool=np.sqrt(((n[i]-1)*sd[i]**2+(n[j]-1)*sd[j]**2)/(n[i]+n[j]-2))
        vals[i,j]=vals[j,i]=np.abs(mean[i]-mean[j])/pool
    return vals,np.sqrt(np.mean(vals**2,axis=2))
def make():
    s,a,n,mean,sd=load(); names=[r['source'] for r in s]
    z=(mean-mean.mean(axis=0))/mean.std(axis=0,ddof=0)
    gaps,d=distances(n,mean,sd)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK})
    cmap=LinearSegmentedColormap.from_list('sandcopper',['#ece2cb','#fff9ed','#bf7a48','#713c28'])
    # Mean fingerprints annotated by ppm; relative colors per column, not sample-level z scores.
    fig=plt.figure(figsize=(14,8),facecolor=BG)
    fig.text(.07,.93,'THE STONE SIGNATURE',fontsize=32,weight='bold',color=INK)
    fig.text(.07,.88,'Great Salt Lake Desert • XRF reference-source fingerprints',fontsize=15,color=MUTED)
    ax=fig.add_axes([.22,.27,.66,.50])
    ax.imshow(z,aspect='auto',cmap=cmap,vmin=-2,vmax=2)
    for i in range(7):
        for j in range(6):
            ax.text(j,i,f'{mean[i,j]:,.0f} ± {sd[i,j]:,.0f}',ha='center',va='center',fontsize=10.5,color='white' if z[i,j]>1 else INK)
    ax.set_xticks(range(6),ELEMENTS);ax.set_yticks(range(7),[f'{t}  (n={n[i]})' for i,t in enumerate(names)])
    ax.tick_params(length=0)
    for spine in ax.spines.values():spine.set_visible(False)
    cb=fig.colorbar(ax.images[0],cax=fig.add_axes([.905,.30,.017,.43]))
    cb.set_label('Relative mean within element')
    fig.text(.07,.19,'203 geological specimens in 7 reference groups • 6 elements • reported mean ± SD (ppm)',fontsize=15,weight='bold')
    fig.text(.07,.12,'Color = standardized group mean across seven source means (unweighted). Values are publication summaries, not reconstructed measurements.',fontsize=11,color=MUTED)
    fig.text(.07,.06,'Source: Freund et al. (2025), IAOS Bulletin 74, Table 1, p. 5. Independent AI-assisted portfolio analysis.',fontsize=10,color=MUTED)
    fig.savefig(P/'outputs/source_fingerprints.jpg',dpi=150,facecolor=BG,bbox_inches='tight',pad_inches=.35);plt.close(fig)
    # Pairwise screen: matrix, targeted comparison explicitly discussed by authors.
    fig=plt.figure(figsize=(14,8),facecolor=BG)
    fig.text(.06,.93,'WHEN SOURCES LOOK ALIKE',fontsize=30,weight='bold')
    fig.text(.06,.88,'A descriptive screening tool for geochemical ambiguity',fontsize=15,color=MUTED)
    ax=fig.add_axes([.14,.32,.41,.44])
    cmap2=LinearSegmentedColormap.from_list('copper',['#fff9e9','#c58a56','#76371f'])
    ax.imshow(d,cmap=cmap2,vmin=0,vmax=max(4,d.max()))
    ax.set_xticks(range(7),['BA','CMB','CH','DCA','FHA','FHD','FHE'])
    ax.set_yticks(range(7),names,fontsize=10)
    ax.tick_params(length=0)
    for i in range(7):
        for j in range(7):
            ax.text(j,i,'—' if i==j else f'{d[i,j]:.2f}',color='white' if d[i,j]>d.max()*.55 else INK,ha='center',va='center',fontsize=10)
    ax.set_title('RMS standardized mean gap (6 elements)',fontsize=12)
    ax2=fig.add_axes([.65,.32,.27,.44],facecolor=BG)
    v=gaps[2,6]
    ax2.barh(range(6),v,color=[COPPER if i in [2,4] else PALE for i in range(6)])
    ax2.set_yticks(range(6),ELEMENTS);ax2.invert_yaxis();ax2.set_xlim(0,max(2.5,v.max()+.3));ax2.set_title('Currie Hills vs Flat Hills E',fontsize=12)
    for i,x in enumerate(v):ax2.text(x+.05,i,f'{x:.2f}',va='center',fontsize=10)
    ax2.spines[['top','right','left','bottom']].set_visible(False);ax2.tick_params(length=0);ax2.grid(axis='x',alpha=.15)
    fig.text(.06,.23,'Why it matters: the article notes that Currie Hills and Flat Hills E may be confused.',fontsize=15,weight='bold')
    fig.text(.06,.18,'This independent screen uses pooled within-group SD, not multivariate covariance, classification accuracy, or a probability of correct assignment.',fontsize=11,color=MUTED)
    fig.text(.06,.11,'No individual observations, simulated sample clouds, confidence ellipses or geographic coordinates are used.',fontsize=11,color=MUTED)
    fig.text(.06,.06,'Data: Freund et al. (2025), Table 1, p. 5 and discussion p. 9. Larger gaps indicate larger differences only under this descriptive metric.',fontsize=10,color=MUTED)
    fig.savefig(P/'outputs/source_separation.jpg',dpi=150,facecolor=BG,bbox_inches='tight',pad_inches=.35);plt.close(fig)
    # Artifact material mix
    fig=plt.figure(figsize=(14,7),facecolor=BG);fig.text(.06,.92,'MATERIAL CHOICE IN THE FIELD RECORD',fontsize=27,weight='bold');fig.text(.06,.85,'2023 survey results as reported in Freund et al. (2025), p. 10',fontsize=15,color=MUTED)
    ax=fig.add_axes([.24,.29,.65,.45],facecolor=BG)
    materials=['FGV','obsidian','CCS','remainder_unspecified'];colors=[COPPER,'#392b26','#b8996d','#d8d0c4']
    left=np.zeros(3)
    for k,c in zip(materials,colors):
        val=np.array([int(r[k] or 0)/int(r['total'])*100 for r in a])
        ax.barh(range(3),val,left=left,color=c,height=.55,label=k.replace('remainder_unspecified','Unspecified remainder'))
        for i,v in enumerate(val):
            if v>=7:ax.text(left[i]+v/2,i,str(int(a[i][k] or 0)),ha='center',va='center',weight='bold',color='white' if k in ['FGV','obsidian'] else INK)
        left+=val
    ax.set_yticks(range(3),[f"{r['artifact_class']}  (n={r['total']})" for r in a]);ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('% of reported artifact class');ax.legend(loc='lower center',bbox_to_anchor=(.5,-.28),ncol=4,frameon=False,fontsize=10)
    ax.spines[['top','right','bottom','left']].set_visible(False);ax.tick_params(length=0)
    fig.text(.06,.13,'51/74 flake tools are FGV; 5/12 crescents and 7/9 Haskett points are obsidian.',fontsize=15,weight='bold')
    fig.text(.06,.075,'The summary leaves 15 flake tools and 7 crescents unspecified. They are not assigned to CCS or any other material.',fontsize=11,color=MUTED)
    fig.savefig(P/'outputs/artifact_materials.jpg',dpi=150,facecolor=BG,bbox_inches='tight',pad_inches=.35);plt.close(fig)
    with (P/'outputs/pairwise_gaps.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['source_1','source_2']+ELEMENTS+['rms_standardized_gap'])
        for i,j in itertools.combinations(range(7),2):w.writerow([names[i],names[j],*np.round(gaps[i,j],4),round(d[i,j],4)])
    (P/'outputs/summary.json').write_text(json.dumps({'source_sample_n':int(sum(n)),'source_groups':len(n),'elements':ELEMENTS,'artifact_class_percentages':[{k:r[k] for k in ['artifact_class','total']}|{k:round(100*int(r[k])/int(r['total']),1) if r[k] else None for k in materials} for r in a],'currie_hills_flat_hills_e':dict(zip(ELEMENTS,np.round(gaps[2,6],4)))},indent=2))
if __name__=='__main__':make()
