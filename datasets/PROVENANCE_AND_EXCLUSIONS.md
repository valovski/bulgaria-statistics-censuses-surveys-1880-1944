# Provenance, Table Selection & Exclusions

## 1. Source Corpus & Provenance

All 27 canonical datasets in this repository derive exclusively from official statistical monographs published between `1880` and `1947` (covering data years `1880–1944`) by the Statistical Bureau / General Directorate of Statistics of the Principality and Kingdom of Bulgaria, digitized and preserved in the **National Statistical Institute of Bulgaria (NSI) Digital Library** (`https://statlib.nsi.bg/bg`).

Every NSI volume used in this archive (`48` distinct monographs) is cataloged in [`../catalog.csv`](../catalog.csv) with its official NSI identifier (`NSI01000xxxx`), publication year, title, page count, language, direct `statlib.nsi.bg` URL, and exact derived CSV mapping.

## 2. Scope & Table Selection Criteria (Transparency Disclosure)

The downloaded Kingdom-era NSI monograph corpus (`pub_year <= 1946`, excluding the 23 annual Statistical Yearbooks already digitized in DOI #1) comprises **535 volumes** totaling well over `100,000` printed pages. Because exhaustive digitization of all 535 monographs is infeasible for a solo researcher within a fixed academic timeline, table selection followed a **two-stage transparent triage protocol**:

1. **Stage 1 — Volume-Level Bibliographic Triage (Non-OCR):** All 535 volumes were clustered using the human-cataloged bibliographic metadata from `statlib.nsi.bg` (title, series, publication year, page count — **not** raw PDF OCR). With LLM assistance, thematic series were prioritized for maximum value to historical sociologists, economic historians, demographers, and political scientists, explicitly targeting **structural micro-censuses, household surveys, and long-run thematic series NOT available in DOI #1 Statistical Yearbooks**.
2. **Stage 2 — Visual PNG TOC Inspection:** For every selected anchor monograph (~48 volumes) **plus** a targeted visual audit of **6 previously unexamined thematic Kingdom monograph series** (`NSI010001497` / `NSI010001566` Cooperatives, `NSI010001138` Labor Accidents 1934, `NSI010001421` Industry 1938, `NSI010001389` Criminal Statistics 1940, `NSI010001367` Southern Dobruja 1941 preliminary gazetteer, and `NSI010000163` Orthodox Clergy/Churches 1890), table-of-contents pages were rendered as PNGs and visually inspected. That visual audit directly added **`economy_05_cooperatives_1890_1942.csv`** (`52`-year foundation cohort & survival demography of `7,353` Bulgarian cooperatives).

## 3. Explicit Exclusions & Coverage Boundaries

To help researchers locate niche data directly in the NSI Digital Library, the following Kingdom monograph series were intentionally excluded from DOI #2 (with rationale):

| Excluded Monograph Series | Scope in NSI Archive | Rationale for Exclusion |
| :--- | :--- | :--- |
| **Annual Domestic Education Monographs** (`1894–1940`, 52 vols) | Annual school/teacher/pupil totals inside Bulgaria | Core national & regional education time series are already digitized in **DOI #1** (`bulgaria-statistics-1880-1942`); DOI #2 instead prioritized the unique *Ottoman Macedonia & Thrace* volumes (`1893–1896`), absent from the Yearbooks. |
| **Single-Year Vital Statistics & Foreign Trade Monographs** (`1882–1941`, ~120 vols) | Annual commune-level births/deaths and customs-house commodity ledgers | Aggregate vital & trade series are in DOI #1; DOI #2 extracted the decennial `1886–1905` bilateral trade recaps and the `1927–1944` ICD-harmonized urban causes of death across 16 volumes. |
| **Pre-1908 Parliamentary Elections (`X 1899`–`XIII 1903`)** | Majoritarian single-member/plurality district elections | Pre-1908 NSI election volumes did not tabulate uniform national party-vote totals comparable to the `1908–1923` party-list / PR series (`XIV`–`XXI`). |
| **Single-Year Labor Accidents (`1922–1934`), Criminal (`1930–1940`), Industry (`1931–1938`)** | Single-year breakdowns without multi-year comparative recaps | Visually verified TOCs (`NSI010001138`, `NSI010001389`, `NSI010001421`); annual totals are summarized in DOI #1 Yearbooks, while DOI #2 captures the `1910–1929` Comparative Criminal monograph and `1939–1944` Wartime Industry volume. |
| **Commune-Level Population Gazetteers** (`1881–1941`, 10+ vols) | Village-by-village settlement lists (`~5,000+` settlements) | Out of scope for compact analytical datasets; harmonized `12`-Okruzi (`1887–1900`), `16`-Okruzi (`1925–1926`), and `102`-city (`DOI #1`) subnational layers provide research-ready geographic panels. |
| **Post-1944 / Socialist Era Monographs (`1945–1991`)** | People's Republic of Bulgaria (PRB) planned-economy statistics | Strictly separated by political/economic regime into **DOI #3** (`bulgaria-statistics-prb-1943-1991`). |

## 4. Intellectual Property & Zero-Image Redistribution Policy

No scanned page images or PDF excerpts from the NSI Digital Library are included in this repository. All underlying historical volumes are official state statistical publications in the public domain under Article 4 of the Bulgarian Copyright and Neighboring Rights Act (ЗАПСП). The repository's CC BY 4.0 license applies strictly to the curated data tables, schemas, verification code, and documentation.
