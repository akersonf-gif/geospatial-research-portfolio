# Animals Through Time | AlUla rock art

**Research question:** How did the relative frequencies of animal motifs change through time, and what can these patterns suggest about human lifeways?

An independent, AI-assisted analysis of the published aggregate counts in Guagnin, Morabito, Leighton & AlMahmoud (2026), *Arabian Archaeology and Epigraphy* 37, 43–69, [Table 1](https://doi.org/10.1111/aae.70015). Inspired by Fallon's rock art recording on the Wadi AlFann project; these are IDIHA survey results, not her own field counts or claims of participation in the earlier IDIHA program.

The CSV preserves 33 reported categories (minor punctuation normalized). The rows sum to 3,508 early and 62,813 late motifs; the printed late total is 62,809. The four-count mismatch remains unresolved; the visualization uses the recomputed denominators consistently. The published categories exclude unidentifiable figures and horses/camels with riders. Individual depictions are not independent animals, people, or panels. The chart is a descriptive comparison, not a test of population abundance or causality.

![Illustrated research poster with early and late animal motif counts and published photographs of engravings](figures/rockart-illustrated.jpg)

[Original comparison of eight unmerged motif categories](AlUla_Rock_Art_Published_Data.png).

### Published photographs and visual context

The original peer-reviewed paper illustrates the motifs discussed in the published aggregate counts. [Guagnin, Morabito, Leighton & AlMahmoud (2026), article and figures](https://doi.org/10.1111/aae.70015), licensed CC BY. Figures 6A–B show early Holocene animal imagery, including overlapping camel, wild ass and ibex engravings; Figures 9A–B show Neolithic cattle and goats; Figure 14 shows large camel engravings. These examples are published study illustrations, not Fallon's field photographs. Individual photos do not represent the frequency of the categories in the full data. Refer to figure captions for specific credits and context. The integrated poster reuses cropped Figs. 6A–B and 9A–B and a resized Fig. 14, credited to Guagnin et al. (2026), [DOI](https://doi.org/10.1111/aae.70015), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: cropped excerpts, resize, integration into a new poster. [Early Holocene animals](figures/rock-early-animals.jpg) · [Neolithic cattle and goats](figures/rock-neolithic-cattle.jpg) · [Camel engravings](figures/rock-camel-styles.jpg).

Run `python plot.py` with NumPy and Matplotlib; the script validates row totals and recreates the figure. The published paper states the RCU database can be requested on reasonable grounds. No site identifiers or coordinates are included.
