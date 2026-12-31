# NEOM: The Line in Four Frames
### A satellite-based construction chronology | 2020–2026
**Fallon Akerson · GIS, remote sensing & cultural heritage**

![Four-date annotated satellite timeline](outputs/neom_timeline.jpg)

**What this shows:** Four satellite dates show the coastal landscape changing from a pre-announcement baseline to visible construction disturbances. They demonstrate observable change, not the completion status of the entire development.

A six-year, same-season satellite comparison of the western coastal segment of NEOM's planned linear city in Tabuk Province, Saudi Arabia. This independent, AI-assisted portfolio study uses genuine public Earth-observation data. It is informed by Fallon's archaeological field survey experience in the wider NEOM region in 2022, but is not a past employer deliverable or a claim that she worked on the construction features mapped here.

**Research question:** What physical changes are visible in a fixed coastal study window before The Line was announced, during early earthworks, and in the most recent available acquisition?

## At a glance

| Study scope | Observation |
|---|---|
| 162 km² | Fixed 18 × 9 km coastal window, not the entire NEOM development |
| 4 dates | December 2020, 2022, 2024 and 2026 |
| 99.30% | Of 405,000 aligned display-grid pixels fall into accepted Sentinel-2 scene classes (vegetation, bare ground, water) and pass the stated reflectance checks in every scene |
| ~3.5 km | Prominent coastal cut visually traceable in both 2024 and 2026 |
| ~70 ha | Combined approximate outer envelope of two rectangular compounds visible in 2024 and 2026 |

[**Interactive image comparison**](index.html) — download this self-contained HTML file and open it locally in a browser to select dates, swipe between images and switch between the full window and detail views.

## Evidence-based chronology

| Acquisition | Visible observations | What it does not establish |
|---|---|---|
| 21 Dec 2020 | Desert terrain, shoreline, lagoon and existing tracks/roads. The prominent later western excavation cut and two rectangular compounds are not discernible. | An absence of all development in NEOM. |
| 21 Dec 2022 | A conspicuous east–west band of linear ground disturbance, prominent dark excavation-like cuts and related access tracks. | Exact construction dates, depth or volume of earth removed. |
| 5 Dec 2024 | A more extensive visible coastal cut and two clear rectangular compounds to its south; bright disturbed surfaces and a road network are more evident. | The function, occupancy or contractor associated with the compounds. |
| 30 Dec 2026 | The cut and compounds remain visible in this latest acquisition. Differences in bright surfaces and internal compound appearance are observable. | Whether activity ceased, continued or was completed between image dates. |

The original public concept was announced in January 2021; the 2020 image is thus a pre-announcement baseline for The Line, not necessarily pre-NEOM. Compare **observed surface evidence**, not architectural renderings or a percentage of the proposed city completed.

## Reading the western cut

![Four-date western cut with annotated trace](outputs/neom_coastal_cut.jpg)

**What this shows:** The annotated trace shows a visible cut growing from about 2.9 km in 2022 to 3.5 km in 2024; a similarly traceable length remains in 2026. The image cannot measure its depth.

A manually interpreted centerline traces the prominent continuous coastal cut only. At the 20 m analysis/display scale:

- 2020: the later feature is not discernible.
- 2022: approximately **2.9 km** is visually traceable.
- 2024: approximately **3.5 km** is visually traceable.
- 2026: approximately **3.5 km** is visually traceable using the same approximate endpoints.

This is a conservative visible-length proxy for one selected segment. Endpoints are interpretive, and the equal later traces do not prove no changes occurred. No attempt is made to infer excavation depth, volume, building heights, construction schedule or total project progress.

[Length measurements](outputs/coastal_cut_length.csv)

## Identifying new rectangular land-use features

![Two compound envelopes on the 2024 and 2026 satellite images](outputs/neom_compounds.jpg)

**What this shows:** The outlines identify two new rectangular land-use envelopes, about 70 ha together, not total building area or verified compound functions.

Two geometrically distinct rectangular compounds become discernible between the sampled 2022 and 2024 dates; both are visible in 2026. Approximate manually traced outer envelopes are ~14 ha and ~56 ha, for ~70 ha combined. These polygons include open space, vegetation and roads inside the outline; they are **not** roof area or total land disturbance. The same coarse outline fits both later images, so no small year-to-year expansion is asserted. A one-display-pixel (20 m) boundary sensitivity gives approximately 9.5 ha combined; it is an illustrative perimeter sensitivity, not a statistical confidence interval.

