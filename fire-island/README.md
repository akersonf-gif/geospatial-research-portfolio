# Fire Island | The Life of a Breach
### A LiDAR-based coastal geomorphology study · 2010–2022
**Fallon Akerson · GIS, remote sensing & cultural heritage**

![Annotated LiDAR timeline and fixed-footprint elevation threshold maps](outputs/fire_island_timeline.jpg)

This independent, AI-assisted portfolio study was inspired by Fallon's archaeological crew-lead fieldwork on Fire Island in January 2023. It uses entirely separate public-domain airborne LiDAR-derived elevation data. It is not an employer deliverable or a record of her excavation activities. No archaeology-site coordinates or sensitive cultural-resource records are included.

**Question:** How did the publicly documented Old Inlet area change before Hurricane Sandy, while the Wilderness Breach was open, and as it approached natural closure?

[Open interactive comparison (download HTML and open locally)](index.html) · [Data provenance](source.json) · [Analysis script](analyze.py)

## Headline results

The analysis uses an identical **2.4 × 1.6 km** study window with nominal 1 m source LiDAR-derived bare-earth/topobathy rasters resampled to a 2 m projected grid. The full rectangle covers 3.84 km², but only **1.057 km² (264,306 cells)** is measured by all three datasets. All cross-date area metrics use this shared footprint so differing offshore coverage cannot be mistaken for land change.

| Survey | Physical context | Common area ≥ +0.50 m NAVD88 |
|---|---|---:|
| Aug 19–27, 2010 | Pre-Sandy, intact barrier strand | 79.04 ha |
| Sep 26, 2013 | Open tidal inlet following Sandy | 71.49 ha |
| Nov 6–9, 2022 | Near late-2022 natural closure | 76.51 ha |

The fixed-footprint area at or above +0.50 m decreased **7.56 ha** from 2010 to 2013, then increased **5.02 ha** by 2022. At that elevation threshold it remained 2.53 ha smaller than in 2010. These values are elevation-defined areas, not legal shoreline boundaries or island-wide land-loss estimates.

