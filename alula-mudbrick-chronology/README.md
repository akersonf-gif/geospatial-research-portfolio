# Dating AlUla’s Mudbrick Architecture
### An archaeological science portfolio study · Fallon Akerson

![Illustrated AlUla mortar chronology poster: separate calibrated intervals for 11 organic samples across six building units, with photographs of Old Town and excavated masonry](figures/mudbrick-illustrated.jpg)

[Original chronological interval chart](outputs/mortar_chronology.jpg).

**What this shows:** Horizontal bands are separate published calibrated date intervals, not single construction dates. Gaps between bands indicate alternatives in the reported calibration.

**Research question:** How does the choice of charcoal or plant fiber affect the interpretation of published radiocarbon dates for AlUla’s historic buildings and excavated walls?

This independent, AI-assisted Python study reuses numerical data from a peer-reviewed 2024 AlUla Old Town radiocarbon paper. It connects Fallon’s experience monitoring utility trenches in the streets of Old Town, including Incense Street, and the separate inclined retaining wall project, to archaeological evidence and scientific documentation. Fallon did not survey or restore the mudbrick buildings or collect the samples analysed here. This is not an employer deliverable or a claim of original laboratory research.

[Explore the stand-alone interval dashboard (download HTML)](index.html) · [Published sample table adapted to CSV](data/samples.csv) · [Data lineage](source.json)

## Findings grounded in Table 3

| Observation | Result |
|---|---:|
| Organic samples | 11 |
| Building units represented | 6 |
| Listed calibrated 2σ intervals | 33 |
| Open-ended intervals | 6 |
| Charcoal / vegetable fiber (Table 3) | 8 / 3 |
| Northern standing-wall samples | 4 |
| Southern excavated wall / soil samples | 6 / 1 |

The published results contain multiple separated calendar intervals; six have the open-ended upper label “post-1950.” The analysis preserves these separate intervals and their original percentages. It does not replace them with one continuous age span or estimate a mean construction date.

![Original paired-material comparison](outputs/material_comparisons.jpg)

**What this shows:** Compare charcoal and fiber dates from paired contexts. Two northern pairs have no overlapping intervals, illustrating why older residual charcoal may complicate wall dating.

Two paired contexts illustrate a key interpretive problem. In U54 and U74 (northern standing-wall contexts), the charcoal and fiber samples **do not share any of their listed 2σ intervals**. In U687, charcoal and fiber from separate excavated southern walls have identical listed calibrated intervals; the later soil layer is retained as a separate sample. The overlap checks are descriptive only, not formal significance tests or probabilities that construction was simultaneous.

The original authors discuss whether recycled older charcoal could have become incorporated in a mortar. They place particular weight on fibers alongside archaeological stratigraphy and identify evidence of earlier structures beneath the standing settlement. The limited sample set does not establish a town-wide chronology independently. Short-lived material can still be residual or intrusive; sampled organic tissue dates its own carbon history and cannot automatically date when a wall was built or repaired.

## How the analysis works

1. Preserve Table 3 sample IDs, laboratory IDs, conventional BP values, uncertainty, material type, and separate calibrated intervals with their published probability masses.
2. Normalize only broad context and zone from the paper’s descriptions. The north and south labels are categories, not coordinates, measured distances, or spatial polygons. There are no reconstructed building geometries.
3. Parse each reported calendar interval into long-format records with start, numeric end (if present), published upper-end label, and probability percentage. A blank numeric end with the label “post-1950” remains a blank, not a fabricated date.
4. Check identifiers, interval order, valid values, probability sums, and material/zone counts. Test interval intersection for the two standing-wall pairs and the excavated wall pair. These checks interpret only the intervals published in the paper.
5. Create original timeline graphics and a standalone filterable SVG dashboard. A mark’s horizontal length represents a calendar span, not density or likelihood; all marks have equal thickness. The dashboard shows the printed percentage of each listed interval, rather than inventing a calibrated distribution. No additional calibration was performed.

This portfolio uses the paper’s reported IntCal20/BetaCal 4.20 results. The reported sums are 95.4% for ten samples and 95.5% for one sample due to rounding. The missing portion of the total distribution is not modeled. Conventional BP ages are kept separately and never directly plotted as CE years.