[Compound measurements](outputs/compound_measurements.csv) · [Projected polygon coordinates](outputs/compound_outlines_utm36n.json)

## Method and reproducibility

1. Select four real Sentinel-2 Level-2A December acquisitions covering the same western coastal window using the Earth Search STAC catalog. The scenes come from Sentinel-2A, 2B and 2C; same-season selection reduces but does not eliminate viewing and illumination differences.
2. Crop their native 10 m red, green, blue and near-infrared bands to identical UTM zone 36N coordinates; average to a common 20 m grid. Use the native 20 m scene classification layer with nearest-neighbor sampling.
3. Apply the band-specific STAC reflectance scale and offset, retaining the 2020 scene's zero offset rather than incorrectly applying the later −0.1 offset. Use a fixed contrast stretch for every RGB display. Color shifts can still reflect different processing baselines, atmosphere and illumination rather than physical change.
4. For the quality statistic, accept only Sentinel-2 scene-classification codes 4 (vegetation), 5 (non-vegetated), and 6 (water); exclude nodata and values outside the stated reflectance range. RGB panels show all observed pixels for context. The 99.30% figure is a mask-acceptance rate, not a measured mapping accuracy or independent validation of pixels. Do not equate a spectral change threshold with construction.
5. Compare visually continuous geometric features using the public imagery; calculate line lengths and polygon areas in projected coordinates. Cross-check the later imagery against the same boundaries and report approximate precision and interpretation limits.

The outputs are derived from **real** satellite data. The analysis has been executed successfully. Run it again from this directory (requires internet access for the initial downloads, GDAL Python bindings, NumPy, Pillow and Matplotlib):

```bash
# Install GDAL Python bindings compatible with your system GDAL first.
python -m pip install -r requirements.txt
python fetch.py
python analyze.py
python make_viewer.py
node test_viewer.js  # optional UI logic test; requires Node.js
```

The four live STAC metadata records were checked on 31 December 2026, and all 20 locally cached crop SHA-256 hashes matched the recorded hashes. The published figures and measurements reproduced from those crops. The 2024 and 2026 scenes contain distinct raster values.

See [source metadata](source.json), [quality summary](outputs/quality_summary.csv), [fetch script](fetch.py), and [analysis script](analyze.py). The source metadata records acquisition timestamps, band URLs, reflectance scaling, crop hashes, and the fixed projected study window. A typical run retrieves only the necessary raster windows via cloud-optimized GeoTIFF range requests. The raw source imagery can be re-fetched; the figures and CSVs are included for immediate review.

### Acquisition catalog

| Date UTC | STAC item |
|---|---|
| 2020-12-21 | [S2A_36RXS_20201221_0_L2A](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_36RXS_20201221_0_L2A) |
| 2022-12-21 | [S2A_36RXS_20221221_0_L2A](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_36RXS_20221221_0_L2A) |
| 2024-12-05 | [S2B_36RXS_20241205_0_L2A](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_36RXS_20241205_0_L2A) |
| 2026-12-30 | [S2C_36RXS_20261230_0_L2A](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2C_36RXS_20261230_0_L2A) |

## Sources and limitations

- [Official NEOM description of The Line](https://www.neom.com/en-us/regions/theline), general project context.
- [Sentinel Vision: The Line, December 2020–2022](https://www.sentinelvision.eu/gallery/html/f4ca6b15d75648d397c308e8914de77a), independent historical imagery context.
- [Airbus satellite progress overview](https://space-solutions.airbus.com/resources/news/various/progress-update-on-neom-saudi-arabia-s-futuristic-city/), independent commercial imagery context. No Airbus imagery is redistributed.
- [Copernicus Sentinel-2 data](https://dataspace.copernicus.eu/data-collections/copernicus-sentinel-missions/sentinel-2) and [Earth Search scale/offset documentation](https://github.com/Element84/earth-search/blob/main/docs/collections/sentinel-2-l2a.md).
- Contains modified Copernicus Sentinel data (2020, 2022, 2024, 2026), via Element 84 Earth Search. No private employer data, restricted archaeological locations, or field documentation is used.

This study is an illustrative visual interpretation of a limited public AOI. Remote sensing alone cannot establish causation, authorization, construction activity or archaeological impacts. Higher-resolution imagery and ground verification would be necessary for detailed feature classification and validation.

