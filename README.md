![U.S. Sexual Assault Victimization Trends Cover](NCVS%20Cover.jpg)

# NCVS Sexual Assault Victimization Trends (1993–2024)

**Live Interactive Dashboard:** [https://ncvs-victimization-dashboard.netlify.app/](https://ncvs-victimization-dashboard.netlify.app/)

## Executive Summary
An end-to-end longitudinal analysis and interactive web dashboard examining U.S. rape and sexual assault victimizations from 1993 to 2024 across six victim-offender relationship categories, sourced from the Bureau of Justice Statistics (BJS) National Crime Victimization Survey (NCVS).

### Key Analytical Findings
* **Known Offenders Dominate (65.0%):** Well-known or casual acquaintances and intimate partners account for the majority of victimizations across the 32-year span.
* **Post-2015 Stranger Share Rise (27.1%):** While intimate partner share held near 25%–26% across decades, stranger-perpetrated share climbed from 24% (1993–2002) to 27.1% (2015–2024), briefly surpassing intimate partners in 2021–2023.
* **Statistical Integrity & Anomaly Handling:** Intimate partner counts peaked in 1993 (260,393) and 2018 (192,310; Flag 0). The sharp 2002 drop (21,918) carries **BJS Flag 1** (≤10 sample cases or CV > 50%) and is explicitly annotated rather than treated as a structural collapse.

## Data Engineering & Methodology
1. **Audit & Ingestion:** Profiled 192 balanced year-category records (32 years × 6 categories), isolating 10 trailing BJS metadata/footnote rows and non-tabular headers.
2. **Type Casting & Missingness:** Standardized comma-formatted count strings to numeric types while preserving `NaN` confidence intervals on zero-estimate rows (`Flag 2`, e.g., *Other relatives* in 2020) rather than imputing false zeros.
3. **Methodological Breaks:** Documented the **2006 NCVS survey redesign** (not directly comparable to other years) and the **October 2018 revision of 2016 estimates**.

## Repository Contents
* `index.html` — Front-end interactive dashboard deployed on Netlify.
* `analysis_and_charts.py` — Python (`pandas`, `matplotlib`) script for data cleaning and chart generation.
* `cleaned_dataset2_percent_victimizations_1993_2024.csv` — Cleaned analytical table (192 rows × 13 columns).
* `Number of rape_sexual assault victimizations by victim-offender relationship, 1993 to 2024.csv` — Raw BJS counts dataset.
* `Percent of rape_sexual assault victimizations by victim-offender relationship, 1993 to 2024.csv` — Raw BJS percentages dataset.
* `*.png` — High-resolution analytical charts exported from Python.
