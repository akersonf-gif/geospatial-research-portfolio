# Protecting heritage without losing context
### Project SECURE · AlUla, Saudi Arabia | Public-source conservation analytics

![Project SECURE reporting audit](figures/reporting-audit.png)

**What this shows:** The bars show how many of the program's 39 assets are represented by published category totals. Phase 2 has seven assets with unspecified categories; this is a reporting gap, not missing or damaged sites.

A protective intervention brings its own archaeological footprint. Heritage impact assessment (HIA) makes the conservation question explicit: **how can an intervention protect heritage while respecting the archaeological fabric, landscape setting and visitor experience?**

This independent portfolio study draws on publicly reported results from a project in which Fallon Akerson participated as an archaeological monitor in 2024. It is retrospective desk-based analysis, not Fallon’s original field dataset, an official RCU report, or a claim to have led the whole program.

## Findings

| Reporting metric | Phase 1 | Phase 2 | Portfolio |
|---|---:|---:|---:|
| Reported assets | 22 | 17 | 39 |
| Assets represented by category counts | 22 | 10 | 32 |
| Not allocated to a category in the public summary | 0 | 7 | 7 |
| Public category coverage | 100% | 58.8% | 82.1% |

Both the RCU conference presentation and Chronicle's project overview describe a portfolio of 39 heritage assets. The consultant's phase totals reconcile exactly. However, the Phase 2 category list totals only 10 of the reported 17. The remaining seven have **unknown category allocation** in this particular public source; they have not been counted as missing sites, incomplete work or any type of operational risk.

The RCU presentation separately refers to an initial plan involving 24 Phase 1 sites; Chronicle reports a 22-site Phase 1. The two figures have different reported contexts and cannot be reconciled without approved underlying documentation. The difference is retained as a source-comparability flag rather than silently overwritten.

## From impact assessment to conservation decisions

![General heritage assessment lifecycle](figures/conservation-workflow.png)

**What this shows:** This conceptual workflow explains how field observations feed assessment, mitigation decisions and monitoring. It does not estimate conservation effectiveness.

| Assessment stage | Evidence input | Conservation purpose |
|---|---|---|
| Scope and baseline | Field descriptions, condition and setting | Define the heritage values an intervention must respect |
| Assess potential effects | Physical and visual impacts, ground disturbance | Compare potential effects and refine proposed interventions |
| Evaluate mitigation | Alternatives, consultation and impact statement | Limit unnecessary alteration and preserve heritage integrity |
| Observe implementation | Archaeological monitoring | Document discoveries and assess effects during work |

The public RCU presentation reports that the HIA process informed recording of additional features, water-management considerations, revisions to interventions, selection of excavation methods and collaboration among project disciplines. The contractor reports archaeological monitoring during implementation.

These are **qualitative examples of assessment informing conservation**, not measured before-and-after outcomes. A numerical effectiveness score would require consistent condition assessments, monitoring records, defined outcome measures and authorized access. None are available in the sources reviewed. This study therefore deliberately does not generate such a score.

## Protecting a living landscape | regional heritage context

![Project SECURE public heritage corridor and 39-asset scope](heritage-context/project_secure_heritage_context.png)

**What this shows:** Four public visitor landmarks placed in schematic north–south order to introduce AlUla’s heritage setting. The separate dot chart gives actual reported totals: 22 Phase 1 and 17 Phase 2 assets. The public sources do not identify these four landmarks as members of the program. The diagram is not a geographic inventory or fence map. [Read source notes and reproduce the graphic](heritage-context/README.md).

## Data lineage and quality rules

- The two public documents are independent reporting perspectives on the same program; their totals are not combined.
- Category labels are harmonized into broader heritage classes. The counts are taken directly from the contractor's published category breakdown; categories are not inferred from photographs or site descriptions.
- Unknown category allocations remain unknown. Coverage means proportion of the reported count represented by the category list, not a measure of project progress or heritage condition.
- Arithmetic validation checks phase sums, duplicate category records, invalid counts and category subtotals that exceed the phase total.
- Historical planning references and reported portfolio counts remain separate data records.
- The dataset contains aggregate counts only. No site-level coordinates, security plans, monitoring logs, photographs of remains or restricted project records are included.

## Reproduce

Requires Python 3.10+ with Matplotlib. No credentials, mapping API, external download, or proprietary software are needed.

```bash
python -m pip install -r requirements.txt
python analysis.py
python -m unittest discover -s tests -v
```

| File | Purpose |
|---|---|
| `data/phase_counts.csv` | Source-attributed reported and initial planning counts |
| `data/category_counts.csv` | Published category subtotals, normalized labels |
| `data/decision_evidence.csv` | Qualitative conservation decision evidence |
| `outputs/audit.json` | Machine-readable derived metrics |
| `figures/` | Original aggregate visualization and conceptual HIA lifecycle |
| `analysis.py`, `tests/` | Reproducible analysis and validation |

## Public sources

1. Chronicle Heritage. [AlUla Project SECURE Heritage Impact Assessment](https://www.chronicleheritage.com/case-studies/alula-project-secure-heritage-impact-assessment/). Primary contractor account and category totals. See project overview, approach, results and heritage assets.
2. Chronicle Heritage. [Project SECURE case study highlights](https://www.chronicleheritage.com/wp-content/uploads/2024/04/Chronicle_Case-Study_Project-Secure-HIA_v3.pdf). Companion one-page report.
3. Alanazi, Rakan A. (2024). [The role of Impact Assessments in protecting and enhancing heritage: a case study from AlUla County, Saudi Arabia](https://2024.iaia.org/presentations/Rakan%20IAIA24.%20Final.pdf). IAIA24 conference, Dublin, slides 14, 17 and 24; see also slide 12 for the general planning context.

The original sources retain their respective rights. This portfolio supplies original code, analysis and visuals derived from factual public counts and paraphrased qualitative evidence; it does not reproduce slides, photos or maps.