The publicly documented Old Inlet is the focus. Hurricane Sandy opened the breach in October 2012. USGS independently documents natural closure in late 2022: [Fisher, 2025, USGS Open-File Report 2025–1020](https://pubs.usgs.gov/publication/ofr20251020). The November 2022 DEM is a near-closure snapshot, not proof of the precise time at which tidal exchange ended.

## Elevation difference and transects

![Difference maps and measured terrain profiles](outputs/fire_island_change.jpg)

On map areas where both dates are ≥ +0.50 m NAVD88 and all three dates have data, a ±0.50 m screen gives:

| Interval | Ground lowered >0.50 m | Ground raised >0.50 m | Integrated lowering (m³) | Integrated raising (m³) |
|---|---:|---:|---:|---:|
| 2010–2013 | 13.06 ha | 3.93 ha | −129,031 | +26,483 |
| 2013–2022 | 3.26 ha | 14.36 ha | −39,340 | +158,237 |
| 2010–2022 | 18.65 ha | 13.95 ha | −229,465 | +135,020 |

Volumes are numerical integrals of **observed elevation change** only in screened, persistently above-threshold cells; they are not a complete sediment budget. The two later intervals and their common-area masks should not be added together. The volume results omit cells that transitioned below or above the elevation threshold, and any unknown or unmeasured areas.

The three profiles are fixed northward lines through and alongside Old Inlet. Each sample is the median of up to five 2 m cells across a 10 m swath, requiring at least three valid values. The middle profile shows an obvious drop in elevation associated with the 2013 breach and a raised strand by 2022. The eastern profile is comparatively intact. Northward is approximately cross-shore, not perfectly shore-normal. Profiles are a visual check, not a comprehensive shoreline transect system.

[Change measurements](outputs/change_sensitivity.csv) · [All profiles](outputs/profiles.csv)

## Terrain in perspective

![3D elevation views of the three survey dates](outputs/fire_island_3d.jpg)

The 3D views sample the analysis grid at 8 m for rendering, with identical viewing geometry, vertical range and colors. Relief is exaggerated approximately 28× to reveal dune and inlet morphology; values remain actual metres NAVD88. Negative elevations represent surfaces below NAVD88 zero where measured, not a tide level. Unmeasured water or terrain remains empty.

## Sensitivity and uncertainty

![Cutoff and change-threshold sensitivity plots](outputs/fire_island_metrics.jpg)

The threshold curves compare a range of cutoffs on the same footprint, and the change table provides screens at ±0.30, 0.50, 0.75 and 1.00 m. The ±0.50 m threshold is a pragmatic screening choice, not a validated minimum level of detection. The provider's metadata describes 2010 topographic vertical accuracy better than ±0.20 m at one sigma and 2013 ±0.15 m at two sigma. Differences in sensors, gridding, geoid model (GEOID03, GEOID12A and GEOID18), survey season, water conditions and horizontal registration still matter, especially around steep dunes and the inlet. No independent stable control points were available to quantify systematic inter-survey vertical bias.

[Elevation threshold sensitivity](outputs/elevation_area.csv) · [Complete change thresholds](outputs/change_sensitivity.csv)

## Workflow

1. Retrieve NOAA Digital Coast STAC collections and select intersecting source Cloud Optimized GeoTIFF tiles for the published natural-feature study window. Record exact acquisition dates, asset URLs, horizontal CRS and SHA-256 hashes of aligned rasters.
2. Warp from each source horizontal CRS to NAD83 / UTM zone 18N (EPSG:26918), a common metre-based grid. The source heights are already NAVD88 metres, so the workflow explicitly disables vertical datum transformations. It does not reconcile differences between original geoid models.
3. Resample with bilinear interpolation to 2 m pixels. Preserve no-data values and use an all-three-date validity mask. Negative elevations are retained where measured.
4. Calculate the area above a fixed elevation threshold, map the measured elevation difference, integrate screened raising/lowering and extract common-profile geometry. No missing values are infilled; no values are simulated.
5. Generate original figures, a self-contained HTML comparison explorer, CSV measurements and a JSON summary.

Run in Python with GDAL command-line tools installed and internet access. All raw rasters can be obtained through their source URLs; the repository contains code, metadata and derived outputs rather than the full NOAA datasets.

```bash
python -m pip install -r requirements.txt
python fetch.py
python analyze.py
python make_viewer.py
```

[Validation results](test_results.txt) · [Machine-readable summary](outputs/metrics.json)

## Data citation and limitations

- USACE / JALBTCX, **2010 USACE NCMP Topobathy Lidar DEM: New York**, NOAA Digital Coast item 66263. [Metadata](https://www.fisheries.noaa.gov/inport/item/66263). August 2010, 1 m source grid, geographic NAD83 (EPSG:4269), elevations NAVD88 / GEOID03.
- USACE / JALBTCX, **2013 USACE NCMP Topobathy Lidar DEM: Long Island, NY**, NOAA Digital Coast item 65565. [Metadata](https://www.fisheries.noaa.gov/inport/item/65565). September 26, 2013, 1 m source grid, geographic NAD83(2011) (EPSG:6318), heights NAVD88 / GEOID12A.
- USACE / USGS, **2022 USACE USGS Topobathy Lidar DEM: East Coast (NY, NJ)**, NOAA Digital Coast item 70179. [Metadata](https://www.fisheries.noaa.gov/inport/item/70179). November 6–9, 2022, 1 m source grid, NAD83(2011) / UTM zone 18N (EPSG:6347), heights NAVD88 / GEOID18.
- [NOAA Coastal LiDAR Data Open Data Registry](https://registry.opendata.aws/noaa-coastal-lidar/): public NOAA-hosted raster archive; original source agencies credited above.
- Fisher, G.B., 2025, [Using high-resolution geospatial imagery and data to document the evolution of the Wilderness Breach](https://pubs.usgs.gov/publication/ofr20251020), USGS Open-File Report 2025–1020.
- [National Park Service Breach Management Plan](https://www.nps.gov/fiis/learn/management/breach-management-plan.htm): public environmental and management context.

This retrospective educational analysis documents terrain changes between surveys. It cannot isolate the effect of one storm from other intervening storms, seasonal beach dynamics and natural or managed sediment movement. It is not a calibrated engineering hazard model, hydrodynamic simulation, or cultural-resource inventory. For decisions about flood protection, cultural heritage or restoration, field verification and authoritative site-specific assessment remain essential.
