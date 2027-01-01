# Mojave solar development | Change through satellite imagery

An independent, AI-assisted remote-sensing learning project inspired by construction monitoring in the Mojave Desert. It compares public Copernicus Sentinel-2 imagery from June 2024 and June 2026 using a same-season comparison, reflectance scaling, quality masking and a near-infrared decrease threshold.

![Sentinel-2 comparison and candidate change map](../mojave_sentinel2_change.png)

**Result:** 98.5% paired pixel validity; 5,767 pixels flagged at a near-infrared decrease threshold of 0.08. These are candidates for visual review, not a validated solar-panel footprint or an archaeological inventory.

- [Open the reproducible notebook](../04_mojave_sentinel2_change.ipynb)
- [Data provenance and scene metadata](../mojave_sentinel2_metadata.json)
- [Sanborn 2.0 public environmental record](https://ceqanet.lci.ca.gov/2019060259/19)
- [Enterprise Solar Storage public environmental review](https://ceqanet.lci.ca.gov/2023050214)

The analysis is separate from employer work and does not use confidential project records or disclose archaeological site locations. The permit documents describe proposed facilities, not measured operational output. Contains modified Copernicus Sentinel data (2024, 2026).
