# Beneath the Souq | AlUla Old Town
### Archaeological monitoring in a living heritage street
**Fallon Akerson · GIS, archaeological documentation & cultural heritage**

![Public street chainage, terrain context, and illustrative monitoring effort scenarios](outputs/old_town_street_atlas.jpg)

**What this shows:** The public pedestrian-route map and elevation profile place heritage street monitoring in context; the workload bars use hypothetical widths. None of the shown scenarios is a surveyed trench.

This independent, AI-assisted geospatial portfolio study is inspired by Fallon's 2023 archaeological monitoring assignment during utility renewal in AlUla Old Town, Saudi Arabia. Her fieldwork involved observing ground disturbance and documenting trench features using scaled drawings and photogrammetry. It is separate from the 2024 Inclined Retaining Wall excavation.

The project context is documented by the Royal Commission for AlUla contractor's design lead in the [IMOTEP Architects Old Town project portfolio](https://imoteparchitects.com/projects/old-town/). The wider 2021–2023 program restored 19 traditional buildings and activated over 40 shops. The published site context describes about 900 mudbrick buildings across approximately 16 ha, and a ~700 m souq street and lane.

**Research question:** How can public spatial data support a transparent, organized archaeological documentation framework for heritage-street utility renewal, without disclosing actual trench or utility routes?

## Editable QGIS map

[Download the native QGIS project ZIP](AlUla_Old_Town_QGIS_Project.zip). It contains a portable .qgz project, GeoPackage, terrain and hillshade rasters, original print layout, PDF/PNG map, build script and instructions. The project was opened from a separate directory in QGIS 3.40.6; all six layers and the print layout were verified. Extract the entire archive before opening.

## The street as a record

[Interactive street atlas (download HTML and open locally)](index.html)

The analysis extracts one publicly mapped pedestrian route from OpenStreetMap, projects it to UTM zone 37N and computes cumulative chainage along its segments.

- **579 m** of mapped pedestrian path, 15 vertices.
- **Six** illustrative 100 m documentation bins (last bin shorter).
- Generalized surface context from the 30 m Copernicus GLO-30 digital surface model: approximately 707–713 m along the sampled path.
- Hypothetical plan areas of approximately 289, 579, 868 and 1,157 m² for four assumed widths from 0.5–2.0 m. These are illustrative documentation-scope scenarios, not surveyed trench dimensions or estimates of actual excavated material.

The selected path is a public map feature, not the official restoration boundary or actual route of the utility infrastructure. Its length is not a completion or coverage percentage of the architect's stated ~700 m program; portions of the scope may be differently mapped or absent from the public dataset.

[Public path profile](outputs/public_route_profile.csv) · [Illustrative record bins](outputs/route_documentation_bins.csv) · [Scenario areas](outputs/illustrative_monitoring_effort.csv)

## Conservation above, archaeology below

![Original conceptual cross section](outputs/conceptual_monitoring_section.jpg)

**What this shows:** The drawing illustrates how a modern street, standing architecture and subsurface evidence can intersect. It is a conceptual cross-section, not an actual excavation section.

A public street forms an interface between standing earthen architecture, modern infrastructure and subsurface archaeological contexts. The original diagram illustrates the relationship at a conceptual level. It does not assert that a particular deposit was encountered, assign stratigraphic units, identify pipe positions or provide engineering dimensions.

The analytical design separates three evidence types:

| Layer | What it represents | What it does not represent |
|---|---|---|
| Public vector geometry | A mapped pedestrian route and surrounding road context | Verified construction boundary or pipe route |
| Public 30 m surface model | Broad regional surface context | Precise pavement grade, trench depth or subsurface terrain |
| Illustration and area scenarios | A transparent mock documentation framework | Actual work quantities, field forms, discovered remains or observed monitoring outcomes |

The practical concept is to index records by chainage and keep field observations, photographic documentation and interpretation linked to a consistent spatial reference. This is a portfolio demonstration; real archaeological records would require authorized field data, survey geometry and qualified professional review.

## Reproducibility

The repository contains the public road geometry snapshot (a derived ODbL dataset) and a small projected DEM raster. The source geometry and raster can also be fetched again with internet access and GDAL installed.

```bash
python -m pip install -r requirements.txt
python analyze.py      # reproduce measured public path and illustrative outputs
python make_viewer.py   # rebuild standalone browser explorer
```

To regenerate source geometry from OpenStreetMap and the projected terrain raster, run `python fetch.py` then `python prepare.py` with GDAL Python bindings. Regenerated data may differ if the provider revises them. The included geometry is from the 31 December 2026 snapshot. The analysis verifies the actual raster SHA-256.

[Source provenance](source.json) · [Code](analyze.py) · [Quality checks](test_results.txt)

### Sources and attribution

- [IMOTEP Architects / AMSY: AlUla Old Town](https://imoteparchitects.com/projects/old-town/), published project scope and design/restoration details. No protected IMOTEP images, plans or model assets are reproduced here.
- [Chronicle Heritage AlUla World Archaeology Summit 2023](https://www.chronicleheritage.com/2023/10/18/unearthing-history-chronicle-heritages-participation-in-the-inaugural-alula-world-archaeology-summit-2023/), public context on the firm's involvement in the Old Town.
- © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), Open Database License (ODbL 1.0). The road geometry extracted for this analysis is made available under ODbL 1.0.
- Copernicus DEM GLO-30, public global product, digital surface model rather than bare-earth lidar. Data source and terms: [Copernicus DEM documentation](https://dataspace.copernicus.eu/data-collections/copernicus-contributing-missions/collections-description/COP-DEM). Contains Copernicus DEM data, processed by the author for this educational analysis.

**Disclosure:** This is an independent learning project, not an employer deliverable, as-built utility survey, archaeological report, or record of individual discoveries. No restricted archaeological locations, field photographs, infrastructure alignment data or non-public records are included. All hypothetical quantities are explicitly labeled.
