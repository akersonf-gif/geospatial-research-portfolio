PRAGMA foreign_keys = ON;
CREATE TABLE sources (
 source_id TEXT PRIMARY KEY, author TEXT NOT NULL, year INTEGER NOT NULL,
 scope TEXT NOT NULL, url TEXT NOT NULL
);
CREATE TABLE evidence (
 id TEXT PRIMARY KEY, source_id TEXT NOT NULL REFERENCES sources(source_id),
 subject TEXT NOT NULL, kind TEXT NOT NULL CHECK(kind IN ('number','feature','theme','chronology')),
 value REAL CHECK(value IS NULL OR value >= 0),
 unit TEXT, qualifier TEXT NOT NULL CHECK(qualifier IN ('reported','greater_than','at_least','mentioned','interpretation','scope')),
 note TEXT NOT NULL,
 CHECK((qualifier IN ('reported','greater_than','at_least') AND value IS NOT NULL AND unit IS NOT NULL AND unit <> '')
 OR (qualifier IN ('mentioned','interpretation','scope') AND value IS NULL))
);
CREATE VIEW evidence_with_provenance AS
SELECT e.*, s.author, s.year, s.scope, s.url FROM evidence e JOIN sources s USING(source_id);
CREATE VIEW feature_evidence AS
SELECT source_id, scope, subject, value, unit, qualifier, note
FROM evidence_with_provenance WHERE kind='feature';
CREATE VIEW count_availability AS
SELECT source_id, scope, COUNT(*) AS feature_mentions,
 SUM(value IS NOT NULL) AS numeric_counts_available,
 SUM(value IS NULL) AS numerical_counts_unpublished
FROM feature_evidence GROUP BY source_id, scope;
