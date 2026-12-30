# Censuses, Special Surveys, and Thematic Statistical Publications of the Kingdom of Bulgaria (1880–1944)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25501203.svg)](https://doi.org/10.5281/zenodo.25501203) [![Verify Datasets](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944/actions/workflows/verify.yml/badge.svg)](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944/actions/workflows/verify.yml) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

> **[Българска версия / Bulgarian Overview (`README_BG.md`)](README_BG.md)** · **[Пълна методология на български (`METHODOLOGY_BG.md`)](datasets/METHODOLOGY_BG.md)**

> **ALPHA PRE-RELEASE NOTICE (`v0.9.1-alpha`; AI-ASSISTED / UNAUDITED):** All `27` primary CSV tables (`61` official NSI statistical publications) were visually transcribed (**0% raw OCR for numeric cells, table headers, category labels, or archival footnotes** — with literal English translation anchored to verbatim printed Bulgarian/French headers specifically to prevent semantic drift) via an AI-assisted multimodal vision workflow (primary visual transcription and engineering: **Google Gemini Neon**, `High` thinking level; initially designated `Gemini 4 Neon`, Dec 2026; visual printed-header and semantic-drift audit: **Google Gemini Hydrogen**, Dec 2026; full AI transparency matrix in [`datasets/METHODOLOGY_EN.md`](datasets/METHODOLOGY_EN.md)) and passed **`3,308` deterministic arithmetic/cross-layer checks (`verify_all.py`, `0` errors)** plus **`6,037` cross-artifact integrity checks (`audit_integrity.py`, `0` errors)**, alongside a front-to-back archival preface and cell-level footnote audit across all `61` thematic statistical publications. However, **prose documentation is AI-drafted and the curator's independent stratified blind visual audit (`n = 370` / DOI [`1,110` pooled across DOIs #1–#3], `seed = 2026`, exact Clopper–Pearson 95% CI + Horvitz–Thompson weighting) and manual line-by-line review/rewrite have NOT yet been completed.** Published transparently as a versioned Alpha pre-release (`v0.9.1-alpha`): researchers using this pre-release should cite this exact version and cross-check critical values against the cited primary NSI pages ahead of the frozen, manually audited `v1.0.0` release.

