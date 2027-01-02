# Geospatial Analysis Portfolio
### Fallon Akerson | Archaeology · GIS · Remote Sensing · Python

Ten selected public-data case studies, with additional studies archived below and one clearly separated synthetic training exercise connecting archaeological field experience to practical Earth observation, terrain analysis, heritage conservation and research communication.

> **About the selected geospatial studies:** Independent, AI-assisted learning demonstrations, executed in Python and grounded in public scientific data. The Original University Research section documents separate, earlier academic work. They are not past employer deliverables, peer-reviewed research, or claims that Fallon performed these analyses during employment. No private employer records or precise archaeological site locations are included.

## Original University Research | University of Utah

These original academic works (2018–2020) are distinct from the later AI-assisted studies below. [Read the academic research record](original-university-research/README.md) for methods, authorship and sources.

- **2020 — What do different proxies across the Great Basin show?** Co-authored with Paul E. Allgaier Jr. Original April 27, 2020 Keynote poster comparing 60 years of daily temperature and precipitation across Salt Lake City, Elko, Reno and Winnemucca, using Kolmogorov–Smirnov tests.
- **2019 — Bears Ears pottery distribution.** UROP research with Blake Vernon; a recovered original map fragment survives, but the complete poster has not been verified. Megadroughts research assistantship was separate.
- **2019 — Great Basin paleoenvironment.** Original academic literature review.
- **2018 — Meat Consumption on Rich Neck Plantation.** Single-author original academic study comparing archaeological and historical faunal assemblage evidence using logistic regression/GLM.
- **2018 — A Preliminary Analysis of a Discrete Biface Manufacture and Lithic Reduction Locus.** Co-authored conference poster documented in the [Great Basin Anthropological Conference program](https://greatbasinanthropologicalassociation.org/wp-content/uploads/2018/10/GBAC_2018_FINAL_PROGRAM.pdf#page=33).

The [University of Utah 2019 research profile](https://anthro.utah.edu/_resources/documents/department_newsletters/anthro_newsletter_2019.pdf#page=9) supplies further institutional context. Original private research files and sensitive locations are not republished, and no journal-publication status is claimed.

## Featured study | NEOM: The Line in Four Frames

[Explore the full case study](neom-the-line/README.md) · [Interactive comparison (download HTML)](neom-the-line/index.html) · [Source metadata](neom-the-line/source.json)

A six-year construction chronology of the western coastal segment in Tabuk Province, Saudi Arabia, using actual December 2020, 2022, 2024 and 2026 Sentinel-2 imagery. Inspired by Fallon's NEOM field experience, the study documents a visibly traceable coastal cut and two rectangular compound envelopes with annotated imagery, estimated dimensions and reproducible Python.

![NEOM coastal satellite images from December 2020, 2022, 2024 and 2026 showing visible earthworks and two rectangular compounds](neom-the-line/outputs/neom_timeline.jpg)

**What this shows:** Four satellite dates show the coastal landscape changing from a pre-announcement baseline to visible construction disturbances. They demonstrate observable change, not the completion status of the entire development.

## Archaeological monitoring and heritage conservation

### NEOM: The Stones Between Two Worlds

[Explore the archaeological evidence atlas](neom-evidence-atlas/README.md) · [Interactive evidence register (download HTML)](neom-evidence-atlas/index.html) · [SQLite database](neom-evidence-atlas/atlas.sqlite)

A visual and relational data study translating the published NEOM terrestrial survey findings into source-linked records. The original schematics and data filters distinguish verified figures from independent comparative evidence and unpublished counts. Demonstrates SQL schema design, data normalization, source provenance and validation.

**Research question:** What does the published NEOM survey reveal about ancient stone-built features, and what can we establish about their types, distribution and significance?

![NEOM archaeological evidence graphic with six original stone-feature schematics, published regional survey figures and separate EAMENA comparison](neom-evidence-atlas/NEOM_Evidence_Atlas_Research.jpg)

**What this shows:** More than 2,000 sites across 5,948 km², with published independent comparative counts of 32 probable kites and at least eight possible mustatil-type structures separated from the NEOM program totals. No NEOM per-type breakdown is supplied by the project abstracts; unknown values remain unknown.

### Before the Panels: Bissell Basin Archaeology

[Explore the GIS case study](edwards-sanborn/README.md) · [Download native QGIS project](edwards-sanborn/Desert_Archives_QGIS_Project.zip)

Inspired by Fallon's 2022 Phase III excavation with Statistical Research, Inc. The official DoD report documents 253 sites and data recovery at 157. Real USGS terrain, slope and relief layers, an aggregate evidence audit and original atlas illustrate the relationship between large-scale renewable development and heritage protection, without site locations.

**Research question:** How did archaeological assessment and mitigation shape the Edwards Sanborn solar development?

![Bissell Basin archaeology: regional USGS relief, land-use comparisons and published archaeological treatment counts](edwards-sanborn/Desert_Archives_Atlas.jpg)

**What this shows:** The regional relief map shows the broad desert landscape. Bars compare 6,000 acres evaluated, 4,000 acres considered suitable for leasing and 2,519 acres actually included; the second plot distinguishes 253 reported archaeological sites from the 157 receiving data recovery. The 157 is not a count of destruction.

**Primary sources:** [DoD Cultural Resources Update, Summer 2023, pp. 2–3](https://www.fedcenter.gov/admin/itemattachment.cfm?attachmentid=1247#page=2), [SRI regional outreach StoryMap](https://storymaps.arcgis.com/stories/9d15b2b616f049e0b3eddcf96ee7d9e3), and [USGS 3DEP National Map](https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer).

### Dating AlUla’s Mudbrick Architecture

[Explore the independent case study](alula-mudbrick-chronology/README.md) · [Interactive chronology (download HTML)](alula-mudbrick-chronology/index.html)

Using published laboratory radiocarbon data from 11 samples across six building units, this independent Python analysis compares 33 reported calendar intervals and paired charcoal/fiber results, with transparent source QA. No architectural fieldwork or original laboratory analysis is attributed to Fallon.

**Research question:** How does the choice of charcoal or plant fiber affect the interpretation of published radiocarbon dates for AlUla’s historic buildings and excavated walls?

![Illustrated AlUla mortar chronology poster, showing 11 samples as separate calendar intervals and published photos of Old Town and excavated walls](alula-mudbrick-chronology/figures/mudbrick-illustrated.jpg)

Source: [Gilento, Pesce, Vernet & Pesce (2024)](https://doi.org/10.1017/RDC.2024.59), Table 3 and Figures 1, 6. Photos: Piero Gilento / Archaïos, cropped and incorporated, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

**What this shows:** Horizontal bands are separate published calibrated date intervals, not single construction dates. Gaps between bands indicate alternatives in the reported calibration.

### AlUla’s Paleolithic Toolmakers

[Explore the artifact evidence study](alula-lithic-evidence/README.md) · [Interactive evidence atlas (download HTML)](alula-lithic-evidence/index.html)

A reproducible audit of the 2023 Site 3 HIA publication that Fallon identifies with the Local Building Materials survey. The team's 60 newly recorded sites, 264 features and diagnostic lithics led to a conservation recommendation. Original schematic graphics, the published artifact-photo links and openly licensed comparative Arabian stone-tool photographs make the evidence accessible while preserving uncertainty and sensitive site locations.

**Research question:** How did the walkover survey change the development recommendation, and what lithics support that inference?

![Survey metrics and generic diagnostic-tool schematics; 60 newly recorded sites, 2 previously known, 264 features, and at least 22 Paleolithic-related sites](alula-lithic-evidence/outputs/lithic_evidence.jpg)

**What this shows:** The counts show the scale of the documented survey, while the typological illustrations explain why diagnostic handaxes and flakes support earlier and later Paleolithic presence. The survey evidence led to a recommendation to avoid development.

**Primary source:** Doherty, Quartermaine & Tremblay, *HIA Success Story in AlUla: A Beneficial Balance*, printed pp. 217–246, [Site 3 findings and original artifact figures](https://www.researchgate.net/publication/382369174_Research_on_Heritage_Impact_Assessment_Proceedings_of_AlUla_International_Conference_on_Heritage_Impact_Assessment). The original Site 3 photographs are linked in the study README; reproduction rights have not been verified.

### Where the Creek Meets the City

[Explore the case study](chollas-creek/README.md) · [Download native QGIS project](chollas-creek/Chollas_Creek_QGIS_Project.zip)

An urban environmental GIS study inspired by Fallon's 2026 construction monitoring experience near Federal Boulevard. Real USGS terrain, legacy NLCD imperviousness data, and public drainage geometry underpin three proximity zones and terrain transects. About 63% of the nearest zone is estimated to be impervious in the 2021 legacy product; differences from 2001 are small. Includes 11 validated editable layers and an A3 analytical atlas. Not a hydraulic model, project boundary or restoration outcome assessment.

![Chollas Creek analytical atlas](chollas-creek/Chollas_Creek_Atlas.png)

**What this shows:** The map compares land surface sealing in distance bands from the drainage axis. The nearest band is about 63% impervious, showing existing urban pressure rather than a measured restoration effect.

## Published archaeological data and QA

These independent, AI-assisted public-data studies relate to methods used in Fallon's Saudi fieldwork, without attributing other teams' results to her.

- [**Animals Through Time**](alula-rock-art/README.md): 33 published motif categories, early/late proportions, and a documented four-count discrepancy. Includes an illustrated research poster using published rock art photographs. Source: [Guagnin et al. (2026), Table 1](https://doi.org/10.1111/aae.70015).
- [**Dated Remains: Bronze Age Tomb Types**](arabian-tomb-chronology/README.md): 51 published determinations (40 Bronze Age); calibrated date intervals and screening flag audit. Includes an illustrated poster and separately credited comparative Khaybar tomb photographs. Comparative research, not the Nabataean excavation at Al-Bad'a.
- [**Local Building Materials HIA — supplementary evidence audit**](alula-lithic-evidence/hia-audit/README.md): source-level Site 2 versus Site 3 summary, retaining discrepant counts rather than inventing a reconciliation.

## Regional landscape and terrain studies

### Lake Gilbert: A Lost Great Basin Landscape

[Explore the full case study](lake-gilbert/README.md) · [Interactive water-level explorer (download HTML)](lake-gilbert/index.html) · [Source metadata](lake-gilbert/source.json)

Inspired by two University of Utah excavation seasons in Grass Valley, Nevada (June–July 2018 and July 2019). A real USGS 3DEP elevation surface and literature-constrained water levels support connected paleolake modeling, 3D terrain, hypsometry, storage sensitivity and a regional cross-section. The modeled highstand is approximately 409 km²; the recessional scenario is 215 km². These are modern-terrain scenarios, not surveyed prehistoric shorelines.

![Lake Gilbert modeled water-level scenarios](lake-gilbert/outputs/lake_gilbert_maps.jpg)

**What this shows:** The two maps show modeled connected water extent for published shoreline elevation scenarios. A 26 m change corresponds to approximately 194 km² more modeled water surface.

### Mojave Solar Change Detection

[Open the notebook](04_mojave_sentinel2_change.ipynb) · [Data provenance](mojave_sentinel2_metadata.json)

Public Copernicus Sentinel-2 imagery of the Sanborn solar development near Mojave, California, connects directly to Fallon's construction monitoring experience. A same-season comparison from June 2024 to June 2026 applies reflectance scaling, a scene-quality mask and a near-infrared change threshold.

**Result:** 98.5% paired pixel validity; 5,767 pixels flagged at a near-infrared decrease threshold of 0.08. These are candidates for visual review, not a validated solar-panel footprint.

![Mojave Sentinel-2 true color images and NIR change map](mojave_sentinel2_change.png)

**What this shows:** The left and middle images show the same area on two dates. The final panel highlights pixels with a specified near-infrared decline; colored pixels are candidates for inspection, not a validated construction footprint.

**Project context:** [Sanborn 2.0 public environmental review](https://ceqanet.lci.ca.gov/2019060259/19) and [Enterprise Solar Storage public environmental review](https://ceqanet.lci.ca.gov/2023050214). Contains modified Copernicus Sentinel data (2024, 2026).

## Additional archived studies

These standalone projects remain available, with their original analyses and citations. They are not part of the selected folio gallery.

- [The Stone Signature](uttr-geochemistry/README.md): published lithic geochemistry.
- [Beneath the Souq](alula-old-town/README.md): public pedestrian-route geometry and heritage monitoring context.
- [Project SECURE](project-secure/README.md): public aggregate reporting and heritage mitigation audit.
- [Western Nafud archaeological record quality](western-nafud-qa/README.md): 8,558 unique records from Oxford EAMENA's openly licensed dataset; no site coordinates republished.

- [Recovering a Field Season](grass-valley-fieldwork-metadata/README.md): independent archival metadata exercise.

## Optional learning exercise | synthetic data only

### NEOM | From Detection to Defensible Records

[Explore the technical QA study](neom-field-validation/README.md)

Inspired by Fallon's field verification of machine-learning detections, classification of natural versus cultural targets and feedback recorded using Codifi. A reproducible Python evaluation uses explicitly synthetic, non-geographic scores and records to demonstrate classification metrics, review workload and data-quality checks. The published NEOM project-level results are presented separately; synthetic results are not actual model performance.

![NEOM field-validation workflow](neom-field-validation/outputs/neom_workflow_qa.jpg)

**What this shows:** The evaluation compares a simulated fixed score threshold with an idealized review policy. It illustrates how reviewing uncertain records can reduce classification misses, not measured NEOM accuracy.

## Reproduce the analyses

Each case study provides scripts or a notebook, public source documentation, data access instructions, test outcomes, figures, and interpretation limits. A December 2026 quality review independently checked numerical results and visual readability, corrected ambiguously defined source statistics, and replaced illustrative workload graphics with measured public-route geometry. Consult its README for dependencies. The Mojave notebook embeds a fixed data snapshot; other studies use public source datasets or documented factual aggregates. The separate optional exercise uses synthetic data only.

```bash
python -m pip install -r requirements.txt
python run_checks.py  # Mojave notebook smoke test
```

## Data and attribution

- **Copernicus Sentinel-2:** Modified Copernicus Sentinel data via [Element 84 Earth Search](https://earth-search.aws.element84.com/v1); see individual study attribution.
- **OpenStreetMap and Copernicus GLO-30:** Public road geometry and surface elevation for AlUla Old Town; see its source and ODbL attribution.
- **RCU and Chronicle Heritage:** Public Project SECURE factual aggregate counts and assessment context, with original analysis and figures.
- **USGS 3DEP:** [National Map elevation service](https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer), Lake Gilbert terrain.
- Sources for project history, scientific reference levels and limitations appear in each study's README.

[LinkedIn](https://www.linkedin.com/in/fallon-akerson-8a3155183/) · [Kaggle](https://www.kaggle.com/fallonakerson)
