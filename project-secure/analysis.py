"""Reproduce the public Project SECURE reporting audit, without site-level data."""
from pathlib import Path
from collections import defaultdict
import csv
import json

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

def read_rows(name):
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def audit(phase_rows, category_rows):
    totals = {r["phase"]: int(r["count"]) for r in phase_rows
              if r["source"] == "Chronicle" and r["scope"] == "reported portfolio"}
    if set(totals) != {"All", "1", "2"} or min(totals.values()) <= 0:
        raise ValueError("Unexpected or invalid reported phase totals")
    if totals["1"] + totals["2"] != totals["All"]:
        raise ValueError("Reported phase totals do not reconcile")
    categories = defaultdict(dict)
    for row in category_rows:
        p, category, n = row["phase"], row["category"], int(row["count"])
        if p not in ("1", "2") or n < 0 or category in categories[p]:
            raise ValueError("Invalid or duplicate phase/category record")
        categories[p][category] = n
    results = {}
    for p in ("1", "2"):
        disclosed = sum(categories[p].values())
        if disclosed > totals[p]:
            raise ValueError("Category subtotal exceeds reported phase total")
        results[p] = {
            "reported": totals[p],
            "category_listed": disclosed,
            "unallocated_in_public_summary": totals[p] - disclosed,
            "category_coverage_pct": round(100*disclosed/totals[p], 2)
        }
    listed = sum(v["category_listed"] for v in results.values())
    rcu_all = [int(r["count"]) for r in phase_rows if r["source"] == "RCU IAIA24" and r["phase"] == "All"]
    initial = [int(r["count"]) for r in phase_rows if r["source"] == "RCU IAIA24" and r["scope"] == "initial planning reference"]
    if len(rcu_all) != 1 or len(initial) != 1:
        raise ValueError("Unexpected RCU source rows")
    return {"program_total": totals["All"], "phase_reconciliation": "pass",
            "rcu_total_agrees": rcu_all[0] == totals["All"],
            "phases": results, "category_listed_total": listed,
            "unallocated_total": totals["All"] - listed,
            "category_coverage_pct": round(100*listed/totals["All"],2),
            "rcu_initial_phase_1_reference": initial[0],
            "chronicle_phase_1_reporting": totals["1"],
            "phase_1_reference_difference": initial[0]-totals["1"],
            "interpretation": "Coverage describes public reporting, not implementation completeness. Planning versus reported scope is not reconciled without primary change-control documentation."}

