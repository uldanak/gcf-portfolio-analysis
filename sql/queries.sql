-- GCF portfolio analysis: key questions in SQL (SQLite)
-- Tables: projects, countries, entities, readiness (loaded from data/*.csv)

-- name: top10_entity_share
-- Share of entity-level financing held by the 10 largest entities
WITH ranked AS (
    SELECT "FA Financing" AS financing,
           ROW_NUMBER() OVER (ORDER BY "FA Financing" DESC) AS rnk
    FROM entities
)
SELECT ROUND(100.0 * SUM(CASE WHEN rnk <= 10 THEN financing END) / SUM(financing), 1)
       AS top10_share_pct
FROM ranked;

-- name: count_vs_financing_by_size
-- Share of projects vs share of financing for each project size
SELECT "Project Size" AS project_size,
       COUNT(*) AS projects,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS project_share_pct,
       ROUND(SUM("FA Financing") / 1e9, 2) AS financing_usd_bn,
       ROUND(100.0 * SUM("FA Financing") / SUM(SUM("FA Financing")) OVER (), 1) AS financing_share_pct
FROM projects
GROUP BY "Project Size"
ORDER BY financing_share_pct DESC;

-- name: entity_type_structure
-- Entities, approved projects and financing by entity type
SELECT Type AS entity_type,
       COUNT(*) AS entities,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS entity_share_pct,
       ROUND(100.0 * SUM("# Approved") / SUM(SUM("# Approved")) OVER (), 1) AS approved_share_pct,
       ROUND(100.0 * SUM("FA Financing") / SUM(SUM("FA Financing")) OVER (), 1) AS financing_share_pct,
       SUM(CASE WHEN "# Approved" = 0 THEN 1 ELSE 0 END) AS entities_with_no_project
FROM entities
GROUP BY Type
ORDER BY financing_share_pct DESC;

-- name: ldc_profile
-- Funded projects per country and average financing per project, LDC vs other countries
SELECT CASE WHEN LDCs THEN 'LDC' ELSE 'Non-LDC' END AS country_group,
       COUNT(*) AS countries,
       ROUND(1.0 * SUM("# FA") / COUNT(*), 2) AS fa_per_country,
       ROUND(SUM("FA Financing $") / SUM("# FA") / 1e6, 1) AS usd_m_per_fa
FROM countries
GROUP BY LDCs;

-- name: top_countries_by_financing
-- Ten countries with the most funded-project financing, with running share of the total
SELECT "Country Name" AS country,
       Region AS region,
       "# FA" AS funded_projects,
       ROUND("FA Financing $" / 1e6, 0) AS financing_usd_m,
       ROUND(100.0 * SUM("FA Financing $") OVER (ORDER BY "FA Financing $" DESC)
             / (SELECT SUM("FA Financing $") FROM countries), 1) AS cumulative_share_pct
FROM countries
ORDER BY "FA Financing $" DESC
LIMIT 10;
