# Western Nafud | Archaeological record quality audit

Independent public-data study motivated by Fallon's NEOM field verification of remotely detected features and archaeological documentation. This dataset is **EAMENA**, not the NEOM survey dataset. It was published by Michael Fradley and EAMENA (University of Oxford), 29 August 2025, [Zenodo DOI 10.5281/zenodo.16992682](https://doi.org/10.5281/zenodo.16992682), CC BY 4.0.

## Reproducibility
Download the ZIP from the original Zenodo record and run `python analyze.py /path/to/zip`. The MD5 verifies the official 667 kB archive. Raw geometry, identifiers, field-level records and precise site locations are intentionally not copied into this repository; output is aggregated across the entire dataset only.

8,560 GeoJSON features; one duplicated resource identifier occurs in two nonidentical rows. Both are quarantined rather than arbitrarily choosing geometry, leaving 8,558 unique records for the analysis. An archaeological confidence field is populated in 8,556 of these, and low confidence dominates (7,040 / 8,558 = 82.26%). This is not a false-positive rate or validation result: the source is predominantly desk-based. Period is populated in 876 of 8,558 records (10.24%); blank periods do not prove an absence of archaeology. Multi-valued classifications are preserved as distinct strings; categories with fewer than ten records are grouped in a small Other bucket.

The data-quality analysis and code are AI-assisted learning work, not an employer deliverable. It does not assert field verification or archaeological dating beyond the supplied source data.
