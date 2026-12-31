# Where the Creek Meets the City
## Chollas Creek | Urban restoration and environmental GIS

A public-data spatial study in the vicinity of the Federal Boulevard De-channelization and Restoration Project, San Diego. It explores the interface between an urban channel, valley topography and the built environment. This is an independent, AI-assisted learning portfolio demonstration for Fallon Akerson, inspired by archaeological construction monitoring experience. It is not an employer deliverable, official project boundary, flood model, or archaeological inventory.

![Analytical atlas](Chollas_Creek_Atlas.png)

**What this shows:** The map compares land surface sealing in distance bands from the drainage axis. The nearest band is about 63% impervious, showing existing urban pressure rather than a measured restoration effect.

### Research question
How does the physical setting of a mapped drainage corridor intersect with established urban development? Can a reproducible proximity analysis contextualize restoration without implying hydrological effects or surveying private resources?

The City of San Diego announced the $11 million project in June 2026. Its aims include creek restoration, habitat improvements, flood-risk reduction and public green space. The public drainage geometry used here is a study proxy near that project, not a surveyed alignment or construction limit.

### Data and methods
- USGS 3DEP dynamic bare-earth elevation service, export at ~4.75 m grid spacing, NAD83 / UTM zone 11N. Export spacing is not verified native lidar resolution; source acquisition epoch and site-specific vertical accuracy are not established.
- MRLC Legacy NLCD percent imperviousness for 2001 and 2021, exported in the same projected grid (~29.90 m). The 2021 legacy release uses the 2019 impervious layer; it is a historical baseline prior to the 2026 construction announcement, not a contemporary before/after assessment.
- OpenStreetMap roads and mapped drainage; selected ways 116426414, 116426427 and 116426419, intersected with a defined rectangular study extent, merged to 1,010.98 m. The culvert remains part of the mapped axis; it does not imply an open channel everywhere.
- Three mutually exclusive 0–100, 100–250 and 250–500 m Euclidean distance bands were constructed around the axis. Raster statistics used pixel centers inside each band, excluding invalid values in either year. Surface-equivalent hectares = sum(percent cover / 100 × projected cell area). This is an approximation from fractional raster data, not a site inventory.
- Three 500 m terrain transects at 20%, 50% and 80% of the principal west-to-east line, sampled every 5 m using nearest raster cell. Profile relief is the max minus minimum sampled elevation, not channel depth. No stormwater hydraulics, flood risk, wetland delineation or actual monitoring locations are inferred.

| Distance from drainage | Paired cells | Sampled area (ha) | 2001 | 2021* | Difference (percentage points) |
|---|---:|---:|---:|---:|---:|
| 0–100 m | 257 | 22.98 | 62.81% | 63.15% | +0.33 |
| 100–250 m | 524 | 46.86 | 59.25% | 59.52% | +0.27 |
| 250–500 m | 1,227 | 109.73 | 59.37% | 59.55% | +0.18 |

*2021 legacy release uses 2019 impervious coverage.

The nearest band is estimated at about 63% impervious surface, roughly 3.6 percentage points higher than the outer two bands. All three bands have small positive changes (<0.4 percentage points) across epochs, which should not be interpreted as statistically significant or evidence of a particular construction activity. The major finding is established urban sealing near the waterway, not a dramatic change through time.

![Elevation sections](Terrain_Transects.png)

**What this shows:** The three profiles show regional terrain relief varies by roughly 20–34 m; they are not measured water depths or a flood model.

Sampled cross-valley relief varies from about 20 to 34 m along these transects. This shows the surrounding terrain varies considerably even within a short study reach. Actual hydraulics depend on channel geometry, culverts, storm events, soils, drainage infrastructure, and design; those data are outside this study.

### Open in QGIS
Extract the ZIP into a single folder. Open `Chollas_Creek.qgz` in QGIS 3.40 or later. All 11 layers are local: six vector layers in the GeoPackage and five rasters. Use Project > Layouts > Chollas Creek | analytical atlas for the print layout. Enable the 2001 or difference raster to explore change; turn off the 2021 raster first. The PDF and PNG are ready to view without QGIS.

### Reproducibility
The package includes the source-derived OSM geometry, source rasters, provenance/checksums, the PyQGIS build script, profile plot script, and both CSV tables. Rebuild with `QT_QPA_PLATFORM=offscreen /usr/bin/python3 build_qgis.py` and `/usr/bin/python3 profiles.py` in an environment with QGIS, GDAL, NumPy and Matplotlib. Original OSM XML can be fetched from the recorded URL and filtered with `prepare.py` (requires pyproj). This is a live dataset; a future fetch may differ.

### Sources
- [City of San Diego June 2026 restoration announcement](https://www.sandiego.gov/sites/default/files/2026-06/2026-6-26-city-of-san-diego-breaks-ground-on-channel-restoration-project-in-city-heights.pdf)
- [City project description](https://www.sandiego.gov/parks-and-recreation/design-development/current-park-projects/active-general-development-plans/Federal-Blvd-pocket-park)
- [USGS 3DEP](https://www.usgs.gov/3d-elevation-program)
- [USGS NLCD 2021 product specification](https://www.usgs.gov/data/national-land-cover-database-nlcd-2021-products-ver-20-june-2026)
- [MRLC Urban Imperviousness](https://www.mrlc.gov/data/type/urban-imperviousness)
- © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. OSM-derived geometry in this package is distributed under ODbL; attribution applies to produced maps. USGS/MRLC public data are credited. Original analysis and presentation are separate from source rights.

No confidential archaeological records or personal location data were used.
