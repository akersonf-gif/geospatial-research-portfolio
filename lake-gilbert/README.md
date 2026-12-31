# Lake Gilbert | A lost Great Basin landscape
### Reconstructing a late-glacial lake from modern elevation data
**Fallon Akerson · Applied GIS, geoarchaeology & Python**

![Regional paleolake scenario maps](outputs/lake_gilbert_maps.jpg)

**What this shows:** The two maps show modeled connected water extent for published shoreline elevation scenarios. A 26 m change corresponds to approximately 194 km² more modeled water surface.

Grass Valley, Nevada, was once occupied by pluvial Lake Gilbert. Today, the basin floor is a remnant playa surrounded by mountain ranges. This independent, AI-assisted portfolio study connects to Fallon's two University of Utah excavation seasons in Grass Valley (June–July 2018 and July 2019), where the research team investigated ancient lakeshore environments and early human adaptation.

**Research question:** What would the former lake's extent and volume look like at two approximate water levels published in the scientific literature, if projected onto present-day terrain?

The maps are **scenario reconstructions**, not verified prehistoric shorelines or models of archaeological site locations. They use genuine modern USGS elevation data and do not incorporate confidential field records.

[**Interactive lake-level explorer**](index.html) — download the HTML and open it locally in a browser; move the water level from 1,714 to 1,752 m, view the changing connected lake area, and inspect the corresponding volume and maximum modeled depth.

![Oblique perspective of modeled highstand](outputs/lake_gilbert_3d.jpg)

**What this shows:** The oblique model helps visualize the broad shallow basin and surrounding relief. It uses modern elevation data with vertical exaggeration, not a prehistoric photograph.

## Key findings

| Literature-constrained scenario | Connected water area | Modeled volume | Maximum modeled depth |
|---|---:|---:|---:|
| 1,724 m (recessional shoreline) | ~215 km² | ~1.49 km³ | ~11 m |
| 1,750 m (late-glacial highstand) | ~409 km² | ~9.96 km³ | ~37 m |

On the modern DEM, a 26 m difference in water level corresponds to approximately **194 km² more connected water surface** at the highstand, a roughly 90% increase relative to the lower scenario. The modeled storage is about 6.7 times larger. This illustrates how a shallow, broad closed basin can change dramatically even when the vertical water-level difference is modest.

An independent 1986 landform/vegetation study reports mapping approximately 400 km² of salt-desert terrain below the maximum Lake Gilbert level. The 409 km² simulated highstand is of similar order of magnitude; the figures measure different things and this resemblance is **not** independent validation of the exact modeled boundary.

## Water-level sensitivity

![Hypsometry, storage and cross section](outputs/lake_gilbert_hypsometry.jpg)

**What this shows:** The curves show how area and volume respond to water-level changes; the cross-section illustrates basin shape. Sensitivity ranges are scenarios, not certainty about actual paleolake levels.

The model calculates connected area and volume across 39 one-meter water levels, rather than assuming the nominal literature elevations are exact. The 1,724 m scenario spans roughly 189–238 km² if the water level changes by ±2 m. The 1,750 m scenario spans roughly 399–419 km² under the same illustrative perturbation. These are **sensitivity ranges, not statistical confidence intervals**; they do not account for all paleotopographic, dating, or geologic uncertainties.

[Download complete area and volume table](outputs/lake_hypsometry.csv)

## Why it matters for geoarchaeology

- A changing shoreline transforms a region's broad resource landscape. Published paleoecological research documents shifts in vegetation and hydrology during the terminal Pleistocene and early Holocene.
- Modeling connected water extent provides a quantitative landscape-scale context for interpreting regional environmental change.
- This study does not infer where people lived or identify likely archaeological sites. No site coordinates, artifact locations or unpublished field data are shown.

