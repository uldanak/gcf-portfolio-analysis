# GCF Portfolio Analysis: Funding, Coverage & Management Insights

Independent analysis of public Green Climate Fund (GCF) portfolio data
using Python and Excel.

This project explores how GCF financing is distributed across countries,
projects, and delivery entities, and highlights portfolio patterns that
may be useful for management reporting and decision-making.

## Dashboard

![GCF Portfolio Analysis Dashboard](outputs/GCF_Final_Dashboard_Preview.png)

The dashboard summarizes the analysis through four perspectives:

-   **WHERE** --- How is financing distributed across countries?
-   **WHAT** --- How do project counts compare with financing exposure?
-   **THROUGH WHOM** --- How is financing distributed across entity
    types?
-   **PREPARATION** --- How is Readiness engagement associated with
    Funded Activities?

## Key Findings

-   **Country concentration:** Top 20 countries account for
    approximately **44.1%** of country-level FA financing.
-   **Project size:** Large projects represent **18.2%** of projects but
    approximately **49.5%** of project-level financing.
-   **Entity concentration:** Top 10 entities account for approximately
    **56.1%** of entity-level FA financing.
-   **Delivery structure:** International entities represent
    approximately **32.8%** of entities but approximately **79.2%** of
    entity-level financing.
-   **Readiness:** Readiness Programme activity and Funded Activity
    participation show a moderate positive association (Pearson r ≈
    **0.41**, Spearman rho ≈ **0.51**). This does not imply causation.
-   **Readiness grant size:** the average Readiness grant grew from
    about **$0.19M** (2015) to **$1.36M** (2025).

### Main Management Insight

**Portfolio counts and financing exposure tell different stories.**

Project counts, entity counts, and activity counts should therefore be
considered alongside financing exposure when monitoring the portfolio.

## Data

Official source: Green Climate Fund Open Data Library ---
https://data.greenclimate.fund/public

Dataset snapshot:

-   **358** projects
-   **155** countries
-   **177** entities
-   **876** Readiness Programme activities

Cleaned CSV versions used for the analysis are included in the `data/`
directory.

## Tools

Python (pandas, matplotlib), SQL (SQLite), Excel, Jupyter Notebook

## Project Structure

    gcf-portfolio-analysis/
    ├── data/
    ├── outputs/
    ├── sql/
    │   └── queries.sql
    ├── GCF_Portfolio_Analysis.ipynb
    ├── GCF_Portfolio_Analysis_Dashboard.xlsx
    ├── PROJECT_REPORT.md
    ├── DASHBOARD_GUIDE.md
    ├── requirements.txt
    └── README.md

## Methodology

The analysis focuses on country coverage and financing concentration,
project size and financing exposure, entity delivery structure, and the
relationship between Readiness Programme engagement and Funded
Activities.

The workflow includes data cleaning, aggregation, descriptive analysis,
concentration analysis, visualization, and correlation analysis.

-   **Notebook:** `GCF_Portfolio_Analysis.ipynb` walks through each
    question step by step in pandas.
-   **SQL:** `sql/queries.sql` answers the key questions again in SQL
    (window functions, CTEs, conditional aggregation); the notebook
    runs them on an in-memory SQLite database and the results match.
-   **Data cleaning note:** Readiness approval dates are exported as
    Russian-locale text (e.g. `1 мая 2015 г.`) and are parsed
    explicitly before the time-trend analysis.

## Reproduce the Analysis

Install dependencies:

    pip install -r requirements.txt

Run the notebook from the repository root:

    jupyter notebook GCF_Portfolio_Analysis.ipynb

Charts are saved to `outputs/`.

## Limitations

-   The analysis uses a public-data snapshot rather than a live GCF
    system.
-   Multi-country projects can complicate country-level financing
    aggregation.
-   Some fields in the Readiness export contain missing values.
-   The Readiness--Funded Activities relationship is correlational and
    should not be interpreted as causal.
-   The available data do not support a formal assessment of project
    performance or financial risk.
-   Entity activity should be interpreted together with accreditation
    stage and timing.

------------------------------------------------------------------------

*Independent portfolio project based on publicly available GCF data.
This is not an official Green Climate Fund analysis.*
