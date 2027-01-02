# The Stones Between Two Worlds
## NEOM's terrestrial archaeological evidence | SQL and Python
![NEOM archaeological evidence graphic with original cairn and stone-circle schematics, published regional survey figures and separate EAMENA comparison](NEOM_Evidence_Atlas_Research.jpg)

**Research question:** What does the published NEOM survey reveal about ancient stone-built features, and what can we establish about their types, distribution and significance?

**Reading the figure:** The three panels distinguish documented survey totals, schematic examples of cairns and stone circles, and the separate EAMENA remote-sensing study. The figures do not map archaeological sites; the NEOM conference abstracts do not provide counts by stone-feature type or period.

**What this shows:** Verified program totals and examples named in the NEOM machine-learning abstract, plus separately identified comparative feature forms from EAMENA. The diagrams are illustrative morphology, not original photographs, plans, or diagnostic training material. The 2023 broader conference presentation covers Paleolithic through Late Islamic research.

**Why it matters:** The scale of the land surveys demonstrates the importance of systematically recording archaeological evidence. Yet a public abstract cannot supply a site inventory. This project translates imperfect archaeological source material into structured, traceable data while retaining omissions, qualifiers, and independent source populations.

[Download interactive evidence register](index.html) and open it locally in a browser. Filter by source, evidence type or keyword. [Download the original atlas as a PDF](NEOM_Evidence_Atlas.pdf). The updated research graphic above retains the source aggregates, interpretation limits and original schematic forms.

### Finding
Crawford et al. (2025) report >2,000 sites across 5,948 km² and two land surveys in 2022–23. The abstract names cairns and stone circles as examples for their five models but provides no per-type counts. Jameson et al. (2025) interpret the terrestrial evidence in terms of regional mobility and exchange. No numerical allocation of the 2,000+ sites by type or period is published in these abstracts.

The independent 2022 EAMENA article (Section 3) reports 32 probable V-shaped kites and describes two groups of possible mustatil-type structures: two examples and at least six others, yielding a derived minimum of eight. Those counts belong only to the separate remote-sensing study, not Fallon’s employer survey; no ground verification was conducted in that independent study. They cannot be merged with the NEOM totals. Other comparative records in this register do not encode full-survey counts; the paper also gives some partial counts for predicted impact areas (Section 4.4), which are not equivalent to full-survey totals. EAMENA states that its underlying site records require registration to access. No such records were retrieved or republished.

### Technical work demonstrated
- Relational SQLite schema with source and evidence tables joined by foreign key.
- Vocabulary and CHECK constraints distinguish exact published numbers, strict and inclusive lower bounds, qualitative evidence and unknown values.
- SQL views provide provenance and isolate per-feature count coverage by source. Unknown counts remain NULL, never zero.
- Python ingestion, integrity checks, reproducible visualization and a standalone filterable evidence register.
- The 16 records encode selected claims from published sources, **not 16 actual archaeological sites**.

Run:
```bash
python build.py
python visualize.py
python make_viewer.py
```
Python standard library and Matplotlib/NumPy are required. Open atlas.sqlite in SQLite or DB Browser, and execute the queries in queries.sql. The source and evidence CSVs contain the coded observations; coverage.csv and test_results.txt are regenerated. No site coordinates, private records or employer database schema are included.

### Sources
- [Crawford et al. 2025: Optimizing Archaeological Surveys in NEOM with Machine Learning](https://frontoffice.inviteo.com/icaane2025/abstracts/export/exportAbstract-A17359PS.pdf).
- [Jameson et al. 2025: Large-scale archaeological land surveys, phases I and II](https://frontoffice.inviteo.com/icaane2025/abstracts/export/exportAbstract-A17218PS.pdf).
- [Jansen van Rensburg et al. 2023: Site distribution and the longue durée](https://iasarabia.org/wp-content/uploads/2023/07/IASA-Seminar-Abstracts-2023-rev.pdf#page=18). The presentation also discusses maritime research; Fallon did not participate in maritime work.
- [Fradley and Gyngell (2022): Landscapes of Mobility and Movement in North-West Arabia](https://doi.org/10.3390/land11111941), independent EAMENA survey.

Inspired by Fallon's 2022 NEOM terrestrial fieldwork, classification of AI detections, Codifi recording and community engagement. This is independent, AI-assisted learning, not an employer deliverable, assertion of authorship, personal discovery or publication of confidential archaeological records.
