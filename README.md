# Censuses, Special Surveys, and Thematic Statistical Publications of the Kingdom of Bulgaria (1880–1944)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25501203.svg)](https://doi.org/10.5281/zenodo.25501203) [![Verify Datasets](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944/actions/workflows/verify.yml/badge.svg)](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944/actions/workflows/verify.yml) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)

> **[Българска версия / Bulgarian Overview (`README_BG.md`)](README_BG.md)** · **[Пълна методология на български (`METHODOLOGY_BG.md`)](datasets/METHODOLOGY_BG.md)**

> **Alpha Pre-Release (`v0.9.1-alpha`) & AI-Assistance Disclosure:** All `27` primary CSV tables (`61` NSI statistical publications) were visually transcribed (**0% raw OCR for numeric cells**) via an AI-assisted multimodal vision workflow (primary visual transcription & engineering: Google Gemini Neon, High thinking level — initially designated Gemini 4 Neon, Dec 2026; 135-table visual printed-header & semantic-drift audit: Google Gemini Hydrogen, Dec 2026; full AI transparency matrix in `datasets/METHODOLOGY_EN.md`) (December 2026) and passed **`3,308` deterministic arithmetic/cross-layer checks (`verify_all.py`, `0` errors)** plus **`2,700+` cross-artifact integrity checks (`audit_integrity.py`, `0` errors)**, and underwent a front-to-back archival preface and cell-level footnote audit across all `61` thematic statistical publications. **Important pre-release notice:** (1) All English and Bulgarian documentation (`README.md`, `METHODOLOGY_EN.md`, `datasets/METHODOLOGY_BG.md`, `CODEBOOK.md`, `PROVENANCE_AND_EXCLUSIONS.md`) was initially drafted with AI assistance and has **not yet** been manually rewritten by the curator; (2) the curator's **stratified blind visual audit (`n = 150` / DOI (`450` pooled), `seed = 2026`, exact Clopper–Pearson 95% CI)** on independent non-summing numeric cells is **pending**. Accordingly, this release is published transparently as **`v0.9.1-alpha`**: researchers using it should cite this exact pre-release version (`v0.9.1-alpha`) and cross-check critical values against the cited primary NSI pages ahead of the frozen, manually audited `v1.0.0` release.

A structured statistical dataset collection extracted visually (**0% raw OCR for numeric cells**) from **61 original censuses, special surveys, and thematic statistical publications** published by the General Directorate of Statistics of the Principality and Kingdom of Bulgaria (`1880–1944`; NSI Digital Library, `statlib.nsi.bg`).

Designed as **DOI #2** of the three-part *Bulgarian Statistical Dataset Collection (`1880–1991`)*, complementing the Statistical Yearbooks collection (**DOI #1**, `valovski/bulgaria-statistics-1880-1942`, Concept DOI `10.5281/zenodo.24783494`) with national and sectoral censuses, household budget surveys, cooperative demographics, electoral geographies, and pre-Unification Eastern Rumelia & Ottoman Macedonia/Thrace records that were never tabulated in the annual Yearbooks.

---

## Collection at a Glance

| Metric | Value |
| :--- | :--- |
| **Time Span** | `1880–1944` (Principality of Bulgaria, Eastern Rumelia, Ottoman Macedonia & Thrace, Kingdom of Bulgaria) |
| **Primary CSV Tables** | **27** UTF-8 (no BOM, LF) CSVs across **3 Unit-of-Analysis layers** |
| **Total Structured Data** | **7,120** data rows · **102,876** cells |
| **Primary Source Thematic Statistical Publications** | **61** official NSI volumes indexed in [`catalog.csv`](catalog.csv) with direct `statlib.nsi.bg` links |
| **Deterministic Verification** | **`3,308` automated checks passing (`0` errors)** in [`datasets/verify_all.py`](datasets/verify_all.py) |
| **Confirmed Source Quirks** | **17** original NSI printing/addition typos preserved diplomatically & flagged `[QUIRK]` |
| **Distribution Formats** | Primary CSV · 3 multi-sheet Excel `.xlsx` · 27 DDI-labeled SPSS `.sav` · OWID/Gapminder derived indicators · Frictionless `datapackage.json` (`v0.9.1-alpha`) |
| **License** | **CC BY 4.0** (curated datasets, schemas, scripts & docs; original NSI volumes remain public domain under Bulgarian Copyright Act Art. 4) |

---

## Repository Architecture (3 Unit-of-Analysis Layers)

Rather than forcing incompatible statistical universes (e.g., 1934 household-size matrices, 1925 77-item budgets, and 1880 Eastern Rumelia okolii) into a sparse synthetic panel, tables are strictly separated by **Unit of Analysis**:

