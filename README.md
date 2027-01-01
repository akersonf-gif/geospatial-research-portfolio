# Geospatial Analysis Portfolio
### Fallon Akerson | Archaeology · GIS · Remote Sensing · Python

Eleven public-data research case studies, one archival-metadata pilot, and one clearly separated synthetic training exercise connecting archaeological field experience to practical Earth observation, terrain analysis, heritage conservation and research communication.

> **About this portfolio:** Independent, AI-assisted learning demonstrations, executed in Python and grounded in public scientific data. They are not past employer deliverables, peer-reviewed research, or claims that Fallon performed these analyses during employment. No private employer records or precise archaeological site locations are included.

## Featured study | NEOM: The Line in Four Frames

[Explore the full case study](neom-the-line/README.md) · [Interactive comparison (download HTML)](neom-the-line/index.html) · [Source metadata](neom-the-line/source.json)

A six-year construction chronology of the western coastal segment in Tabuk Province, Saudi Arabia, using actual December 2020, 2022, 2024 and 2026 Sentinel-2 imagery. Inspired by Fallon's NEOM field experience, the study documents a visibly traceable coastal cut and two rectangular compound envelopes with annotated imagery, estimated dimensions and reproducible Python.

![NEOM four-date annotated timeline](neom-the-line/outputs/neom_timeline.jpg)

**What this shows:** Four satellite dates show the coastal landscape changing from a pre-announcement baseline to visible construction disturbances. They demonstrate observable change, not the completion status of the entire development.

## Archaeological monitoring and heritage conservation

### NEOM | The Stones Between Two Worlds

[Explore the archaeological evidence atlas](neom-evidence-atlas/README.md) · [Interactive evidence register (download HTML)](neom-evidence-atlas/index.html) · [SQLite database](neom-evidence-atlas/atlas.sqlite)

A visual and relational data study translating the published NEOM terrestrial survey findings into source-linked records. The original schematics and data filters distinguish verified figures from independent comparative evidence and unpublished counts. Demonstrates SQL schema design, data normalization, source provenance and validation.

![NEOM evidence atlas](neom-evidence-atlas/NEOM_Evidence_Atlas.jpg)

**What this shows:** More than 2,000 sites across 5,948 km², with published independent comparative counts of 32 probable kites and at least eight possible mustatil-type structures separated from the NEOM program totals. No NEOM per-type breakdown is supplied by the project abstracts; unknown values remain unknown.

### Utah Test and Training Range | The Stone Signature

[Explore the full case study](uttr-geochemistry/README.md) · [Interactive chemistry comparison (download HTML)](uttr-geochemistry/index.html)

Inspired by Fallon's 2021 survey in the Great Salt Lake Desert's former Old River Bed delta. The analysis uses published aggregate XRF measurements for 203 geological specimens across seven source groups, along with reported material counts for three artifact classes. Demonstrates descriptive statistical standardization, exploratory comparison under an explicitly stated SD assumption, and transparent handling of unreported values. This is independent, AI-assisted research using published team findings.

![Great Salt Lake Desert source fingerprints](uttr-geochemistry/outputs/source_fingerprints.jpg)

**What this shows:** Chemical fingerprints vary between stone source groups. Under the exploratory assumption that the publication’s unspecified ± values represent standard deviations, Currie Hills and Flat Hills E are the closest pair; zirconium and strontium provide the strongest descriptive separation. This is not a classifier or a claim of laboratory work performed by Fallon.

### Edwards Sanborn | Desert Archives

[Explore the GIS case study](edwards-sanborn/README.md) · [Download native QGIS project](edwards-sanborn/Desert_Archives_QGIS_Project.zip)

Inspired by Fallon's 2022 Phase III excavation with Statistical Research, Inc. The official DoD report documents 253 sites and data recovery at 157. Real USGS terrain, slope and relief layers, an aggregate evidence audit and original atlas illustrate the relationship between large-scale renewable development and heritage protection, without site locations.

![Bissell Basin archaeology, regional USGS relief and published counts](edwards-sanborn/Bissell_Basin_Archaeology.jpg)

