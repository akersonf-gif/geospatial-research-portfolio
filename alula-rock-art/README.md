# Animals through time | AlUla rock art

An independent, AI-assisted analysis of the published aggregate counts in Guagnin, Morabito, Leighton & AlMahmoud (2026), *Arabian Archaeology and Epigraphy* 37, 43–69, [Table 1](https://doi.org/10.1111/aae.70015). Inspired by Fallon's rock art recording on the Wadi AlFann project; these are IDIHA survey results, not her own field counts or claims of participation in the earlier IDIHA program.

The CSV preserves 33 reported categories (minor punctuation normalized). The rows sum to 3,508 early and 62,813 late motifs; the printed late total is 62,809. The four-count mismatch remains unresolved; the visualization uses the recomputed denominators consistently. The published categories exclude unidentifiable figures and horses/camels with riders. Individual depictions are not independent animals, people, or panels. The chart is a descriptive comparison, not a test of population abundance or causality.

![Original comparison of eight unmerged motif categories](AlUla_Rock_Art_Published_Data.png)

Run `python plot.py` with NumPy and Matplotlib; the script validates row totals and recreates the figure. The published paper states the RCU database can be requested on reasonable grounds. No site identifiers or coordinates are included.
