# Beneath the Souq | AlUla Old Town
### Archaeological monitoring in a living heritage street
**Fallon Akerson · GIS, archaeological documentation & cultural heritage**

![Public street chainage, terrain context, and digitized route lengths](outputs/old_town_street_atlas.jpg)

This independent, AI-assisted geospatial portfolio study is inspired by Fallon's archaeological monitoring in AlUla Old Town, Saudi Arabia: October 2022 trench documentation with scaled drawings and photogrammetry, followed by a separate 2023 assignment monitoring ground disturbance during utility renewal on Incense Road. Both are distinct from the 2024 Inclined Retaining Wall excavation. The [Royal Commission for AlUla 2023 annual report](https://www.rcu.gov.sa/getmedia/b721eea8-91ad-4649-b1f0-786750166797/RCU-Annual-Report-2023-EN-Public.pdf#page=21) (pp. 40–41) documents water and wastewater infrastructure along Incense Road; the report establishes the program scope, not individual field records.

The project context is documented by the Royal Commission for AlUla contractor's design lead in the [IMOTEP Architects Old Town project portfolio](https://imoteparchitects.com/projects/old-town/). The wider 2021–2023 program restored 19 traditional buildings and activated over 40 shops. The published site context describes about 900 mudbrick buildings across approximately 16 ha, and a ~700 m souq street and lane.

**Research question:** How can public spatial data support a transparent, organized archaeological documentation framework for heritage-street utility renewal, without disclosing actual trench or utility routes?

## The street as a record

[Interactive street atlas (download HTML and open locally)](index.html)

The analysis extracts one publicly mapped pedestrian route from OpenStreetMap, projects it to UTM zone 37N and computes cumulative chainage along its segments.

- **579 m** of mapped pedestrian path, 15 vertices.
- **569.50 m** straight endpoint distance; the mapped path is 1.016 times that distance.
- 14 digitized segments (median 34.85 m); these are OSM mapping segments, not survey transects or field sampling intervals.
- Generalized surface context from the 30 m Copernicus GLO-30 digital surface model: approximately 707–713 m along the sampled path.

**What this shows:** The map and profile provide broad surface context; the bar chart describes the digital route geometry. The selected unnamed pedestrian way (OSM way 330952068) is not verified as Incense Road, an official restoration boundary, or the actual utility alignment. The architect’s approximately 700 m project scope is a distinct published quantity, not a denominator for coverage.

[Public path profile](outputs/public_route_profile.csv)

## Archaeological relevance

Public chainage can organize a documentation workflow, but actual archaeological observations, trench geometry and stratigraphy require authorized field records. Supplemental illustrative bins and scenario files remain explicitly hypothetical and are not archaeological evidence.

## Reproducibility

The repository contains the public road geometry snapshot (a derived ODbL dataset) and a small projected DEM raster. The source geometry and raster can also be fetched again with internet access and GDAL installed.

```bash
python -m pip install -r requirements.txt
python analyze.py      # reproduce measured route and terrain outputs
python make_viewer.py   # rebuild standalone browser explorer
```

To regenerate source geometry from OpenStreetMap and the projected terrain raster, run `python fetch.py` then `python prepare.py` with GDAL Python bindings. Existing files are reused; remove source files only to deliberately refresh the snapshot. Preserve original files and provenance. Regenerated data may differ if the provider revises them. The included geometry is from the 31 December 2026 snapshot. The analysis verifies the actual raster SHA-256.

[Source provenance](source.json) · [Code](analyze.py) · [Quality checks](test_results.txt)

### Sources and attribution

- [IMOTEP Architects / AMSY: AlUla Old Town](https://imoteparchitects.com/projects/old-town/), published project scope and design/restoration details. No protected IMOTEP images, plans or model assets are reproduced here.
- [Chronicle Heritage AlUla World Archaeology Summit 2023](https://www.chronicleheritage.com/2023/10/18/unearthing-history-chronicle-heritages-participation-in-the-inaugural-alula-world-archaeology-summit-2023/), public context on the firm's involvement in the Old Town.
- © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), Open Database License (ODbL 1.0). The road geometry extracted for this analysis is made available under ODbL 1.0.
- Copernicus DEM GLO-30, public global product, digital surface model rather than bare-earth lidar. Data source and terms: [Copernicus DEM documentation](https://dataspace.copernicus.eu/data-collections/copernicus-contributing-missions/collections-description/COP-DEM). Contains Copernicus DEM data, processed by the author for this educational analysis.

**Disclosure:** This is an independent learning project, not an employer deliverable, as-built utility survey, archaeological report, or record of individual discoveries. No restricted archaeological locations, field photographs, infrastructure alignment data or non-public records are included. All hypothetical quantities are explicitly labeled.
