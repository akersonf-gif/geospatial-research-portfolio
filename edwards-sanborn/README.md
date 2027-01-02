# Before the Panels | Bissell Basin Archaeology
## Archaeology at the edge of renewable energy

**Research question:** How did archaeological assessment and mitigation shape the Edwards Sanborn solar development?

![Bissell Basin archaeology: regional USGS relief, land-use comparisons and published archaeological treatment counts](Before_the_Panels.jpg)

**What this shows:** The relief-shaded terrain panel shows broad desert topography with a legend for elevations before shading. Bar lengths compare 6,000 acres evaluated, 4,000 acres considered for leasing and 2,519 acres ultimately included; the second plot distinguishes the reported 253 sites from the 157 where archaeological data recovery took place. No archaeological site locations are plotted. Data recovery is not a count of sites destroyed. The earlier regional terrain figure remains available as `Bissell_Basin_Archaeology.jpg`; the original analysis figure remains available as `Desert_Archives_Atlas.jpg`.

Independent public-data GIS and Python study inspired by Fallon's Phase III data recovery work for Statistical Research, Inc. at Edwards AFB (2022). This is not an original employer GIS project or a map of archaeological features. No site coordinates, project-level boundaries, excavation locations, or cultural resource predictions are shared.

### What the public record reveals

The U.S. Department of Defense's 2023 report documents a Section 106 program in the Bissell Basin Archaeological District. Archaeological investigation added 102 sites to the reported 151 eligible or contributing prehistoric sites, reaching 253 reported sites; 157 underwent data recovery. The treatment plan specifically excluded 14 sites from recovery. It also describes other historic and ineligible resources: these are different categories, not additive to the 253 count. The recovery fraction is 157/253 = 62.1%, not a destruction rate, and the 14 exclusions are not a complete accounting of preserved sites.

The land evaluated (6,000 acres), considered suitable for leasing (4,000 acres) and reported actual area (2,519 acres) come from the same government report. They describe land decisions; they are not evidence that archaeology alone caused the reduction. Consultation with the Tejon Indian Tribe, Yuhaaviatam of San Manuel Nation, the Air Force and preservation agencies informed mitigation.

SRI's 2025 outreach StoryMap documents the larger regional context: ancient lakes, mobility, obsidian and shell exchange, archaeological site types, hearths and other features. These are regional interpretive topics, not a quantified assemblage from Fallon's excavation. See the original StoryMap for photographs, maps and its cultural context. The public source was developed with tribal collaborators; the independent portfolio does not reproduce its images or detailed heritage layers.

### GIS method

- Actual USGS 3DEP elevation for a broad Antelope Valley rectangle, exported into NAD83 / UTM 11N (EPSG:26911), ~113.46 m grid; no sensitive site coordinates.
- GDAL hillshade and slope derivatives; QGIS project with three raster layers and a nonspatial table of published aggregate counts.
- Python validates source raster shape, finite elevation, duplicate metric identifiers and count/area relationships, then reads the source CSV to generate plotted values and derived percentages. Regional terrain is deliberately separated from archaeological counts; no spatial join or predictive analysis is possible with the public aggregate statistics.

Download and extract the QGIS package. Open `Desert_Archives.qgz` in QGIS. The project uses relative paths. Toggle elevation, relief and slope in the layer panel; the published counts are nonspatial. To reproduce with QGIS Python and GDAL installed, run `QT_QPA_PLATFORM=offscreen /usr/bin/python3 build_atlas.py` in the extracted folder. Matplotlib and NumPy are also needed.

### Sources
- [DoD Cultural Resources Update, Summer 2023, pp 2–3](https://www.fedcenter.gov/admin/itemattachment.cfm?attachmentid=1247#page=2), including a field excavation photograph on p. 3.
- [Statistical Research Inc., Edwards Story Map (2025)](https://storymaps.arcgis.com/stories/9d15b2b616f049e0b3eddcf96ee7d9e3)
- [SRI public outreach description, 2025](https://suntimesnews.com/wp-content/uploads/2025/11/SG-Agenda-Packet_3.pdf#page=5).
- [USGS 3DEP National Map](https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer). Full retrieval URL and grid provenance in source.json.

Independent, AI-assisted learning project; not an employer deliverable. All published counts are credited to the project team, not personal discoveries.