**What this shows:** The terrain panel shows the broad desert setting; the bars compare land evaluated with land leased and documented sites with sites undergoing recovery. 157 of 253 reported sites received recovery work, not necessarily destruction.

### AlUla Old Town | Beneath the Souq

[Explore the full case study](alula-old-town/README.md) · [Interactive street atlas (download HTML)](alula-old-town/index.html)

Inspired by Fallon's two Old Town infrastructure monitoring assignments (October 2022 and 2023); the latter involved utility trenching along Incense Road during renewal of water and wastewater networks documented in the [2023 RCU annual report](https://www.rcu.gov.sa/getmedia/b721eea8-91ad-4649-b1f0-786750166797/RCU-Annual-Report-2023-EN-Public.pdf#page=21). She did not perform mudbrick building conservation or architectural survey. A 579 m unnamed public pedestrian route, actual Copernicus surface model and measured digitized route geometry explore the organization of heritage documentation. The selected route is not verified as Incense Road, the official project route or actual utility alignment.

![AlUla street archaeology atlas](alula-old-town/outputs/old_town_street_atlas.jpg)

**What this shows:** The public pedestrian-route map and elevation profile place heritage street monitoring in context; the bars show lengths of the 14 digitized public route segments, not field sampling intervals or trench dimensions.

### AlUla Old Town | Time within earth mortar

[Explore the independent case study](alula-mudbrick-chronology/README.md) · [Interactive chronology (download HTML)](alula-mudbrick-chronology/index.html)

Using published laboratory radiocarbon data from 11 samples across six building units, this independent Python analysis compares 33 reported calendar intervals and paired charcoal/fiber results, with transparent source QA. No architectural fieldwork or original laboratory analysis is attributed to Fallon.

![AlUla mortar chronology](alula-mudbrick-chronology/outputs/mortar_chronology.jpg)

**What this shows:** Horizontal bands are separate published calibrated date intervals, not single construction dates. Gaps between bands indicate alternatives in the reported calibration.

### AlUla Paleolithic | AlUla’s Paleolithic Toolmakers

[Explore the artifact evidence study](alula-lithic-evidence/README.md) · [Interactive evidence atlas (download HTML)](alula-lithic-evidence/index.html)

A reproducible audit of the 2023 Site 3 HIA publication that Fallon identifies with the Local Building Materials survey. The team's 60 newly recorded sites, 264 features and diagnostic lithics led to a conservation recommendation. Original schematic graphics, the published artifact-photo links and openly licensed comparative Arabian stone-tool photographs make the evidence accessible while preserving uncertainty and sensitive site locations.

![Survey metrics and diagnostic evidence](alula-lithic-evidence/outputs/lithic_evidence.jpg)

**What this shows:** The counts show the scale of the documented survey, while the typological illustrations explain why diagnostic handaxes and flakes support earlier and later Paleolithic presence. The survey evidence led to a recommendation to avoid development.

### AlUla Project SECURE | Protecting heritage without losing context

[Explore the full case study](project-secure/README.md) · [Public reporting audit](project-secure/outputs/audit.json)

Grounded in Fallon's 2024 construction monitoring of protective fencing and in the RCU and Chronicle public reports. A reproducible aggregate-data audit reconciles the 39 heritage assets and distinguishes reporting limitations from actual conservation outcomes, with an original visual HIA workflow.

![Project SECURE reporting audit](project-secure/figures/reporting-audit.png)

**What this shows:** The bars show how many of the program's 39 assets are represented by published category totals. Phase 2 has seven assets with unspecified categories; this is a reporting gap, not missing or damaged sites.

[Regional heritage corridor graphic](project-secure/heritage-context/README.md): four contextual public landmarks plus the verified 39-asset phase breakdown; not a roster or map of fenced sites.

### Chollas Creek | Where the Creek Meets the City

[Explore the case study](chollas-creek/README.md) · [Download native QGIS project](chollas-creek/Chollas_Creek_QGIS_Project.zip)