The research history is independently documented in the [University of Utah's overview of Grass Valley investigations](https://csbs.utah.edu/news/codding-nevada.php).

## Methods and quality controls

1. Retrieve a 3DEP bare-earth elevation raster via the National Map dynamic ImageServer, covering a larger regional rectangle around Grass Valley. The export is 1,900 × 3,150 cells (5,985,000 cells) on a 30.013 m grid, NAD83 / UTM zone 11N (EPSG:26911). USGS CONUS DEM elevations are usually referenced to NAVD88. The specific source mosaic resolution/lineage can vary; the 30 m figure is the output sampling grid, not a claim of native lidar resolution.
2. Treat published lake-level elevations as approximate modern-equivalent thresholds; no exact transformation between historical vertical datums is asserted.
3. Use a seed at a modern valley-floor low point and four-neighbor connected-component labeling on terrain below each threshold. This excludes disconnected neighboring lowlands, unlike a simple threshold across the whole DEM.
4. For each connected raster pixel calculate horizontal area from its projected cell size. Sum positive water level minus DEM elevation times cell area to obtain scenario volume. Generate maximum and mean depth.
5. Validate the source SHA-256, grid dimensions, finite elevation, monotonically non-decreasing connected area, and confirm no modeled lake reaches the edge of the raster at any modeled level.
6. Produce hillshade, depth-colored map overlays, a cross-section, area/volume curves, and a vertically exaggerated oblique terrain model. The lightweight HTML viewer displays downsampled water masks; all reported statistics use the full analysis grid.

The model does not correct for millennia of lakebed sedimentation, erosion, faulting, uplift, modern road embankments or other landscape modification. It does not simulate hydrologic forcing, evaporation, spillover history, or dates. Actual bathymetry and exact paleo-shoreline elevations require independent geological field observations. The terrain visualization is a scientific scenario, not a reconstructed photograph.

## Reproducible Python

Install dependencies and run from this folder:

```bash
python -m pip install -r requirements.txt
python source.py         # download exact source DEM; check SHA-256
python analyze.py        # connected masks, figures, CSV and QA
python make_viewer.py    # standalone interactive HTML
node test_viewer.js      # optional interaction logic smoke test
```

[Source provenance and exact export URL](source.json) · [Python analysis](analyze.py) · [Test output](test_results.txt)

The USGS dynamic service can change over time. The downloader checks the actual original raster's SHA-256; if a later response differs it stops instead of silently substituting a revised elevation surface. Source data are public-domain USGS data; the data, derived plots and analysis are not USGS-endorsed.

## Scientific references

- Elston, Codding, Young & Zeanah (2025), [A New Open-Air Paleoindian Site in the Central Great Basin of North America](https://doi.org/10.1080/20555563.2025.2553469). Grass Valley excavation research connected to the wider project; Fallon is not an author and exact locus participation is not established.
- Allgaier, Kuypers & Akerson (2018), [A Preliminary Analysis of a Discrete Biface Manufacture and Lithic Reduction Locus](https://greatbasinanthropologicalassociation.org/wp-content/uploads/2018/10/GBAC_2018_FINAL_PROGRAM.pdf#page=33), conference poster abstract. Fallon is credited as coauthor. The wider program included survey; her own fieldwork was excavation.

- Brugger & Rhode (2020), *Impact of Pleistocene–Holocene climate shifts on vegetation and fire dynamics and its implications for Prearchaic humans in the central Great Basin, USA*, [Journal of Quaternary Science](https://doi.org/10.1002/jqs.3248); [author manuscript](https://edoc.unibas.ch/95070/1/20230626173658_6499b09a7528a.pdf). Study-area section reports ~1,750 m late-glacial and ~1,724 m recessional shorelines.
- [USGS Bulletin 1175, Geology of the Cortez Quadrangle](https://pubs.usgs.gov/bul/1175/report.pdf), p. 88. Reports the highest recognizable Grass Valley shoreline near 5,730–5,740 feet, approximately 1,746–1,750 m.
- Young et al. (1986), [Dynamic landforms and plant communities in a pluvial lake basin](https://scholarsarchive.byu.edu/gbn/vol46/iss1/1/).
- [USGS 3DEP dynamic elevation service](https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer) · [USGS elevation datum guidance](https://www.usgs.gov/faqs/what-projection-horizontal-datum-vertical-datum-and-resolution-a-usgs-digital-elevation-model).

**Portfolio disclosure:** This project was developed with AI assistance as an independent learning demonstration, informed by field experience. It is not an original University of Utah analysis, an employer deliverable, a peer-reviewed paleolake reconstruction, or evidence that Fallon performed this modeling during employment.