### Layer 01 — National Time Series (`datasets/01_national_time_series/tables/`, 7 CSVs)
1. `demography_01_orthodox_divorces_1886_1900.csv` — Orthodox Christian divorces by urban/rural, prior marital status & children (`1886–1900`, `N = 4,719`)
2. `demography_02_emigration_religion_dest_1893_1902.csv` — Emigration by sex, 6 religions & 5 destination regions (`1893–1902`)
3. `economy_01_trade_partners_1886_1905.csv` — Bilateral foreign trade (imports & exports across 19 partner countries in Gold Leva, `1886–1905`)
4. `economy_02_industry_output_1939_1944.csv` — Wartime mining & manufacturing establishments, employment, workdays, wages, horsepower, output & sales (`1939–1944`)
5. `health_01_urban_causes_of_death_1927_1944.csv` — Urban causes of death harmonized across ICD-3, ICD-4, and ICD-5 (`1927–1944`, 16 NSI volumes)
6. `military_01_conscription_cohorts_1897_1911.csv` — Annual age-20 conscription cohorts by ethnicity, literacy & military fitness (`1897–1911`)
7. `politics_01_elections_national_parties_1908_1923.csv` — National parliamentary election votes, candidates & seats across 8 Assemblies (`XIV 1908`–`XXI Nov 1923`)