An urban environmental GIS study inspired by Fallon's 2026 construction monitoring experience near Federal Boulevard. Real USGS terrain, legacy NLCD imperviousness data, and public drainage geometry underpin three proximity zones and terrain transects. About 63% of the nearest zone is estimated to be impervious in the 2021 legacy product; differences from 2001 are small. Includes 11 validated editable layers and an A3 analytical atlas. Not a hydraulic model, project boundary or restoration outcome assessment.

![Chollas Creek analytical atlas](chollas-creek/Chollas_Creek_Atlas.png)

**What this shows:** The map compares land surface sealing in distance bands from the drainage axis. The nearest band is about 63% impervious, showing existing urban pressure rather than a measured restoration effect.

## Published archaeological data and QA

Three independent, AI-assisted public-data studies build directly on the methods used in Fallon's Saudi fieldwork, without attributing other teams' results to her.

- [**Animals through time — AlUla rock art**](alula-rock-art/README.md): 33 published motif categories, early/late proportions, and a documented four-count discrepancy.
- [**Western Nafud — archaeological record quality**](western-nafud-qa/README.md): 8,558 unique analyzed records from Oxford EAMENA's openly licensed dataset; duplicate quarantine, confidence classifications, and field completeness. No site coordinates republished.
- [**Bronze Age tomb chronology**](arabian-tomb-chronology/README.md): 51 published determinations (40 Bronze Age); calibrated date intervals and screening flag audit. Comparative research, not the Nabataean excavation at Al-Bad'a.
- [**Local Building Materials HIA — supplementary evidence audit**](alula-lithic-evidence/hia-audit/README.md): source-level Site 2 versus Site 3 summary, retaining discrepant counts rather than inventing a reconciliation.

## Regional landscape and terrain studies

### 01 | Lake Gilbert: A lost Great Basin landscape

[Explore the full case study](lake-gilbert/README.md) · [Interactive water-level explorer (download HTML)](lake-gilbert/index.html) · [Source metadata](lake-gilbert/source.json)

Inspired by two University of Utah excavation seasons in Grass Valley, Nevada (June–July 2018 and July 2019). A real USGS 3DEP elevation surface and literature-constrained water levels support connected paleolake modeling, 3D terrain, hypsometry, storage sensitivity and a regional cross-section. The modeled highstand is approximately 409 km²; the recessional scenario is 215 km². These are modern-terrain scenarios, not surveyed prehistoric shorelines.

![Lake Gilbert modeled water-level scenarios](lake-gilbert/outputs/lake_gilbert_maps.jpg)

**What this shows:** The two maps show modeled connected water extent for published shoreline elevation scenarios. A 26 m change corresponds to approximately 194 km² more modeled water surface.

### Grass Valley | Recovering a field season from its digital traces

[View the research poster (PDF)](grass-valley-fieldwork-metadata/Grass_Valley_Fieldwork_Metadata_Research_Poster.pdf)

An independent, AI-assisted pilot combining six archival field-photo records, two independently documented lodging date windows, and NOAA station observations. The poster examines activity types, timestamp inconsistencies and location-metadata completeness, without reproducing personal photographs or precise site locations. Independent research project, not an employment writing sample.

**What this shows:** The archival records document excavation, screening and scaled artifact photography. The lodging date windows corroborate both field seasons without implying continuous residence or days worked, while timestamp discrepancies demonstrate why incidental metadata cannot substitute for controlled field records.

### 02 | Mojave solar development: satellite change detection

[Open the notebook](04_mojave_sentinel2_change.ipynb) · [Data provenance](mojave_sentinel2_metadata.json)

Public Copernicus Sentinel-2 imagery of the Sanborn solar development near Mojave, California, connects directly to Fallon's construction monitoring experience. A same-season comparison from June 2024 to June 2026 applies reflectance scaling, a scene-quality mask and a near-infrared change threshold.

**Result:** 98.5% paired pixel validity; 5,767 pixels flagged at a near-infrared decrease threshold of 0.08. These are candidates for visual review, not a validated solar-panel footprint.

![Mojave Sentinel-2 true color images and NIR change map](mojave_sentinel2_change.png)

**What this shows:** The left and middle images show the same area on two dates. The final panel highlights pixels with a specified near-infrared decline; colored pixels are candidates for inspection, not a validated construction footprint.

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
