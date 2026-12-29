# Provenance, Selection and Exclusion Registry — DOI #2: Kingdom of Bulgaria Censuses and Thematic Publications (`1880–1944`, `v0.9.1-alpha`)

> **Selection Criteria and AI-Assisted Triage Disclosure:** Table selection followed a two-stage thematic triage across all `535` pre-1945 thematic statistical publications in the NSI Digital Library ([`../catalog.csv`](../catalog.csv)), assisted by an LLM to prioritize high-utility censuses, surveys, and series absent from DOI #1, with final inclusion/exclusion decisions reviewed by the curator. This registry documents all inclusions and exclusions explicitly so researchers can locate any omitted volumes directly in the NSI Digital Library.

## 1. Source Corpus and Provenance

All 27 primary datasets in this repository derive exclusively from official thematic statistical publications published between `1880` and `1947` (covering data years `1880–1944`) by the Statistical Bureau / General Directorate of Statistics of the Principality and Kingdom of Bulgaria, digitized and preserved in the **National Statistical Institute of Bulgaria (NSI) Digital Library** (`https://statlib.nsi.bg/bg`).

Every NSI volume used in this collection (`61` distinct thematic statistical publications) is cataloged in [`../catalog.csv`](../catalog.csv) with its official NSI identifier (`NSI01000xxxx`), publication year, title, page count, language, direct `statlib.nsi.bg` URL, and exact derived CSV mapping.

## 2. Scope and Table Selection Criteria (Transparency Disclosure)

