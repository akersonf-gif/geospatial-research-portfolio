# The Stone Signature
### Great Salt Lake Desert lithic geochemistry: from field survey to published data

An independent portfolio study associated with Fallon Akerson's archaeological field survey experience on the Utah Test and Training Range. Fallon confirms working with the authors and the dry lakebed setting. The 2025 article cites the 2023 archaeological report U-21-FF-0877 for a 5,023-acre survey. This contextual association does not establish that Fallon authored the report, collected every object, conducted XRF testing, or performed the geochemical analysis. Published findings are attributed to the study authors.

## Research question

What can published aggregate XRF values tell us about distinguishing fine-grained volcanic (FGV) lithic sources, and how did reported material composition vary by selected tool class? The Great Salt Lake Desert's former lake and wetland landscape provides the archaeological setting.

## Results

- Seven published geological source groups represent 203 analyzed specimens. Table 1 supplies means and ± spread values of six elemental concentrations (ppm). The authors do not explicitly define the ± statistic in Table 1; we treat it as SD for exploratory screening only; no raw measurements are available here.
- Conditional on the reported ± values being SD, using the six-element root-mean-square (RMS) standardized mean gap described below, Currie Hills and Flat Hills E are the closest pair (0.89). Zr (1.76 pooled SD) and Sr (1.21) separate their means more than Fe, Rb, Y, or Nb in this descriptive comparison. This reinforces the authors' published discussion of possible confusion and the utility of Sr and Zr, without reproducing their covariance-based plots.
- The 2023 survey's 74 formed flake tools include 51 FGV (68.9%) and 8 obsidian (10.8%); 15 have unspecified material in the published summary. The 12 crescents include 5 obsidian (41.7%) and no FGV; seven have unspecified material. Among nine Haskett points, seven (77.8%) are obsidian, one FGV, and one cryptocrystalline silicate (CCS). The small and differently sized categories do not establish statistically significant preferences.
- Keep the 203 geological reference specimens (2025 characterization), the selected 2023 artifact class counts, and the separate 577 FGV artifacts from Page and Duke (2015), referenced in the 2025 publication's Figure 5, distinct. These are not additive or interchangeable datasets.

## Visual evidence

![Seven geological source fingerprints](outputs/source_fingerprints.jpg)

**What this shows:** Each cell reports the published mean and standard deviation for one element. The color scales each element across the seven groups, making chemically distinctive profiles visible without inventing individual samples.

![Pairwise descriptive source separation](outputs/source_separation.jpg)

**What this shows:** Smaller values indicate similar group means relative to pooled spread. Currie Hills and Flat Hills E are the nearest pair, emphasizing the value of comparing zirconium and strontium. This is descriptive, not classification accuracy.

![Artifact material choice by class](outputs/artifact_materials.jpg)

**What this shows:** The 2023 inventory summary reports more volcanic stone for formed flake tools, while most Haskett points are obsidian. Gray portions are unreported material counts, not assumed zeros.

[Explore the interactive source comparison (download HTML)](index.html) · [Published aggregate source data](data/source_groups.csv) · [Artifact counts](data/artifact_classes.csv)

## Methods and limitations

1. Transcribe Table 1, p. 5, and the selected artifact counts, p. 10, into CSV. Blank CCS entries mean the class-specific CCS count is not specified, not zero. Remainders are derived by subtraction and are not assigned to any material.
2. Across the seven source means, standardize each element independently to mean zero and population SD one (each source group equally weighted). Annotate the heatmap with unmodified published mean ± spread in ppm. These colors are **not** z-scores of individual specimens.
3. For sources i and j and each element, assuming the published ± terms represent standard deviations, compute absolute mean difference divided by the pooled within-group SD: sqrt(((n_i−1)s_i²+(n_j−1)s_j²)/(n_i+n_j−2)). Combine element gaps using RMS with equal element weight. This assumption has not been independently confirmed; the source-group comparisons may change if the reported spread is another statistic. The metric also ignores covariance, so it is not a Mahalanobis distance, classifier, accuracy estimate, test of significance, or probability that an artifact belongs to a source.
4. Plot material proportions within each selected artifact class. The denominators remain 74, 12 and 9 individually. Unknown remainder stays visible. No claims about unreported artifact classes or individual tool attributes are made.
5. No map, military-installation spatial data, site coordinates, artifact findspots, or simulated raw observations are included.

## Source

Freund, Kyle P.; Duke, Daron; Young, D. Craig; Johnson, Lucas R. M.; Degraffenried, Jennifer (2025), “Fine-Grained Volcanic Lithic Sources of the Great Salt Lake Desert, Utah,” *IAOS Bulletin* 74, 3–12. [Official issue](https://www.deschutesmeridian.com/IAOS/iaos_bulletin_74.pdf), [Table 1, p. 5](https://www.deschutesmeridian.com/IAOS/iaos_bulletin_74.pdf#page=5), [artifact counts p. 10](https://www.deschutesmeridian.com/IAOS/iaos_bulletin_74.pdf#page=10). The article's bibliography identifies Freund et al. (2023), report U-21-FF-0877; Page and Duke (2015) is earlier separate research. No copyrighted source figures or images are reproduced; figures here are newly generated from factual tabular aggregates.

## Reproduce

Install `numpy matplotlib`, then run `python analysis.py`, `python make_dashboard.py`, and `python -m unittest discover -s tests`. Open `index.html` in a browser. The interactive pair comparison operates on summary statistics only. CSV source and derived values are included.

**AI-assisted learning disclosure:** Source transcription, analysis code, visualization design and dashboard generation were AI-assisted. This portfolio does not imply independent authorship of the published scientific work or claim that Fallon personally completed training in XRF classification.
