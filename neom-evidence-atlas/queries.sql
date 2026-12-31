-- Run individually against atlas.sqlite. Never combine source populations.
SELECT subject, value, unit, qualifier, note
FROM evidence_with_provenance WHERE source_id='S1' AND kind='number' ORDER BY id;

SELECT subject, COALESCE(CAST(value AS TEXT), 'Not published') AS reported_value,
 qualifier, scope, note FROM feature_evidence ORDER BY source_id, subject;

SELECT * FROM count_availability ORDER BY source_id;

-- Conservative lower-bound arithmetic; no site density claim.
SELECT 2000.0/5948 AS threshold_sites_per_km2
WHERE EXISTS (SELECT 1 FROM evidence WHERE id='E02' AND qualifier='greater_than' AND value=2000)
 AND EXISTS (SELECT 1 FROM evidence WHERE id='E01' AND value=5948);