The downloaded Kingdom-era NSI thematic statistical volume corpus (`pub_year <= 1946`, excluding the 23 annual Statistical Yearbooks already digitized in DOI #1) comprises **535 volumes** totaling well over `100,000` printed pages. Because complete digitization of all 535 thematic statistical publications is infeasible for a solo researcher within a fixed academic timeline, table selection followed a **two-stage transparent triage protocol**:

1. **Stage 1 — Volume-Level Bibliographic Triage (Non-OCR):** All 535 volumes were clustered using the human-cataloged bibliographic metadata from `statlib.nsi.bg` (title, series, publication year, page count — **not** raw PDF OCR). With LLM assistance, thematic series were prioritized for maximum value to historical sociologists, economic historians, demographers, and political scientists, explicitly targeting **structural censuses, household surveys, and long-run thematic series NOT available in DOI #1 Statistical Yearbooks**.
2. **Stage 2 — Visual PNG TOC Inspection:** For every selected anchor thematic statistical volume (`61` volumes) **plus** a targeted visual audit of **6 previously unexamined Kingdom thematic statistical volume series** (`NSI010001497` / `NSI010001566` Cooperatives, `NSI010001138` Labor Accidents 1934, `NSI010001421` Industry 1938, `NSI010001389` Criminal Statistics 1940, `NSI010001367` Southern Dobruja 1941 preliminary gazetteer, and `NSI010000163` Orthodox Clergy/Churches 1890), table-of-contents pages were rendered as PNGs and visually inspected. That visual audit directly added **`economy_05_cooperatives_1890_1942.csv`** (`52`-year foundation cohort and survival demography of `7,353` Bulgarian cooperatives).

## 3. Explicit Exclusions and Coverage Boundaries

To help researchers locate niche data directly in the NSI Digital Library, the following Kingdom thematic statistical volume series were intentionally excluded from DOI #2 (with rationale):

| Excluded Thematic Statistical Volume Series | Scope in NSI Archive | Rationale for Exclusion |
| :--- | :--- | :--- |
| **Annual Domestic Education Thematic Statistical Publications** (`1894–1940`, 52 vols) | Annual school/teacher/pupil totals inside Bulgaria | Core national and regional education time series are already digitized in **DOI #1** (`bulgaria-statistics-1880-1942`); DOI #2 instead prioritized the unique *Ottoman Macedonia and Thrace* volumes (`1893–1896`), absent from the Yearbooks. |
| **Single-Year Vital Statistics and Foreign Trade Thematic Statistical Publications** (`1882–1941`, ~120 vols) | Annual commune-level births/deaths and customs-house commodity ledgers | Aggregate vital and trade series are in DOI #1; DOI #2 extracted the decennial `1886–1905` bilateral trade recaps and the `1927–1944` ICD-harmonized urban causes of death across 16 volumes. |
| **Pre-1908 Parliamentary Elections (`X 1899`–`XIII 1903`)** | Majoritarian single-member/plurality district elections | Pre-1908 NSI election volumes did not tabulate uniform national party-vote totals comparable to the `1908–1923` party-list / PR series (`XIV`–`XXI`). |
| **Single-Year Labor Accidents (`1922–1934`), Criminal (`1930–1940`), Industry (`1931–1938`)** | Single-year breakdowns without multi-year comparative recaps | Visually verified TOCs (`NSI010001138`, `NSI010001389`, `NSI010001421`); annual totals are summarized in DOI #1 Yearbooks, while DOI #2 captures the `1910–1929` Comparative Criminal thematic statistical volume and `1939–1944` Wartime Industry volume. |
| **Commune-Level Population Gazetteers** (`1881–1941`, 10+ vols) | Village-by-village settlement lists (`~5,000+` settlements) | Out of scope for compact analytical datasets; harmonized `12`-Okruzi (`1887–1900`), `16`-Okruzi (`1925–1926`), and `102`-city (`DOI #1`) regional layers provide research-ready geographic panels. |
| **Post-1944 / Socialist Era Thematic Statistical Publications (`1945–1991`)** | People's Republic of Bulgaria (PRB) planned-economy statistics | Strictly separated by political/economic regime into **DOI #3** (`bulgaria-statistics-prb-1943-1991`). |

## 4. Intellectual Property and Zero-Image Redistribution Policy

No scanned page images or PDF excerpts from the NSI Digital Library are included in this repository. All underlying historical volumes are official state statistical publications in the public domain under Article 4 of the Bulgarian Copyright and Neighboring Rights Act (ЗАПСП). The repository's CC BY 4.0 license applies strictly to the curated data tables, schemas, verification code, and documentation.


## 5. Exact Source Provenance of All 27 Primary CSV Tables

Auto-verified directly from the row-level NSI provenance columns (`source_nsi_id` / `source_volume` / `source_pages`) in every primary CSV:

| # | Primary CSV Path | Rows × Cols | Primary NSI Catalog IDs (`statlib.nsi.bg`) |
| :-: | :--- | :---: | :--- |
| 1 | `datasets/01_national_time_series/tables/demography_01_orthodox_divorces_1886_1900.csv` | 15 × 18 | `NSI010000270` |
| 2 | `datasets/01_national_time_series/tables/demography_02_emigration_religion_dest_1893_1902.csv` | 10 × 23 | `NSI010000247` |
| 3 | `datasets/01_national_time_series/tables/economy_01_trade_partners_1886_1905.csv` | 20 × 45 | `NSI010000269`, `NSI010000411` |
| 4 | `datasets/01_national_time_series/tables/economy_02_industry_output_1939_1944.csv` | 6 × 48 | `NSI010001531` |
| 5 | `datasets/01_national_time_series/tables/health_01_urban_causes_of_death_1927_1944.csv` | 18 × 48 | `NSI010000896`, `NSI010000897`, `NSI010000898`, `NSI010000931`, `NSI010001029`, `NSI010001066`, `NSI010001146`, `NSI010001147`, `NSI010001193`, `NSI010001238`, `NSI010001239`, `NSI010001319`, `NSI010001320`, `NSI010001393`, `NSI010001422`, `NSI010001499` |
| 6 | `datasets/01_national_time_series/tables/military_01_conscription_cohorts_1897_1911.csv` | 15 × 38 | `NSI010000466` |
| 7 | `datasets/01_national_time_series/tables/politics_01_elections_national_parties_1908_1923.csv` | 168 × 15 | `NSI010000337`, `NSI010000439`, `NSI010000440`, `NSI010000702`, `NSI010000744`, `NSI010000745` |
| 8 | `datasets/02_censuses_and_surveys/tables/census_01_1934_religion_language_education.csv` | 621 × 14 | `NSI010000901` |
| 9 | `datasets/02_censuses_and_surveys/tables/census_02_active_pop_class_1910_1934.csv` | 181 × 13 | `NSI010000989`, `NSI010001322` |
| 10 | `datasets/02_censuses_and_surveys/tables/census_03_households_religion_marital_1934.csv` | 70 × 40 | `NSI010001323` |
| 11 | `datasets/02_censuses_and_surveys/tables/economy_01_industry_encouraged_1904.csv` | 10 × 35 | `NSI010000255` |
| 12 | `datasets/02_censuses_and_surveys/tables/economy_02_establishments_census_1926.csv` | 23 × 32 | `NSI010000921` |
| 13 | `datasets/02_censuses_and_surveys/tables/economy_03_land_ownership_1897_1908.csv` | 76 × 11 | `NSI010000441` |
| 14 | `datasets/02_censuses_and_surveys/tables/economy_04_farm_tenure_machinery_1926_1934.csv` | 66 × 52 | `NSI010001058`, `NSI010001387` |
| 15 | `datasets/02_censuses_and_surveys/tables/economy_05_cooperatives_1890_1942.csv` | 24 × 38 | `NSI010001497` |
| 16 | `datasets/02_censuses_and_surveys/tables/households_01_budgets_3_classes_1925.csv` | 1617 × 12 | `NSI010014065` |
| 17 | `datasets/02_censuses_and_surveys/tables/housing_01_urban_materials_utilities_1934.csv` | 132 × 11 | `NSI010007969` |
| 18 | `datasets/02_censuses_and_surveys/tables/justice_01_convicted_comparative_1910_1929.csv` | 636 × 12 | `NSI010000985` |
| 19 | `datasets/02_censuses_and_surveys/tables/labor_01_industrial_workers_wages_1904_1909.csv` | 74 × 42 | `NSI010014049` |
| 20 | `datasets/02_censuses_and_surveys/tables/military_02_conscript_cohorts_detail_1897_1911.csv` | 1362 × 9 | `NSI010000167`, `NSI010000192`, `NSI010000205`, `NSI010000276`, `NSI010000277`, `NSI010000278`, `NSI010000360`, `NSI010000362`, `NSI010000363`, `NSI010000403`, `NSI010000406`, `NSI010000424`, `NSI010000438`, `NSI010000466` |
| 21 | `datasets/03_regions/tables/census_01_okruzi_1888_1900_comparative.csv` | 36 × 33 | `NSI010000284` |
| 22 | `datasets/03_regions/tables/demography_01_eastern_rumelia_okruzi_1880_1885.csv` | 57 × 34 | `NSI010000002`, `NSI010000033` |
| 23 | `datasets/03_regions/tables/economy_01_farms_machinery_16_okruzi_1926.csv` | 48 × 45 | `NSI010001058` |
| 24 | `datasets/03_regions/tables/education_01_ottoman_macedonia_thrace_1893_1896.csv` | 30 × 40 | `NSI010000130`, `NSI010000139`, `NSI010000145` |
| 25 | `datasets/03_regions/tables/households_01_budgets_16_okruzi_1925.csv` | 1232 × 14 | `NSI010014065` |
| 26 | `datasets/03_regions/tables/politics_01_elections_okrug_votes_1914_1923.csv` | 547 × 17 | `NSI010000702`, `NSI010000744`, `NSI010000745` |
| 27 | `datasets/03_regions/tables/region_crosswalk_1880_1934.csv` | 26 × 9 | *(Derived crosswalk harmonizing 1880–1934 NSI censuses)* |

**Archival Note on `NSI010000277` (1904 Conscription Cohort):** On `statlib.nsi.bg`, catalog record `NSI010000277` is mislabeled as *"1901 година"*, whereas visual inspection of the scanned PDF (`WEB_RVN_4_1901_1907.pdf`) proves it is the printed **XXVIII набор 1904 година** (published 1911; `35,534` fit conscripts). Accordingly, `military_02_conscript_cohorts_detail_1897_1911.csv` covers all **14** digitized Kingdom conscription thematic statistical publications (`1897–1900`, `1902–1911`), while the `1901` thematic statistical volume is absent from the NSI Digital Library upload (its aggregate cohort totals remain preserved in `military_01_conscription_cohorts_1897_1911.csv` from the `1911` retrospective recap).