def render(result):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":11})
    dark="#162E30"; paper="#F7F3EB"; muted="#536365"; gold="#CB975B"; teal="#347E79"; coral="#A44A39"
    fig=plt.figure(figsize=(12,8), facecolor=paper)
    fig.text(.065,.94,"AlUla | Project SECURE",color=dark,fontsize=29,weight="bold")
    fig.text(.067,.897,"A public-source heritage assessment and reporting audit",color=muted,fontsize=14)
    for x,num,label in [(.07,str(result["program_total"]),"Reported portfolio"),(.39,str(result["category_listed_total"]),"Category-listed records"),(.71,str(result["unallocated_total"]),"Unallocated in summary")]:
        fig.patches.append(FancyBboxPatch((x-.015,.74),.275,.105,boxstyle="round,pad=0.012,rounding_size=0.012",transform=fig.transFigure,facecolor="#E8EDE6",edgecolor="none"))
        fig.text(x,.782,num,color=dark,fontsize=30,weight="bold")
        fig.text(x,.753,label,color=muted,fontsize=11)
    ax=fig.add_axes([.16,.41,.77,.25],facecolor=paper)
    ax.set_title("Category count reconciliation",loc="left",fontweight="bold",color=dark,pad=17)
    for y,p in [(1,"1"),(0,"2")]:
        r=result["phases"][p]
        ax.barh(y,r["category_listed"],color=teal,height=.47)
        if r["unallocated_in_public_summary"]:
            ax.barh(y,r["unallocated_in_public_summary"],left=r["category_listed"],color=gold,height=.47,hatch="//",edgecolor="#F7F3EB")
            ax.text(r["category_listed"]+r["unallocated_in_public_summary"]/2,y,str(r["unallocated_in_public_summary"]),ha="center",va="center",color=dark,weight="bold")
        ax.text(r["category_listed"]/2,y,str(r["category_listed"]),ha="center",va="center",color="white",weight="bold",fontsize=13)
        ax.text(r["reported"]+.4,y,f'{r["category_coverage_pct"]:.0f}% listed',color=dark,va="center")
    ax.set_xlim(0,28);ax.set_yticks([0,1],["Phase 2","Phase 1"]);ax.set_ylim(-.65,1.65)
    ax.set_xticks([0,5,10,15,20,25]);ax.set_xlabel("Number of heritage assets (published counts)",color=muted)
    ax.tick_params(axis="both",length=0,labelcolor=muted);ax.spines[:].set_visible(False)
    ax.grid(axis="x",alpha=.13);ax.set_axisbelow(True)
    fig.text(.16,.325,"■  Category listed",color=teal,fontsize=11,weight="bold")
    fig.text(.40,.325,"▧  Category not allocated by source",color="#865A2B",fontsize=11,weight="bold")
    fig.text(.065,.27,"Cross-source QA",fontsize=16,color=dark,weight="bold")
    fig.text(.067,.225,"39 = 22 + 17",fontsize=22,color=teal,weight="bold")
    fig.text(.067,.19,"Portfolio totals reconcile; both public sources report 39.",fontsize=11,color=muted)
    fig.text(.55,.225,"24 vs. 22",fontsize=22,color=coral,weight="bold")
    fig.text(.55,.19,"Initial planning vs. reported Phase 1 count.",fontsize=11,color=muted)
    fig.text(.067,.105,"Not an operational status or condition audit. No locations, layouts, individual site records or outcomes included.",fontsize=10,color=muted)
    fig.text(.067,.068,"Sources: Chronicle Heritage project case study; Rakan A. Alanazi, IAIA24, slides 14, 17 and 24.",fontsize=9,color=muted)
    fig.savefig(ROOT/"figures"/"reporting-audit.png",dpi=180,bbox_inches="tight",pad_inches=.24,facecolor=paper)
    plt.close(fig)

    # Original explanatory diagram: process roles, not site design.
    fig=plt.figure(figsize=(12,5),facecolor=paper)
    fig.text(.06,.88,"From assessment to conservation",color=dark,fontsize=26,weight="bold")
    fig.text(.06,.80,"How reported heritage-management decisions relate to a general HIA lifecycle",color=muted,fontsize=12)
    stages=[
        ("01","Baseline","Record heritage fabric,\nfeatures and setting"),
        ("02","Assessment","Evaluate physical and\nvisual effects"),
        ("03","Mitigation","Review alternatives and\nminimize disturbance"),
        ("04","Monitoring","Observe implementation\nand document effects"),
    ]
    for i,(num,title,desc) in enumerate(stages):
        x=.065+i*.233
        fig.patches.append(FancyBboxPatch((x,.30),.208,.37,boxstyle="round,pad=0.012,rounding_size=0.012",transform=fig.transFigure,facecolor="#E8EDE6",edgecolor="none"))
        fig.text(x+.016,.59,num,fontsize=18,color=teal,weight="bold")
        fig.text(x+.016,.495,title,fontsize=15,color=dark,weight="bold")
        fig.text(x+.016,.372,desc,fontsize=10.5,color=muted,linespacing=1.35)
        if i<3: fig.text(x+.213,.47,"›",fontsize=22,color=gold,weight="bold")
    fig.text(.065,.19,"Reported themes: feature documentation  •  water management  •  impact mitigation  •  archaeological monitoring",color=dark,fontsize=11)
    fig.text(.065,.095,"Generalized analytical framework. No locations, operational details or implementation outcomes shown.",color=muted,fontsize=9)
    fig.savefig(ROOT/"figures"/"conservation-workflow.png",dpi=180,bbox_inches="tight",pad_inches=.24,facecolor=paper)
    plt.close(fig)

def main():
    result=audit(read_rows("phase_counts.csv"),read_rows("category_counts.csv"))
    (ROOT/"outputs").mkdir(exist_ok=True); (ROOT/"figures").mkdir(exist_ok=True)
    (ROOT/"outputs"/"audit.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    render(result)
    print(json.dumps(result,indent=2))

if __name__ == "__main__":
    main()
