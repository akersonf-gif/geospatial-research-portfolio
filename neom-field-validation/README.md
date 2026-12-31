# From Detection to Defensible Records
## NEOM-inspired human-in-the-loop evaluation & digital field-record QA

![Reproducible technical benchmark](outputs/neom_workflow_qa.jpg)

**What this shows:** The evaluation compares a simulated fixed score threshold with an idealized review policy. It illustrates how reviewing uncertain records can reduce classification misses, not measured NEOM accuracy.

**Independent learning demonstration • Python • classification evaluation • record schema validation • data stewardship**

### Why this project

Fallon's 2022 NEOM terrestrial survey work involved leading international field crews, hiking to remotely identified targets, verifying whether features were natural or cultural, recording labels in digital field tools including Codifi, and providing feedback for iterative machine-learning improvement (Fallon’s first-hand account). This portfolio explores the technical principles behind verification and quality control. It does **not** recreate her employer's detector, access original survey records, claim individual model training, or publish locations of cultural resources.

### Published evidence

Crawford et al. presented a comparative remote-sensing study at ICAANE 2025. The two NEOM land surveys commissioned in 2022–23 covered 5,948 km² and documented more than 2,000 sites. Researchers used four-band optical imagery, ArcGIS Pro's deep-learning tools, five Mask R-CNN models with ResNet-101, augmentation, and false-positive filtering. The combined machine/human approach reported 2.47–2.96 times the site detections of human-only inspection. These are **program-level published figures**, not Fallon's individual statistics or results from this demonstration.

Codifi is separately documented as a tablet-based field recording system by the Utah Historical Society's 2021 PaleoWest event announcement. PaleoWest's 2022 cultural-resource report in Eagle, Colorado, also describes use of a custom Codifi database on iPads. These corroborate the broader digital workflow, not the exact NEOM database schema or its internal integration. Fallon confirms using Codifi in her survey work.

### Technical experiment

The benchmark generates 240 fictional, non-geographic review candidates and binary reference labels (illustrative cultural versus natural features) using a fixed seed and deliberately overlapping beta distributions of scores. This is simulated confidence scoring, not imagery inference or a trained model. An illustrative fixed threshold of 0.50 is compared with a two-threshold review policy that sends uncertain examples (scores from 0.35 inclusive to 0.65 exclusive) to a fictional **perfect** reviewer. Review outcomes use the reference labels, creating an optimistic bound. Neither scores nor results represent actual archaeological detection capabilities.

A separate 36-row fictional field-record export tests seven QA rules:
- Required record, candidate, reviewer, evidence, status and schema fields.
- Unique record identifiers (both rows of an ambiguous duplicate are held).
- Valid joins to the candidate register.
- Supported schema version.
- Resolved review status.
- Agreement with the known reference label for this benchmark only.
- A release hold tag on every exception, preserving unresolved records rather than silently deleting them.

| Policy | TP | FP | TN | FN | Precision | Recall | F1 | Review workload |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Fixed threshold | 53 | 13 | 161 | 13 | 80.3% | 80.3% | 80.3% | 0 |
| Oracle review | 63 | 4 | 170 | 3 | 94.0% | 95.5% | 94.7% | 74 / 240 |

Eight of 36 synthetic export rows are held (seven deliberately injected faults, one affecting both duplicate rows). Precision is TP/(TP+FP), recall is TP/(TP+FN), and F1 is their harmonic mean. Zero denominators are assigned zero for reporting rather than treated as perfect scores. Sensitivity curves and review-load metrics are sample-specific rather than optimized recommendations. No production threshold or real archaeology search is suggested.

### Reproduce

```bash
python -m pip install -r requirements.txt
python evaluate.py
python visualize.py
python -m unittest -v
```

The evaluator and unit tests require only Python's standard library; the graphic requires NumPy and Matplotlib. Six tests cover deterministic generation, accounting identities, recall monotonicity, review routing, seeded QA errors, and clean-record handling.

- [Fictional candidate CSV](data/synthetic_candidates.csv)
- [Fictional field-record CSV](data/synthetic_field_records.csv)
- [Metrics JSON](outputs/summary.json)
- [Threshold sweep](outputs/threshold_sweep.csv)
- [Review workload sensitivity](outputs/review_tradeoffs.csv)
- [Exception register](outputs/qa_exceptions.csv)
- [Test results](outputs/test_results.txt)

**Limitations:** No real site data, imagery, feature locations, coordinates, employer schema, or model weights. The synthetic dataset is unsuitable for evaluating archaeological detection or measuring human reviewer performance. The purpose is to demonstrate data validation, reproducibility, measurement literacy, and transparent reporting.

### Sources

1. Crawford, K., Bernardes, I., Mirro, M., Harrower, M., Simeon, P., & Karacic, S. (2025). *Optimizing Archaeological Surveys in Neom with Machine Learning: Improved Stone Feature Detection Using Mask R-CNN and ArcGIS Pro*. 14th ICAANE, Lyon. [Original conference abstract](https://frontoffice.inviteo.com/icaane2025/abstracts/export/exportAbstract-A17359PS.pdf).
2. Jameson et al. (2025). *Large scale archaeological land surveys of NEOM, North-West Arabia, phases I and II.* 14th ICAANE, Lyon. [Original abstract](https://frontoffice.inviteo.com/icaane2025/abstracts/export/exportAbstract-A17218PS.pdf).
3. Utah Historical Society (2021). [Archaeology and Historic Preservation Month 2021](https://history.utah.gov/blog/archaeology-and-historic-preservation-month-2021/), PaleoWest Codifi demonstrations.
4. PaleoWest field methods, Town of Eagle public report (2022), §5.2. [Public PDF](https://www.townofeagle.org/DocumentCenter/View/18307/16_101-Ping-Lane-Culture-Class-III#page=24).
5. Chronicle Heritage. [Digital technology and machine learning overview](https://lp.chronicleheritage.com/technology).

This is an independent, AI-assisted learning project. Original benchmark figures and code are not employer deliverables.
