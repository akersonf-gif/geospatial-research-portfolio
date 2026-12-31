"""Reproduce original interval and paired-material visualizations from published data."""
import csv, json, math
from collections import Counter
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, Patch

ROOT = Path(__file__).resolve().parent
OUT = ROOT/'outputs'
COLORS={'charcoal':'#9b573c', 'vegetable fiber':'#2c8581'}
INK='#243638'; MUTED='#597071'; GOLD='#d6a66c'; PAPER='#f7f1e5'; DARK='#243b3b'

def load():
    with (ROOT/'data/samples.csv').open(newline='') as f: samples=list(csv.DictReader(f))
    ranges=[]
    for sample in samples:
        sample['unit']=int(sample['unit'])
        sample['ageBP']=int(sample['ageBP']); sample['errorBP']=int(sample['errorBP'])
        sample['d13C_permil']=float(sample['d13C_permil'])
        for i, value in enumerate(sample['calibrated_2sigma_ranges'].split(';'),1):
            interval,prob=value.split(':')
            start,end=interval.split('-',1); open_end=end=='post1950'
            ranges.append(dict(sample=sample['sample'],lab=sample['lab'],unit=sample['unit'],
                 zone=sample['zone'],context=sample['context'],material=sample['material'],
                 range_index=i,start_ce=int(start),end_ce=None if open_end else int(end),
                 end_label='post-1950' if open_end else end,published_probability_pct=float(prob)))
    assert len(samples)==11 and len({r['sample'] for r in samples})==11 and len({r['lab'] for r in samples})==11
    assert all(r['end_ce'] is None or r['start_ce']<=r['end_ce'] for r in ranges)
    assert all(0<r['published_probability_pct']<=100 for r in ranges)
    return samples,ranges

def overlap(a,b):
    # Open end is unbounded beyond 1950 only for testing overlap with listed ranges.
    ae=math.inf if a['end_ce'] is None else a['end_ce']
    be=math.inf if b['end_ce'] is None else b['end_ce']
    return max(a['start_ce'],b['start_ce'])<=min(ae,be)

def stats(samples,ranges):
    pairs=[]
    for unit in [54,74,687]:
        a=next(s for s in samples if s['unit']==unit and s['material']=='charcoal' and 'wall' in s['context'])
        b=next(s for s in samples if s['unit']==unit and s['material']=='vegetable fiber')
        aa=[r for r in ranges if r['sample']==a['sample']]
        bb=[r for r in ranges if r['sample']==b['sample']]
        pairs.append(dict(unit=unit,charcoal=a['sample'],fiber=b['sample'],
                          any_reported_interval_overlap=any(overlap(i,j) for i in aa for j in bb),
                          identical_reported_ranges=[(r['start_ce'],r['end_ce'],r['published_probability_pct']) for r in aa]==[(r['start_ce'],r['end_ce'],r['published_probability_pct']) for r in bb],
                          context='same standing-wall mortar context' if unit!=687 else 'separate excavated wall mortars'))
    masses={s['sample']:round(sum(r['published_probability_pct'] for r in ranges if r['sample']==s['sample']),1) for s in samples}
    assert all(95.3<=p<=95.5 for p in masses.values()),masses
    return {'sample_count':len(samples),'unit_count':len({s['unit'] for s in samples}),
       'range_count':len(ranges),'open_ended_ranges':sum(r['end_ce'] is None for r in ranges),
       'material_counts':dict(Counter(s['material'] for s in samples)),
       'zone_counts':dict(Counter(s['zone'] for s in samples)),
       'context_counts':dict(Counter(s['context'] for s in samples)),
       'published_probability_sums_pct':masses,'paired_material_checks':pairs}