### Layer 02 — Censuses & Surveys (`datasets/02_censuses_and_surveys/tables/`, 13 CSVs)
1. `census_01_1934_religion_language_education.csv` — 1934 Census: 27 mother tongues × 7 religions (`N = 6,077,939`) + literacy by language, sex, urban/rural & 7 Oblasti (All ages & Age `10+`)
2. `census_02_active_pop_class_1910_1934.csv` — Active & dependent population by economic sector and social class position (`1910, 1920, 1926, 1934`, `N = 6,077,939`)
3. `census_03_households_religion_marital_1934.csv` — 1934 Households (`N = 1,284,993`) by urban/rural × 7 religions × 5 marital statuses × exact household sizes (`1..30, 31+`)
4. `economy_01_industry_encouraged_1904.csv` — First Census of State-Encouraged Industry (`1904`: 166 firms, capital, staff, 431 motors/HP, output)
5. `economy_02_establishments_census_1926.csv` — Full Census of Industrial & Commercial Establishments (`1926`: `197,784` firms, `368,022` employed across 23 branches & 7 employment statuses)
6. `economy_03_land_ownership_1897_1908.csv` — Agricultural land ownership by 18 holding size classes, 12 ownership categories & 8 land-use types (`1897` & `1908`)
7. `economy_04_farm_tenure_machinery_1926_1934.csv` — Farm size × urban/rural × tenure, land acquisition & 19 agricultural machinery types (`1926`: `750,613` farms; `1934`: `884,869` farms)
8. `economy_05_cooperatives_1890_1942.csv` — 52-year cohort demography & survival of Bulgarian cooperative societies (`7,353` founded `1890–1942`; `4,097` active in `1942`) across 6 sectors × urban/rural
9. `households_01_budgets_3_classes_1925.csv` — March 1925 Household Budget Survey (`1,617` rows: Civil Servants, Artisans, Workers × 7 expenditure brackets × 77 items — Engel's Law)
10. `housing_01_urban_materials_utilities_1934.csv` — 1934 Buildings & Housing Census (`2,043,122` national / `345,483` urban buildings by stories, era, wall material, water/sewer/electricity, rooms & residents)
11. `justice_01_convicted_comparative_1910_1929.csv` — Comparative Criminal Statistics (`1910, 1911, 1920–1929`: offenses, education, religion, nationality & sentences incl. 1925 death sentences)
12. `labor_01_industrial_workers_wages_1904_1909.csv` — 1909 Industrial Workers Survey (`12,918` workers: daily wage bills, M/F pay gap, literacy, working hours, child labor `≤15`, strikes)
13. `military_02_conscript_cohorts_detail_1897_1911.csv` — 14 Conscription Cohorts (`1897–1900`, `1902–1911`; `N = 493,864` fit): 1-cm height distributions, military branches, deferrals, medical exemptions, education, occupation & marital status (`1,362` rows)

### Layer 03 — Regions & Crosswalk (`datasets/03_regions/tables/`, 7 CSVs)
1. `region_crosswalk_1880_1934.csv` — Administrative boundary crosswalk harmonizing Eastern Rumelia (`1880–1885`), 22 early Okruzi, 12 Okruzi (`1901–1912`), 16 Interwar Okruzi (`1920–1934`), and 7 Oblasti (`1934`)
2. `demography_01_eastern_rumelia_okruzi_1880_1885.csv` — Eastern Rumelia Censuses by Okoliya (`1880`: 29 okolii, `N = 815,951` incl. Bulgarian/Greek refugees; `1885`: 28 okolii, `N = 975,030` across 11 nationalities)
3. `census_01_okruzi_1888_1900_comparative.csv` — Boundary-harmonized 12-Okruzi panel (`1887, 1892, 1900`; `96,345.5 km²`): urban/rural population, density, 6 religions & literacy by sex
4. `education_01_ottoman_macedonia_thrace_1893_1896.csv` — Bulgarian Exarchate Primary & Secondary Schools across 5 Ottoman Vilayets (`1893/94–1895/96`: Salonica, Bitola, Skopje, Adrianople, Constantinople)
5. `households_01_budgets_16_okruzi_1925.csv` — March 1925 Household Budgets across 15 geographic Okruzi + Kingdom Total × 77 expenditure items, per-CU totals & Engel food shares
6. `economy_01_farms_machinery_16_okruzi_1926.csv` — 1926 Farm tenure, land acquisition (Urban/Rural/Total) & all 19 agricultural machinery types across all 16 Okruzi (verified to Layer 02 Kingdom totals)
7. `politics_01_elections_okrug_votes_1914_1923.csv` — Okrug-level Proportional Representation votes, vote shares & seats by party across 5 Assemblies (`XVII 1914`, `XVIII 1919`, `XIX 1920`, `XX Apr 1923`, `XXI Nov 1923`; `547` rows verified to Layer 01 national totals)

---

## Derived OWID / Gapminder Exports (`exports/owid_gapminder/`)

To preserve 100% diplomatic fidelity in `datasets/` while providing plug-and-play normalized indicators for visualization and cross-regional comparison, [`exports/owid_gapminder/build_indicators.py`](exports/owid_gapminder/build_indicators.py) deterministically computes:
- `indicators_national_owid.csv` — `48` years × `31` inflation- and denominator-safe indicators (strict OWID `Entity,Code,Year` format)
- `gapminder_12_okruzi_census_panel_1887_1900.csv` & `gapminder_16_okruzi_elections_panel_1914_1923.csv` — Gapminder regional panels (`region, time`, human-readable titles)
- `indicators_cooperatives_survival_1890_1942.csv` — `132` 52-year cooperative survival rows by sector & foundation cohort
- `indicators_metadata.csv` — exact formulas, denominators, units & boundary/regime caveats

---

## Quick Start

```bash
# Verify all 27 primary CSVs (3,308 deterministic checks, 0 errors)
python datasets/verify_all.py

# Regenerate OWID / Gapminder derived indicators
python exports/owid_gapminder/build_indicators.py
```

**Python:**
```python
from load_datasets import load_table, load_owid_national, load_gapminder_regional
farms_1926 = load_table("economy_01_farms_machinery_16_okruzi_1926")
owid = load_owid_national()
```

**R:**
```r
source("load_datasets.R")
farms_1926 <- load_table("economy_01_farms_machinery_16_okruzi_1926")
gap <- load_gapminder_regional()
```

---

## Documentation & Format Guides

- **Methodological & Archival Docs:** [`datasets/METHODOLOGY_EN.md`](datasets/METHODOLOGY_EN.md) (English) · [`datasets/METHODOLOGY_BG.md`](datasets/METHODOLOGY_BG.md) (Български) · [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md) (compiled via [`datasets/build_codebooks.py`](datasets/build_codebooks.py) from [`datasets/codebook_master.csv`](datasets/codebook_master.csv) alongside standalone per-table codebooks in `datasets/codebooks/`) · [`datasets/PROVENANCE_AND_EXCLUSIONS.md`](datasets/PROVENANCE_AND_EXCLUSIONS.md) · [`datasets/DATA_COVERAGE_MATRIX.md`](datasets/DATA_COVERAGE_MATRIX.md) · [`datasets/ARCHIVAL_FOOTNOTES.md`](datasets/ARCHIVAL_FOOTNOTES.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`datasets/audit/README.md`](datasets/audit/README.md)
- **Software & Format User Guides:** [`datasets/README_SPSS.md`](datasets/README_SPSS.md) (weighting, panel-filter rules & DDI labels across all 27 `.sav` files) · [`datasets/README_EXCEL_R_PYTHON.md`](datasets/README_EXCEL_R_PYTHON.md) (CSV, 3 Excel workbooks, R, Python & Frictionless) · [`exports/owid_gapminder/README_GAPMINDER.md`](exports/owid_gapminder/README_GAPMINDER.md) · [`datasets/spss_excel_format_manifest.csv`](datasets/spss_excel_format_manifest.csv)

---

## Citation

> Valovski, V. (2026). *Censuses, Special Surveys, and Thematic Statistical Publications of the Kingdom of Bulgaria (1880–1944)* (0.9.1-alpha) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25501203  
> **Zenodo Community (all 3 collections):** https://zenodo.org/communities/bulgaria-statistics

---

### Cross-DOI Companion Guide (`1880–1991`)
See [`CROSS_DOI_GUIDE.md`](CROSS_DOI_GUIDE.md) for the domain-by-domain table mapping across all three companion repositories (`DOI #1` Yearbooks `1880–1942`, `DOI #2` Censuses & Surveys `1880–1944`, and `DOI #3` PRB `1943–1991`) and key regime/currency/boundary bridging rules.
