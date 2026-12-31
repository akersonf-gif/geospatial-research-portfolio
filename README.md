# Geospatial Analysis Portfolio
### Fallon Akerson | Archaeology · GIS · Remote Sensing · Python

Applied geospatial learning projects informed by field experience in archaeological survey, construction monitoring and digital documentation. These three reproducible notebooks and an additional satellite construction chronology use real public scientific datasets to practice quality assurance, remote sensing, spatial analysis and research communication.

> **About this portfolio:** The notebooks were developed with AI assistance as learning demonstrations and successfully executed in Python. They are not past employer deliverables, independent professional production code, or claims that Fallon performed these analyses during employment. No private employer records or precise archaeological site locations are included.

## Featured study | NEOM: The Line in Four Frames

[**Explore the full case study**](neom-the-line/README.md) · [Interactive image comparison (download HTML)](neom-the-line/index.html) · [Public data provenance](neom-the-line/source.json)

A six-year satellite construction chronology of the western coastal segment in Tabuk Province, Saudi Arabia, using actual December 2020, 2022, 2024 and 2026 Sentinel-2 imagery. Inspired by Fallon's field experience in the NEOM region, the study documents a visually traceable coastal cut and two rectangular compound envelopes, with annotated imagery, estimated dimensions, and reproducible Python analysis. This is an independent learning study, not an employer deliverable.

![NEOM four-date annotated timeline](neom-the-line/outputs/neom_timeline.jpg)

## Projects

### 01 | Mojave solar development: satellite change detection

[Open the notebook](04_mojave_sentinel2_change.ipynb) · [Data provenance](mojave_sentinel2_metadata.json)

Public Copernicus Sentinel-2 imagery of the Sanborn solar development near Mojave, California, connects directly to Fallon's construction monitoring experience. A same-season comparison from June 2024 to June 2026 applies reflectance scaling, a scene-quality mask and a near-infrared change threshold.

**Result:** 98.5% paired pixel validity; 5,767 pixels flagged at a near-infrared decrease threshold of 0.08. These are candidates for visual review, not a validated solar-panel footprint.

![Mojave Sentinel-2 true color images and NIR change map](mojave_sentinel2_change.png)

### 02 | Field survey data quality assurance

[Open the notebook](05_real_field_survey_qa.ipynb) · [Data provenance](wasap_qa_source.json)

Digital pedestrian survey records from the West Area of Samos Archaeological Project (WASAP), 2021–2024, provide a real archaeological dataset for range checks, relational joins, duplicate candidate screening and review-queue design. The original research was conducted by the WASAP team, not Fallon.

**Result:** 10,179 walkerline records assessed; 10,082 pass selected checks and 97 require review. Locations and personal fields are omitted, grouping IDs are pseudonymized, and no records are silently corrected or deleted.

![WASAP data QA review counts and visibility distribution](wasap_field_survey_qa.png)

### 03 | Southern California seismicity, 2019–2025

[Open the notebook](06_usgs_socal_seismicity.ipynb) · [Data provenance](usgs_socal_2019_2025_source.json)

Seven years of public USGS earthquake catalog records are validated and visualized by spatial grid, monthly trends and magnitude thresholds.

**Result:** 5,425 catalog events pass required checks; July 2019 contains 2,266 events in the selected regional window. The maximum reported magnitude is 7.1. The analysis describes historical catalog observations, not future hazard.

![USGS regional earthquake event map and monthly/annual counts](usgs_socal_seismicity.png)

## Reproduce the examples

Each notebook embeds its fixed data snapshot and source checksums; no account or API key is needed. Run it in Jupyter, Google Colab or another Python notebook environment.

```bash
python -m pip install -r requirements.txt
python run_checks.py
```

Generated charts, summary tables and review files go into an `outputs/` folder. Each notebook includes methodological limitations and an independent exercise.

## Source attribution and licensing

- **Sentinel-2:** Contains modified Copernicus Sentinel data (2024 and 2026), via the [Element 84 Earth Search catalog](https://earth-search.aws.element84.com/v1). [Sentinel data access and terms](https://sentinels.copernicus.eu/sentinel-data-access). Public project context: [Sanborn 2.0 environmental record](https://ceqanet.lci.ca.gov/2019060259/19).
- **WASAP:** Loy, Michael; Argyraki, Katerina; Christofilopoulou, Anastasia; Delli, Georgia; Evans, Matthew; Huy, Sabine; Katevaini, Alexandra; Mac Sweeney, Naoíse; Mokrisova, Jana; Regazzoni, Enrico; Vassiliou, Anastasia (2025). [Archaeological field survey data from the West Area of Samos Archaeological Project (WASAP), 2021–2024](https://doi.org/10.5281/zenodo.14929961). Zenodo. [Methods paper](https://doi.org/10.5334/joad.156). Original and adapted WASAP data, notebook 05, and its derived chart are licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The adaptation omits location and personal fields, pseudonymizes grouping IDs, shuffles rows and derives review indicators.
- **USGS:** [Earthquake Catalog FDSN API](https://earthquake.usgs.gov/fdsnws/event/1/); [Ridgecrest sequence context](https://www.usgs.gov/news/featured-story/five-years-after-ridgecrest-earthquake-sequence). Public catalog records may be revised over time; exact query and fixed snapshot provenance are saved.

[LinkedIn](https://www.linkedin.com/in/fallon-akerson-8a3155183/) · [Kaggle](https://www.kaggle.com/fallonakerson)