def range_plot():
    samples,ranges=load()
    # North first; south samples retain article's unit grouping, not spatial distances.
    order=[54,74,386,670,687,408]
    samples=sorted(samples,key=lambda s:(order.index(s['unit']),0 if s['material']=='charcoal' else 1,s['sample']))
    fig,ax=plt.subplots(figsize=(14,8.8),facecolor=PAPER)
    fig.subplots_adjust(left=.25,right=.96,top=.79,bottom=.18)
    ax.set_facecolor(PAPER)
    ys={s['sample']:len(samples)-i for i,s in enumerate(samples)}
    for i,s in enumerate(samples):
        y=ys[s['sample']]
        if i%2==0: ax.axhspan(y-.49,y+.49,color='#eae3d3',alpha=.55,zorder=0)
        for r in ranges:
            if r['sample']!=s['sample']: continue
            end=1950 if r['end_ce'] is None else r['end_ce']
            color=COLORS[s['material']]
            ax.plot([r['start_ce'],end],[y,y],lw=6,color=color,solid_capstyle='butt',zorder=3)
            ax.plot(r['start_ce'],y,'|',ms=9,color=color,mew=1.8,zorder=4)
            if r['end_ce'] is None:
                ax.add_patch(FancyArrowPatch((1950,y),(1962,y),arrowstyle='-|>',mutation_scale=13,
                                             color=color,lw=1.7,zorder=4))
            else: ax.plot(end,y,'|',ms=9,color=color,mew=1.8,zorder=4)
    # Label only sample suffix plus material and unit; full sample IDs in CSV and interactive viewer.
    labels=[f"U{s['unit']}  ·  {s['sample'].split('_')[-1]}"+("  | soil" if s['context'].startswith('soil') else '') for s in samples]
    ax.set_yticks([ys[s['sample']] for s in samples],labels,fontsize=11,color=INK)
    ax.set_xticks([1450,1500,1550,1600,1650,1700,1750,1800,1850,1900,1950])
    ax.set_xlim(1430,1970);ax.set_ylim(.35,11.65)
    ax.grid(axis='x',alpha=.35,color='#b8b8ab',zorder=1)
    ax.axhline(7.5,color='#83918a',lw=1.4)
    ax.tick_params(axis='both',length=0,pad=9,colors=INK)
    ax.set_xlabel('Calibrated calendar year (CE) · arrows are open-ended “post-1950”',labelpad=11,color=INK)
    for spine in ax.spines.values():spine.set_visible(False)
    # zone labels in axis-relative x (not geographic geometry)
    ax.text(-.33,9.5,'NORTH\nStanding walls',transform=ax.get_yaxis_transform(),ha='left',va='center',fontsize=10,color=MUTED,weight='bold')
    ax.text(-.33,4.4,'SOUTH\nExcavated contexts',transform=ax.get_yaxis_transform(),ha='left',va='center',fontsize=10,color=MUTED,weight='bold')
    fig.text(.05,.96,'ALULA OLD TOWN  |  TIME WITHIN EARTH MORTAR',fontsize=25,weight='bold',color=INK,va='top')
    fig.text(.05,.902,'11 dated organic samples · six building units · published calibrated 2σ intervals',fontsize=12.5,color=MUTED,va='top')
    fig.legend(handles=[Line2D([],[],color=COLORS['charcoal'],lw=6,label='Charcoal'),Line2D([],[],color=COLORS['vegetable fiber'],lw=6,label='Vegetable fiber'),Line2D([],[],color=MUTED,lw=0,marker='>',label='Open-ended interval')],loc='upper left',bbox_to_anchor=(.045,.866),ncol=3,frameon=False,labelcolor=INK,fontsize=10)
    fig.text(.05,.075,'Intervals date sampled organic material, not a wall-construction event. Width represents calendar range, not probability density.',fontsize=11,color=INK,weight='bold')
    fig.text(.05,.043,'Adapted from Gilento et al. (2024), Radiocarbon, Table 3 · doi:10.1017/RDC.2024.59 · CC BY 4.0 · Independent learning demonstration',fontsize=9.5,color=MUTED)
    fig.savefig(OUT/'mortar_chronology.jpg',dpi=150,facecolor=PAPER,pil_kwargs={'quality':94});plt.close(fig)

def pair_plot():
    samples,ranges=load(); summary=stats(samples,ranges)
    fig,axs=plt.subplots(3,1,figsize=(12,8.4),sharex=True,facecolor=DARK)
    fig.subplots_adjust(left=.15,right=.95,top=.79,bottom=.19,hspace=.34)
    fig.text(.055,.96,'WHEN MATERIALS DISAGREE',color=PAPER,fontsize=25,weight='bold',va='top')
    fig.text(.055,.91,'Three within-unit charcoal / fiber comparisons · discrete 2σ ranges',color='#b7c9c2',fontsize=12,va='top')
    for ax, pair in zip(axs,summary['paired_material_checks']):
        ax.set_facecolor('#284747')
        for y,name,material in [(1,pair['charcoal'],'charcoal'),(0,pair['fiber'],'vegetable fiber')]:
            color={'charcoal':'#d99d72','vegetable fiber':'#9ad1c6'}[material]
            for r in ranges:
                if r['sample']!=name:continue
                end=1950 if r['end_ce'] is None else r['end_ce']
                ax.plot([r['start_ce'],end],[y,y],lw=6,color=color,solid_capstyle='butt')
                if r['end_ce'] is None:ax.annotate('',xy=(1963,y),xytext=(1950,y),arrowprops={'arrowstyle':'-|>','color':color,'lw':1.5})
        label='Identical listed intervals' if pair['identical_reported_ranges'] else 'No listed interval overlap'
        ax.set_title(f"U{pair['unit']} | {pair['context']}  ·  {label}",color='#ead2a7',fontsize=11,loc='left',pad=8)
        ax.set_yticks([0,1],['Fiber','Charcoal'],color=PAPER,fontsize=10)
        ax.set_ylim(-.45,1.45);ax.set_xlim(1435,1970)
        ax.grid(axis='x',alpha=.15,color='white')
        ax.tick_params(length=0,colors=PAPER)
        for spine in ax.spines.values():spine.set_visible(False)
    axs[-1].set_xlabel('Calibrated year (CE) · arrow indicates “post-1950”',color=PAPER,labelpad=10)
    fig.text(.055,.075,'North: U54 and U74 do not overlap within listed ranges. South: U687 wall samples have identical listed ranges.',color='#ead2a7',fontsize=11,weight='bold')
    fig.text(.055,.047,'Not proof of coeval deposition or construction. Source: Gilento et al. (2024), Table 3 (CC BY 4.0) · Original interval graphic.',color='#b7c9c2',fontsize=9)
    fig.savefig(OUT/'material_comparisons.jpg',dpi=150,facecolor=DARK,pil_kwargs={'quality':94});plt.close(fig)

def write_outputs():
    OUT.mkdir(exist_ok=True)
    samples,ranges=load();summary=stats(samples,ranges)
    with (OUT/'calibrated_ranges.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(ranges[0]));w.writeheader();w.writerows(ranges)
    (OUT/'audit.json').write_text(json.dumps(summary,indent=2)+'\n')
    range_plot();pair_plot()

if __name__=='__main__':
    write_outputs()
    print(json.dumps(stats(*load()),indent=2))
