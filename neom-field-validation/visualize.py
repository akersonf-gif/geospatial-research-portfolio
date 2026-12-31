"""Render original benchmark graphics (not actual NEOM performance figures)."""
from pathlib import Path
import json,csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patheffects
from matplotlib.gridspec import GridSpec
ROOT=Path(__file__).resolve().parent
S=json.loads((ROOT/"outputs/summary.json").read_text())
def read(name):
    with (ROOT/name).open() as f:return list(csv.DictReader(f))
r=read("outputs/threshold_sweep.csv")
b=read("outputs/review_tradeoffs.csv")
q=S["qa"]
plt.rcParams.update({"font.family":"DejaVu Sans","axes.spines.top":False,"axes.spines.right":False,
                     "axes.labelcolor":"#cdd9de","xtick.color":"#cdd9de","ytick.color":"#cdd9de",
                     "axes.titlecolor":"#f5f0dc","text.color":"#e8ebed","font.size":11,
                     "axes.edgecolor":"#48616b","axes.facecolor":"#182b36","figure.facecolor":"#14232e"})
fig=plt.figure(figsize=(16,9.8),dpi=145)
gs=GridSpec(2,3,figure=fig,left=.065,right=.95,top=.64,bottom=.16,wspace=.42,hspace=.52)
fig.text(.065,.945,"NEOM  /  DIGITAL HERITAGE  /  WORKFLOW QA",size=11,color="#78d6cd",weight="bold")
fig.text(.065,.894,"From detection to defensible records",fontsize=28,weight="bold",color="#faf3dc")
fig.text(.065,.856,"Independent technical demonstration • confidence scoring, review thresholds and field-record validation",fontsize=12)
fig.text(.065,.798,"PUBLISHED PROJECT CONTEXT   |   Crawford et al. (ICAANE, 2025)",fontsize=10,weight="bold",color="#91d9c8")
for x,num,lab in [(0.065,"5,948","km² surveyed"),(.29,"2,000+","recorded archaeological sites"),(.515,"5","Mask R-CNN models"),(.74,"2.47–2.96×","sites detected vs human-only")]:
    fig.text(x,.75,num,fontsize=22,color="#f3bf86",weight="bold")
    fig.text(x,.72,lab,size=10)
fig.text(.065,.689,"SYNTHETIC BENCHMARK  /  240 fictional candidate records  /  No geographic coordinates",color="#78d6cd",weight="bold",size=10)
ax=fig.add_subplot(gs[0,0])
t=[float(x['threshold']) for x in r]
for col,c in [('precision','#ecb378'),('recall','#77d7cb'),('f1','#b5adf4')]:
    ax.plot(t,[float(x[col]) for x in r],label=col.title(),lw=2.25,c=c)
ax.axvline(.5,color='#a9b7bc',linestyle=":",lw=1)
ax.set(title="01  Threshold sweep",xlabel="Synthetic confidence threshold",ylabel="Metric",ylim=(0,1.05))
ax.grid(alpha=.15);ax.legend(loc="lower left",frameon=False)
ax=fig.add_subplot(gs[0,1])
base=S['baseline']; rev=S['review_policy']
x=np.arange(3);w=.32
for dx,label,d,c in [(-w/2,"Fixed 0.50",base,"#668b9c"),(w/2,"Oracle review",rev,"#77d7cb")]:
    bars=ax.bar(x+dx,[100*d[m] for m in ('precision','recall','f1')],w,label=label,color=c)
    ax.bar_label(bars,fmt="%.0f",fontsize=9,padding=3)
ax.set(title="02  Review effect",xticks=x,xticklabels=["Precision","Recall","F1"],ylabel="Metric (%)",ylim=(0,114))
ax.legend(frameon=False,loc='lower center',fontsize=9,ncol=2,bbox_to_anchor=(.5,-.27));ax.grid(axis='y',alpha=.12)
ax=fig.add_subplot(gs[0,2]);ax.axis('off')
ax.set_title("03  Review queue",loc="left")
ax.text(.02,.78,f"{rev['review_count']}/{S['samples']}",fontsize=31,color="#77d7cb",weight="bold",transform=ax.transAxes)
ax.text(.02,.66,"fictional records reviewed",transform=ax.transAxes)
ax.text(.02,.43,"13 → 3",fontsize=28,color="#f3bf86",weight="bold",transform=ax.transAxes)
ax.text(.02,.31,"false negatives",transform=ax.transAxes)
ax.text(.02,.06,"Uses reference labels as a perfect reviewer.\nOptimistic bound, not measured human performance.",fontsize=9.5,color="#b9c9ce",transform=ax.transAxes)
ax=fig.add_subplot(gs[1,0])
ax.plot([100*float(x['review_fraction']) for x in b],[float(x['f1']) for x in b],color="#77d7cb",marker="o",lw=2.3)
ax.scatter([100*rev['review_fraction']],[rev['f1']],s=140,color="#f3bf86",edgecolors='#14232e',zorder=5)
ax.set(title="04  Review budget",xlabel="Records routed to review (%)",ylabel="F1",ylim=(.80,1.015));ax.grid(alpha=.15)
ax=fig.add_axes([.49,.16,.46,.205])
labels={"MISSING_EVIDENCE_REF":"Missing evidence reference","MISSING_REVIEWER_ID":"Missing reviewer","UNKNOWN_CANDIDATE":"Broken candidate link","SCHEMA_VERSION_MISMATCH":"Schema mismatch","DUPLICATE_RECORD_ID":"Duplicate ID (both rows)","REFERENCE_DISAGREEMENT":"Reference disagreement","UNRESOLVED_REVIEW":"Unresolved status"}
items=sorted(q["issue_counts"].items(),key=lambda v:(v[1],v[0]))
ax.barh([labels[k] for k,v in items],[v for k,v in items],color="#ecb378",height=.62)
ax.set_title(f"05  Digital record QA  /  {q['held_records']} of {q['records']} rows held for correction",loc='left')
ax.set(xlim=(0,2.3),xticks=[0,1,2],xlabel="Synthetic exception count");ax.grid(axis='x',alpha=.15)
fig.text(.065,.085,"METHODS  /  deterministic simulated scores → policy comparison → linked-record validation → exception register",color="#78d6cd",size=10,weight="bold")
fig.text(.065,.047,"Published NEOM totals are context only. Every benchmark score, review decision and QA exception is fictional. No original employer data, site geometry or model weights.",size=10,color="#b9c9ce")
fig.savefig(ROOT/"outputs/neom_workflow_qa.jpg",dpi=145,bbox_inches=None,pil_kwargs={"quality":91})
