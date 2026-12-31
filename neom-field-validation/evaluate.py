"""Reproducible, non-geographic QA benchmark inspired by NEOM field verification.
No real locations, imagery, archaeological records or employer model weights.
All benchmark samples and scores are generated, not reported by NEOM.
"""
from pathlib import Path
import csv
import json
import math
import random
from collections import Counter

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
SEED = 1729
N = 240
REQUIRED = ("record_id", "candidate_id", "review_status", "evidence_ref", "reviewer_id", "schema_version")

def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def generate():
    """Fictional image-review candidates with an independent reference label."""
    rng = random.Random(SEED)
    samples = []
    for idx in range(N):
        truth = int(rng.random() < 0.28)
        # Two overlapping score distributions; NOT a fitted or deployed detector.
        score = rng.betavariate(5.0, 2.6) if truth else rng.betavariate(2.1, 5.7)
        samples.append({"candidate_id": f"SYN-{idx+1:03d}", "reference_label": truth,
                        "confidence": round(score,5), "batch": f"B{idx//40+1:02d}"})
    # Explicitly injected QA errors, separate from the candidate evaluation.
    records = []
    for i, sample in enumerate(samples[:36], 1):
        records.append({"record_id": f"REC-{i:03d}", "candidate_id": sample["candidate_id"],
                        "review_status": "confirmed" if sample["reference_label"] else "rejected",
                        "evidence_ref": f"DEMO-EVIDENCE-{i:03d}", "reviewer_id": f"DEMO-{i%3+1}",
                        "schema_version": "1.0"})
    records[4]["evidence_ref"] = ""
    records[9]["review_status"] = "pending"
    records[14]["reviewer_id"] = ""
    records[19]["candidate_id"] = "SYN-999"
    records[24]["schema_version"] = "0.9"
    records[30]["record_id"] = records[29]["record_id"]
    records[32]["review_status"] = "confirmed" if records[32]["review_status"]=="rejected" else "rejected"
    return samples, records

def metrics(samples, predictions):
    y = [int(x["reference_label"]) for x in samples]
    tp = sum(a==b==1 for a,b in zip(y,predictions))
    tn = sum(a==b==0 for a,b in zip(y,predictions))
    fp = sum(a==0 and b==1 for a,b in zip(y,predictions))
    fn = sum(a==1 and b==0 for a,b in zip(y,predictions))
    precision = tp/(tp+fp) if tp+fp else 0
    recall = tp/(tp+fn) if tp+fn else 0
    return {"tp":tp,"fp":fp,"tn":tn,"fn":fn,"precision":precision,"recall":recall,
            "f1":2*precision*recall/(precision+recall) if precision+recall else 0,
            "specificity":tn/(tn+fp) if tn+fp else 0}

def threshold_metrics(samples, threshold):
    return metrics(samples, [int(float(x["confidence"]) >= threshold) for x in samples])

def review_policy(samples, low, high):
    """Oracle-assisted bound; review labels taken from reference, not actual humans."""
    assert 0 <= low < high <= 1
    flags = [low <= float(x["confidence"]) < high for x in samples]
    predictions = [int(x["reference_label"]) if flag else int(float(x["confidence"]) >= high)
                   for x,flag in zip(samples,flags)]
    return {"low":low,"high":high,"review_count":sum(flags),
            "review_fraction":sum(flags)/len(samples),**metrics(samples,predictions)}

def qa_flags(samples, records):
    truth = {s["candidate_id"]: int(s["reference_label"]) for s in samples}
    duplicates = Counter(r["record_id"] for r in records)
    flags=[]
    for i,r in enumerate(records,1):
        errors = [f"MISSING_{f.upper()}" for f in REQUIRED if not r.get(f)]
        if duplicates[r["record_id"]] > 1: errors.append("DUPLICATE_RECORD_ID")
        if r["candidate_id"] not in truth: errors.append("UNKNOWN_CANDIDATE")
        if r["schema_version"]!="1.0": errors.append("SCHEMA_VERSION_MISMATCH")
        if r["review_status"] not in {"confirmed","rejected"}: errors.append("UNRESOLVED_REVIEW")
        if r["candidate_id"] in truth and r["review_status"] in {"confirmed","rejected"}:
            if int(r["review_status"]=="confirmed") != truth[r["candidate_id"]]:
                errors.append("REFERENCE_DISAGREEMENT")
        for issue in errors:
            flags.append({"row":i,"record_id":r["record_id"],"candidate_id":r["candidate_id"],
                          "issue":issue,"release_status":"hold"})
    return flags

def main():
    samples,records=generate()
    write_csv(DATA/"synthetic_candidates.csv", samples)
    write_csv(DATA/"synthetic_field_records.csv", records)
    baseline = threshold_metrics(samples,.5)
    policy = review_policy(samples,.35,.65)
    curve=[{"threshold":i/100,**threshold_metrics(samples,i/100)} for i in range(5,96,5)]
    budgets=[review_policy(samples,round(.5-width,2),round(.5+width,2)) for width in (.05,.10,.15,.20,.25,.30)]
    flags=qa_flags(samples,records)
    write_csv(OUT/"threshold_sweep.csv", curve)
    write_csv(OUT/"review_tradeoffs.csv", budgets)
    write_csv(OUT/"qa_exceptions.csv", flags)
    summary={"seed":SEED,"samples":len(samples),"reference_positive":sum(s["reference_label"] for s in samples),
             "fixed_threshold":.5,"baseline":baseline,"review_policy":policy,
             "qa":{"records":len(records),"held_records":len(set(f["row"] for f in flags)),
                   "flag_count":len(flags),"issue_counts":dict(Counter(f["issue"] for f in flags))},
             "published_context":{"survey_km2":5948,"recorded_sites_minimum_exclusive":2000,
                                  "model_count":5,"relative_detection_low":2.47,"relative_detection_high":2.96},
             "warning":"Benchmark is synthetic. Human review is simulated using reference labels; performance is an optimistic bound, not a forecast or NEOM result."}
    OUT.mkdir(exist_ok=True)
    (OUT/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    main()