This repository contains structured, machine-readable statistical datasets extracted visually (**0% raw OCR for numeric cells, table headers, category labels, or archival footnotes** — with literal English translation anchored to verbatim printed Bulgarian/French headers specifically to prevent semantic drift) from **61 original censuses, special surveys, and thematic statistical publications** published by the General Directorate of Statistics of the Principality and Kingdom of Bulgaria (`1880–1944`; preserved by the [NSI Digital Library](https://statlib.nsi.bg/bg)). Original NSI archival PDFs and scanned page images are **not** redistributed here; bibliographic metadata and official NSI source URLs for all 61 volumes are recorded in [`catalog.csv`](catalog.csv) / [`catalog.json`](catalog.json).

**Curator:** Vladimir Valovski, Sofia University "St. Kliment Ohridski" ([ORCID: 0009-0000-6215-0707](https://orcid.org/0009-0000-6215-0707))

---

## 1. Collection at a glance

| Metric | Value |
| :--- | :--- |
| **Time Span** | `1880–1944` (Principality of Bulgaria, Eastern Rumelia, Ottoman Macedonia and Thrace, Kingdom of Bulgaria) |
| **Primary CSV Tables** | **27** UTF-8 (no BOM, LF) CSVs across **3 Unit-of-Analysis layers** |
| **Total Structured Data** | **7,120** data rows · **102,329** cells · **747** documented variables |
| **Primary Source Volumes** | **61** official NSI censuses, surveys and thematic publications indexed in [`catalog.csv`](catalog.csv) / [`catalog.json`](catalog.json) |
| **Deterministic Verification** | **`3,308`** arithmetic/cross-layer checks ([`verify_all.py`](datasets/verify_all.py)) + **`6,037`** integrity checks ([`audit_integrity.py`](datasets/audit_integrity.py)): **`0` errors** |
| **Confirmed Source Quirks** | **17** original NSI printing/addition typos preserved verbatim and flagged `[QUIRK]` |
| **Distribution Formats** | Primary CSV · 3 multi-sheet Excel `.xlsx` · 27 DDI-labeled SPSS `.sav` · OWID/Gapminder derived indicators · Frictionless [`datapackage.json`](datapackage.json) |
| **Release Version and DOI** | **`v0.9.1-alpha`** · Concept DOI [`10.5281/zenodo.25501203`](https://doi.org/10.5281/zenodo.25501203) |
| **License** | **CC BY 4.0** (curated datasets, schemas, scripts and docs; original NSI volumes remain public domain under Bulgarian Copyright Act Art. 4) |

---

## 2. Companion collections (`1880–1991`)

To preserve strict institutional and methodological separation across political-economic regimes (avoiding silent splicing of Kingdom gold/paper leva into socialist leva or MPS Net Material Product into SNA GDP), the 111-year statistical archive is distributed as three companion repositories in Zenodo Community [`bulgaria-statistics`](https://zenodo.org/communities/bulgaria-statistics):

| Collection | Time Span | Archival Scope | GitHub Repository | Concept DOI |
| :--- | :--- | :--- | :--- | :--- |
| **DOI #1** | `1880–1942` | Statistical Yearbooks of the Kingdom of Bulgaria (`23` vols., `82` CSVs) | [`valovski/bulgaria-statistics-1880-1942`](https://github.com/valovski/bulgaria-statistics-1880-1942) | [`10.5281/zenodo.24783494`](https://doi.org/10.5281/zenodo.24783494) |
| **DOI #2 *(this repository)*** | `1880–1944` | Censuses, Special Surveys and Thematic Publications (`61` vols., `27` CSVs) | [`valovski/bulgaria-statistics-censuses-surveys-1880-1944`](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944) | [`10.5281/zenodo.25501203`](https://doi.org/10.5281/zenodo.25501203) |
| **DOI #3** | `1943–1991` | People's Republic of Bulgaria Statistical Collection (`83` vols., `28` CSVs) | [`valovski/bulgaria-statistics-prb-1943-1991`](https://github.com/valovski/bulgaria-statistics-prb-1943-1991) | [`10.5281/zenodo.25501525`](https://doi.org/10.5281/zenodo.25501525) |

See [`CROSS_DOI_GUIDE.md`](CROSS_DOI_GUIDE.md) for the domain-by-domain table mapping across all three repositories and explicit regime, currency, and boundary bridging rules.

---

## 3. Repository structure (by unit of analysis)

Rather than forcing incompatible statistical universes (e.g., 1934 household-size matrices, 1925 77-item budgets, and 1880 Eastern Rumelia okolii) into a sparse synthetic panel, all **27 primary CSV tables** are strictly separated by **Unit of Analysis** into three layers inside `datasets/`:

| Layer | Directory | Tables | Unit of Analysis | Core Domains |
| :---: | :--- | :---: | :--- | :--- |
| **01** | [`datasets/01_national_time_series/`](datasets/01_national_time_series/) | **7** | `Bulgaria × Year / Election` | Orthodox divorces (`1886–1900`), emigration by religion and destination (`1893–1902`), bilateral foreign trade across 19 partners (`1886–1905`), wartime mining/manufacturing output (`1939–1944`), urban causes of death across ICD-3/4/5 (`1927–1944`), annual age-20 conscription cohorts (`1897–1911`), national parliamentary elections (`1908–1923`) |
| **02** | [`datasets/02_censuses_and_surveys/`](datasets/02_censuses_and_surveys/) | **13** | `Subgroup Cell / Survey` | 1934 Census (`27` mother tongues by `7` religions by literacy, `N = 6,077,939`), active population and social class (`1910–1934`), 1934 households (`N = 1,284,993`), 1904 encouraged industry, 1926 establishments census (`197,784` firms), land ownership (`1897/1908`), farm tenure and 19 machinery types (`1926/1934`), cooperative cohort survival (`1890–1942`), 1925 3-class by 77-item household budgets, 1934 urban buildings/housing, criminal statistics (`1910–1929`), 1909 industrial workers' wages/strikes, 14 conscript cohorts height/medical/occupation detail (`1897–1911`) |
| **03** | [`datasets/03_regions/`](datasets/03_regions/) | **7** | `Okrug / Okoliya / Vilayet × Period` | [`region_crosswalk_1880_1934.csv`](datasets/03_regions/tables/region_crosswalk_1880_1934.csv), Eastern Rumelia okolii (`1880/1885`), harmonized 12-Okruzi census panel (`1887–1900`), Bulgarian Exarchate schools in 5 Ottoman Vilayets (`1893–1896`), 1925 household budgets across 16 Okruzi, 1926 farms and machinery across 16 Okruzi, and Okrug-level PR election results (`1914–1923`) |

<details>
<summary>Complete Table Index (all 27 primary CSVs)</summary>

**Layer 01; National Time Series (`datasets/01_national_time_series/tables/`, 7 CSVs)**
1. `demography_01_orthodox_divorces_1886_1900.csv`: Orthodox Christian divorces by urban/rural, prior marital status and children (`1886–1900`, `N = 4,719`)
2. `demography_02_emigration_religion_dest_1893_1902.csv`: Emigration by sex, 6 religions and 5 destination regions (`1893–1902`)
3. `economy_01_trade_partners_1886_1905.csv`: Bilateral foreign trade (imports and exports across 19 partner countries in Gold Leva, `1886–1905`)
4. `economy_02_industry_output_1939_1944.csv`: Wartime mining and manufacturing establishments, employment, workdays, wages, horsepower, output and sales (`1939–1944`)
5. `health_01_urban_causes_of_death_1927_1944.csv`: Urban causes of death harmonized across ICD-3, ICD-4, and ICD-5 (`1927–1944`, 16 NSI volumes)
6. `military_01_conscription_cohorts_1897_1911.csv`: Annual age-20 conscription cohorts by ethnicity, literacy and military fitness (`1897–1911`)
7. `politics_01_elections_national_parties_1908_1923.csv`: National parliamentary election votes, candidates and seats across 8 Assemblies (`XIV 1908`–`XXI Nov 1923`)

**Layer 02; Censuses and Surveys (`datasets/02_censuses_and_surveys/tables/`, 13 CSVs)**
1. `census_01_1934_religion_language_education.csv`: 1934 Census: 27 mother tongues by 7 religions (`N = 6,077,939`) + literacy by language, sex, urban/rural and 7 Oblasti (All ages and Age `10+`)
2. `census_02_active_pop_class_1910_1934.csv`: Active and dependent population by economic sector and social class position (`1910, 1920, 1926, 1934`, `N = 6,077,939`)
3. `census_03_households_religion_marital_1934.csv`: 1934 Households (`N = 1,284,993`) by urban/rural by 7 religions by 5 marital statuses by exact household sizes (`1..30, 31+`)
4. `economy_01_industry_encouraged_1904.csv`: First Census of State-Encouraged Industry (`1904`: 166 firms, capital, staff, 431 motors/HP, output)
5. `economy_02_establishments_census_1926.csv`: Full Census of Industrial and Commercial Establishments (`1926`: `197,784` firms, `368,022` employed across 23 branches and 7 employment statuses)
6. `economy_03_land_ownership_1897_1908.csv`: Agricultural land ownership by 18 holding size classes, 12 ownership categories and 8 land-use types (`1897` and `1908`)
7. `economy_04_farm_tenure_machinery_1926_1934.csv`: Farm size by urban/rural by tenure, land acquisition and 19 agricultural machinery types (`1926`: `750,613` farms; `1934`: `884,869` farms)
8. `economy_05_cooperatives_1890_1942.csv`: 52-year cohort demography and survival of Bulgarian cooperative societies (`7,353` founded `1890–1942`: `4,097` active in `1942`) across 6 sectors by urban/rural
9. `households_01_budgets_3_classes_1925.csv`: March 1925 Household Budget Survey (`1,617` rows: Civil Servants, Artisans, Workers by 7 expenditure brackets by 77 items; Engel's Law)
10. `housing_01_urban_materials_utilities_1934.csv`: 1934 Buildings and Housing Census (`2,043,122` national / `345,483` urban buildings by stories, era, wall material, water/sewer/electricity, rooms and residents)
11. `justice_01_convicted_comparative_1910_1929.csv`: Comparative Criminal Statistics (`1910, 1911, 1920–1929`: offenses, education, religion, nationality and sentences incl. 1925 death sentences)
12. `labor_01_industrial_workers_wages_1904_1909.csv`: 1909 Industrial Workers Survey (`12,918` workers: daily wage bills, M/F pay gap, literacy, working hours, child labor `≤15`, strikes)
13. `military_02_conscript_cohorts_detail_1897_1911.csv`: 14 Conscription Cohorts (`1897–1900`, `1902–1911`: `N = 493,864` fit): 1-cm height distributions, military branches, deferrals, medical exemptions, education, occupation and marital status (`1,362` rows)

**Layer 03; Regions and Crosswalk (`datasets/03_regions/tables/`, 7 CSVs)**
1. `region_crosswalk_1880_1934.csv`: Administrative boundary crosswalk harmonizing Eastern Rumelia (`1880–1885`), 22 early Okruzi, 12 Okruzi (`1901–1912`), 16 Interwar Okruzi (`1920–1934`), and 7 Oblasti (`1934`)
2. `demography_01_eastern_rumelia_okruzi_1880_1885.csv`: Eastern Rumelia Censuses by Okoliya (`1880`: 29 okolii, `N = 815,951` incl. Bulgarian/Greek refugees; `1885`: 28 okolii, `N = 975,030` across 11 nationalities)
3. `census_01_okruzi_1888_1900_comparative.csv`: Boundary-harmonized 12-Okruzi panel (`1887, 1892, 1900`: `96,345.5 km²`): urban/rural population, density, 6 religions and literacy by sex
4. `education_01_ottoman_macedonia_thrace_1893_1896.csv`: Bulgarian Exarchate Primary and Secondary Schools across 5 Ottoman Vilayets (`1893/94–1895/96`: Salonica, Bitola, Skopje, Adrianople, Constantinople)
5. `households_01_budgets_16_okruzi_1925.csv`: March 1925 Household Budgets across 15 geographic Okruzi + Kingdom Total by 77 expenditure items, per-CU totals and Engel food shares
6. `economy_01_farms_machinery_16_okruzi_1926.csv`: 1926 Farm tenure, land acquisition (Urban/Rural/Total) and all 19 agricultural machinery types across all 16 Okruzi (verified to Layer 02 Kingdom totals)
7. `politics_01_elections_okrug_votes_1914_1923.csv`: Okrug-level Proportional Representation votes, vote shares and seats by party across 5 Assemblies (`XVII 1914`, `XVIII 1919`, `XIX 1920`, `XX Apr 1923`, `XXI Nov 1923`: `547` rows verified to Layer 01 national totals)

</details>

---

## 4. Distribution formats and quick start

> **Authoritative core vs. derivative exports:** The primary UTF-8 CSV tables in `datasets/`, together with `codebook_master.csv`, `cell_derivation_manifest.csv`, and `datapackage.json`, constitute the authoritative archival release. The SPSS (`.sav`), Excel (`.xlsx`), and OWID/Gapminder packages below are convenience derivative exports compiled from those primary CSVs for ready-to-use analysis and visualization.

Ready-to-use distribution packages are located in `datasets/` and [`exports/owid_gapminder/`](exports/owid_gapminder/):
- **SPSS:** `27` `.sav` files with DDI variable labels and panel-filter guidance ([`datasets/README_SPSS.md`](datasets/README_SPSS.md)) and [`datasets/spss_excel_format_manifest.csv`](datasets/spss_excel_format_manifest.csv).
- **Excel, R and Python:** `3` multi-sheet `.xlsx` workbooks covering all 27 tables plus starter loaders [`load_datasets.py`](load_datasets.py) and [`load_datasets.R`](load_datasets.R) ([`datasets/README_EXCEL_R_PYTHON.md`](datasets/README_EXCEL_R_PYTHON.md)).
- **OWID / Gapminder Derived Exports (`exports/owid_gapminder/`):** Deterministically compiled via [`build_indicators.py`](exports/owid_gapminder/build_indicators.py) ([`README_GAPMINDER.md`](exports/owid_gapminder/README_GAPMINDER.md)): `indicators_national_owid.csv` (`48` years by `31` inflation- and denominator-safe indicators), `gapminder_12_okruzi_census_panel_1887_1900.csv`, `gapminder_16_okruzi_elections_panel_1914_1923.csv`, `indicators_cooperatives_survival_1890_1942.csv`, and `indicators_metadata.csv`.
- **Frictionless Data Package and Checksums:** [`datapackage.json`](datapackage.json) and [`SHA256SUMS.txt`](SHA256SUMS.txt).

**CLI Verification (Python 3 standard library only):**
```bash
python datasets/verify_all.py
python datasets/audit_integrity.py
python datasets/audit/sample_blind_audit.py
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

## 5. Documentation and verbatim codebooks

| Document | Purpose | Link |
| :--- | :--- | :--- |
| **Verbatim Codebooks** | 1:1 variable dictionary with verbatim printed BG/FR headers, literal EN labels, `Origin` tags and `D1–D4` derivation formulas (`build_codebooks.py` from `codebook_master.csv` + `27` standalone per-table codebooks in `datasets/codebooks/`) | [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md) · [`codebook_master.csv`](datasets/codebook_master.csv) · [`cell_derivation_manifest.csv`](datasets/cell_derivation_manifest.csv); `datasets/category_value_dictionary.csv` (20 visually verified 1:1 verbatim BG/FR to EN mappings for all compact `snake_case` and English category values across 1 table, CI Gate D); permanent **CI Gate E** blocks anachronistic/ideological English modernization |
| **Methodology (EN and BG)** | Full archival provenance, digitization/verification protocol, official NSI prefaces and verbatim sampling designs, epistemology, CARE ethics and 2026 AI disclosure matrix | [`datasets/METHODOLOGY_EN.md`](datasets/METHODOLOGY_EN.md) · [`datasets/METHODOLOGY_BG.md`](datasets/METHODOLOGY_BG.md) |
| **Provenance, Coverage and Footnotes** | Volume/table inclusion and exclusion registry (`535` NSI volumes triaged), coverage matrix and table/cell-level archival footnotes | [`PROVENANCE_AND_EXCLUSIONS.md`](datasets/PROVENANCE_AND_EXCLUSIONS.md) · [`DATA_COVERAGE_MATRIX.md`](datasets/DATA_COVERAGE_MATRIX.md) · [`ARCHIVAL_FOOTNOTES.md`](datasets/ARCHIVAL_FOOTNOTES.md) |
| **Blind Visual Audit Protocol** | Reproducible stratified random audit (`seed = 2026`, `n = 370 / DOI`, Clopper–Pearson 95% CI + Horvitz–Thompson weighting; zero NSI scans redistributed) | [`datasets/audit/README.md`](datasets/audit/README.md) |
| **Cross-DOI Guide and Changelog** | 111-year cross-repository table mapping (`1880–1991`), bridging rules and chronological version history | [`CROSS_DOI_GUIDE.md`](CROSS_DOI_GUIDE.md) · [`CHANGELOG.md`](CHANGELOG.md) |

---

## 6. Key analytical and archival notes

1. **Multi-regime territorial and monetary boundaries (`1880–1944`):** Pre-1885 Eastern Rumelia (`1880/1885`), Ottoman Macedonia and Thrace (`1893–1896`), pre-Balkan Wars Principality/Kingdom (`96,345.5 km²`), interwar borders (`103,146.2 km²`), and WWII-era wartime industrial scopes (`1939–1944`, including Southern Dobrudja and annexed territories in `1941–1944`) are explicitly tagged rather than silently spliced. Gold leva (`1886–1912`) and paper leva (`1920–1944`) are kept strictly separate.
2. **Missingness vs. true zeros:** Original printed `—` (zero/absent phenomenon) is encoded as `0` where representing a true zero count and as an empty cell (`""`) where structurally inapplicable; `.` / `...` (unavailable/not applicable) are always encoded as empty cells (`""` in CSV, blank `None` in Excel, `SYSMIS` in SPSS, `NA`/`NaN` in R/Python).`/`...`/not-collected cells are encoded as `""` (CSV), blank `None` (Excel), `SYSMIS` (SPSS), and `NA`/`NaN` (R/Python).
3. **Panel filtering and double-count prevention:** Multi-panel Layer 02 tables (such as `census_01_1934_religion_language_education`, `economy_04_farm_tenure_machinery_1926_1934`, and `households_01_budgets_3_classes_1925`) stack distinct `table_section` / `residence` / `age_scope` slices; always filter to one slice and exclude `Total` rows before summing (full filter rules in [`datasets/README_SPSS.md`](datasets/README_SPSS.md) and [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md)).
4. **Confirmed original NSI print quirks:** Seventeen confirmed printing/addition discrepancies in the original 1880–1944 NSI publications are preserved verbatim as printed and flagged `[QUIRK]` in [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md) and [`datasets/ARCHIVAL_FOOTNOTES.md`](datasets/ARCHIVAL_FOOTNOTES.md).

---

## 7. Citation and license

Curated datasets, schemas, code, and documentation are licensed under [CC BY 4.0](LICENSE). Primary official statistics (`1880–1944`) published by the General Directorate of Statistics of the Principality and Kingdom of Bulgaria are official public-domain publications (Bulgarian Copyright Act Art. 4; `https://statlib.nsi.bg/bg`). Zero third-party NSI scan images are redistributed. Machine-readable citation metadata is provided in [`CITATION.cff`](CITATION.cff).

> Valovski, V. (2026). *Censuses, Special Surveys, and Thematic Statistical Publications of the Kingdom of Bulgaria (1880–1944)* (0.9.1-alpha) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25501203  
> **Zenodo Community (all 3 collections):** https://zenodo.org/communities/bulgaria-statistics