## Scientific and data-quality caveats

- The source’s running methods text states seven charcoal and four vegetable fibers; the published Table 3 labels eight charcoal and three fiber. This study takes the final table as the primary numeric source and discloses the discrepancy.
- The article’s narrative U386 wall orientation/conventional age assignments appear reversed relative to Table 3. The numeric table is preserved; no particular orientation, relative sequence or assignment is inferred from that conflict.
- For U670, the sample is kept as the final Table 3 ID MS_AU_40_CH07. The article uses inconsistent naming in some general summary prose.
- No hypothesis test, calibrated distribution reconstruction, Bayesian phase model, or claim about the exact date of construction is made. No results are extrapolated to unsampled buildings.
- The 2020–2021 professional laser documentation separately undertaken by Geokali is useful conservation context, not a raster made available to this project. Only their public case-study link is provided. No point clouds, images, maps or exact archaeological locations are copied.
- The source paper combines building archaeology, material characterization and AMS radiocarbon; its publication is the authority for field documentation, not this visualization.

## Reproduce

Requires Python 3.10+ and Matplotlib. All data used are bundled.

```bash
python -m pip install -r requirements.txt
python analysis.py
python make_viewer.py
python -m unittest discover -s tests -v
node test_viewer.js   # optional JS filter smoke test
```

- `data/samples.csv` – transcribed published Table 3 numerical records; normalized broad contexts.
- `outputs/calibrated_ranges.csv` – 33 interval records, including explicit open-ended bounds.
- `outputs/audit.json` – arithmetic QA and pair overlap checks.
- `outputs/mortar_chronology.jpg` and `outputs/material_comparisons.jpg` – original figures.
- `index.html` – offline interactive explorer with material, zone and context filters; keyboard-selectable sample detail.
- `analysis.py` and `make_viewer.py` – all code necessary to reproduce analysis, figures and viewer.

## Sources and reuse

1. Gilento, P., Pesce, G., Vernet, A., and Pesce, C. (2024). *Development of an Interdisciplinary Approach to the Radiocarbon Dating of Earth Mortars from Alula Old Town (Saudi Arabia). Integration of Building Archaeology, Mortar Analysis and Radiocarbon Dating.* Radiocarbon 66(3), 464–484. [DOI 10.1017/RDC.2024.59](https://doi.org/10.1017/RDC.2024.59); [published Table 3](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20241017031830103-0083:S0033822224000596:S0033822224000596_tab3.png?pub-status=live). Original article and source table licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The CSV and chart are adaptations. The illustrated poster incorporates permitted published photographic excerpts; see the credits below.
2. Geokali (2020–2021). [High-density 3D Modelling of AlUla’s Old Town](https://www.geokali.com/en/alula/). Independent survey context, linked only. Geokali retains rights to their documentation.
3. Ballesteros Carrion, R., Jones, M., Quartermaine, J., and Gayet, Y. *AlUla Old Town and Oasis: An Introduction to AlUla and the Old Town Survey and Conservation Project*, in Terra 2022 Proceedings, pp. 482–487. [DOI 10.2307/jj.32155379.69](https://doi.org/10.2307/jj.32155379.69). Background only.

### Published photographic evidence

The photographs are from the same 2024 Gilento, Pesce, Vernet & Pesce study as the numerical data. They illustrate the paper's original landscape and sampling contexts, not Fallon's own fieldwork. Cropped from the published PDF and resized; Figures 1 and 6 also incorporated into the new research poster. [Original publication and figure captions](https://doi.org/10.1017/RDC.2024.59), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

- [Old Town and oasis landscape (Fig. 1)](figures/mudbrick-old-town-study.jpg). Photo credit: Piero Gilento / Archaïos.
- [Mortar sampling (Fig. 4)](figures/mudbrick-mortar-sampling.jpg). Photo credits: Piero Gilento and Giovanni Pesce (Northumbria University).
- [Excavated masonry and sample contexts (Fig. 6)](figures/mudbrick-excavated-walls.jpg). Photo credit: Piero Gilento / Archaïos.

All analyses and visualizations here are independent learning demonstrations. No private employer records or architectural survey data were used.
