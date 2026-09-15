# GCF Portfolio Analysis: Funding, Coverage & Management Insights

Independent portfolio analysis using public Green Climate Fund (GCF) Open Data Library exports.

## Main business question
**How is the GCF portfolio distributed across countries, projects and delivery entities, and what patterns may warrant management attention?**

## Questions answered
1. How concentrated is GCF financing?
2. Does project count tell the same story as financing exposure?
3. How broad is country coverage, particularly for LDCs and SIDS?
4. How is the portfolio delivered through International, Regional and National entities?
5. What does Readiness Programme activity tell us about the project-preparation pipeline?

## Data
Official source: https://data.greenclimate.fund/public

Snapshot:
- 358 projects
- 155 countries
- 177 entities
- 876 readiness activities

## Key findings
- Top 20 countries account for about **44.1%** of country-level FA financing.
- Top 10 entities account for about **56.1%** of entity-level FA financing.
- Large projects are about **18.2%** of projects but **49.5%** of project financing.
- International entities are about **32.8%** of entities but **79.2%** of financing.
- National entities are about **54.8%** of entities but **9.4%** of financing.
- Readiness activity and funded-activity participation show a moderate positive association (Pearson r=0.41, Spearman rho=0.51); this is descriptive, not causal.

## Management interpretation
Counts alone are insufficient for portfolio monitoring. Project volume, entity count and readiness activity count should be shown alongside financing exposure.

## Run
```bash
pip install -r requirements.txt
python src/analysis.py
```

Or open `GCF_Portfolio_Analysis.ipynb`.

## Limitations
- Public-data snapshot, not a live GCF system.
- Multi-country projects can complicate country-level aggregation.
- Readiness `Delivery Partner` is blank in this export.
- Some readiness `Activity` values are missing.
- Readiness vs funded activity is correlational.
- No project-performance/default/delay data, so this is not a formal risk analysis.
- Entities with `# Approved = 0` should not be labeled underperforming without accreditation timing/stage context.

## CV-ready description
**GCF Portfolio Analysis | Python, Data Analysis, Visualization**  
Analyzed public GCF portfolio data across 358 projects, 155 countries, 177 entities and 876 readiness activities. Assessed financing concentration, country coverage, delivery structure and the relationship between readiness engagement and funded activities; created management-oriented visualizations and documented analytical limitations.

*Independent analysis for portfolio purposes. Not an official GCF analysis.*
