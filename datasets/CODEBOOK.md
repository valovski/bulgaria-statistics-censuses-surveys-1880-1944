# Codebook & Variable Dictionary (`bulgaria-statistics-censuses-surveys-1880-1944`)

> **Alpha Pre-Release (`v0.9.1-alpha`) & AI-Assistance Disclosure:** Per-table variable schemas and notes in this codebook were generated programmatically and drafted with AI assistance (December 2026). All `27` primary CSVs passed deterministic verification (`verify_all.py`: `3,308` checks, `0` errors) and a full archival preface and cell-level footnote audit across all `61` thematic statistical publications. **Pending prior to frozen `v1.0.0`:** manual curator rewrite of all prose documentation and execution of the stratified blind visual audit (`n = 150` / DOI [`450` pooled], `seed = 2026`, exact Clopper–Pearson 95% CI).

## Variable Provenance Taxonomy (`Origin` Column)

Every variable documented below carries an explicit `Origin` classification so zero derivations or curator-constructed helper keys are ever implicit:

| `Origin` Tag | Definition | Verification Method |
| :--- | :--- | :--- |
| `printed_primary` | Raw count, amount, wage, yield, or primary measure transcribed verbatim from the printed NSI scan (printed dash `—` → `0`). | Stratified blind visual audit (`sample_blind_audit.py`) + `verify_all.py` |
| `printed_agg_rate` | Printed NSI total, subtotal, difference, average, percentage, or vital rate copied verbatim from the source scan. | 100% deterministic arithmetic checks in `verify_all.py` (Tier 2 visual fallback only for rate-only tables) |
| `curator_derived` | Deterministic analytical variable computed by the curator from primary columns (e.g., `*_calc`, `trade_balance_*`, `enp_*`); never overwrites a printed NSI value. | Formula documented explicitly + verified in `verify_all.py` |
| `structural_key` | Curator-constructed or source-identifying key, flag, date/period plotting key (e.g., exact midpoint `period_midyear = (start + end) / 2`, `year_end`, `lower_leva`/`upper_leva`), or metadata citation. | Enforced by `audit_integrity.py` & documented with explicit rules |

## Diplomatic Codebook Standard & 4-Class Derivation Policy (D1–D4)

Every variable across all primary CSVs is governed by two strict archival standards enforced by `datasets/audit_integrity.py` and generated deterministically from [`codebook_master.csv`](codebook_master.csv) via [`build_codebooks.py`](build_codebooks.py):

1. **Zero-Semantic-Imputation Rule:** Variable names (`snake_case`) and `Literal EN Label` strings translate the verbatim Bulgarian (`Verbatim BG Header`) and French (`Verbatim FR Header`) printed column headers without injecting modern economic/sociological glosses or editorial operational definitions. The `Official Source Definition` field records a definition **only** where explicitly printed in the NSI volume preface, table header, or footnote (`—` otherwise).
2. **4-Class Exhaustive Derivation Policy (D1–D4):** No variable is derived ad hoc. Every `curator_derived` column belongs strictly to one of four explicit classes, carries its exact formula in [`codebook_master.csv`](codebook_master.csv) and its standalone per-table codebook (`codebooks/<layer>/<table_stem>_codebook.md`), never overwrites a printed NSI value, and is **100% excluded** from `datasets/audit/sample_blind_audit.py`:
   - **Class D1 — Exact Archival Margin Reconstruction (`A + B` or `Total − Subset`):** Reconstructs an unprinted exhaustive complement or sub-sector sum solely from printed cells on the same scan (e.g., `literate_female = total − male`, `urban = kingdom − rural`, `hospital_beds + sanatoria_beds`).
   - **Class D2 — Denominator-Safe Comparative Rate, Ratio, Share, or Index:** Computes standardized rates, shares, trade balances, or ratios from printed numerators and matching-scope denominators (never dividing WWII-territories counts `flag_includes_wwii_territories = 1` by pre-WWII `flag = 0` population).
   - **Class D3 — Diplomatic Verification Counterpart (`*_calc`):** Paired beside a printed NSI total, percentage, or index when authentic printer typos or rounding differences exist, preserving the original printed value verbatim.
   - **Class D4 — Analytical Typology, Multi-Period Bridge, or Denominator Join:** Explicit scholarly harmonizations across changing historical classifications (e.g., `party_family`, `wheat_primary_kgha`, `useful_area_m2` 1956 bridge, or joined mid-year population denominators).

## 1. Missingness & Zero-Value Convention

| Original NSI Print | Meaning | CSV | Excel `.xlsx` | SPSS `.sav` | R / Python |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `—` (dash) | True zero (`0`) | `0` | `0` | `0` | `0` |
| `.`, `...`, blank, uncollected | Not available / not tabulated | `""` (empty) | True blank (`None`) | `SYSMIS` (row kept intact) | `NA` / `NaN` |

## 2. Catalog of Confirmed Original NSI Source Quirks (`[QUIRK]`)

All discrepancies below were visually re-verified on `400–600 DPI` crops of the original NSI Digital Library scans and preserved diplomatically rather than silently altered:

| Table | Year / Scope | Source | Documented Original Printing / Archival Quirk |
| :--- | :--- | :--- | :--- |
| L01.2 `demography_02_emigration_religion_dest_1893_1902.csv` | 1899 | `NSI010000247` pp. IV–V | Printed female emigrants (`3,541`) and total (`7,572`) are `-100` below both the religion sum (`7,672`) and female destination sum (`3,641`). |
| L01.3 `economy_01_trade_partners_1886_1905.csv` | 1887–1895 (7 yrs) | `NSI010000269` | Bilateral export partner cells differ from printed national export totals (`45M–91M` leva) by `±1..30` leva (`1887: +10`, `1888: +2`, `1889: -9`, `1890: +30`, `1892: -10`, `1893: -1`, `1895: +4`). |
| L01.4 `economy_02_industry_output_1939_1944.csv` | 1939 | `NSI010001531` p. 3 | Manufacturing sales are literally printed as `20,625,098` thousand leva (`+10,000,000` leading-digit typo vs expected `10,625,098`). |
| L01.5 `health_01_urban_causes_of_death_1927_1944.csv` | 1934 | `NSI010001147` | Male cause-of-death cells sum to `8,906` vs printed Male total `8,916` (`-10`, making total cause sum `16,743` vs printed `16,753`). |
| L02.8 `economy_05_cooperatives_1890_1942.csv` | 1941 Rural | `NSI010001497` p. 11 | Printed `1926–1930` rural founded total is `595` vs exact sum of the 6 sectors `596` (`Urban 329 + Rural 596 = 925`, matching printed Ensemble `925`). |
| L02.11 `justice_01_convicted_comparative_1910_1929.csv` | 1921 Male Panel E | `NSI010000985` p. 54 | Printed penalty cells sum to `11,017` vs printed total `11,047` (`-30` original addition typo). |
| L02.13 `military_02_conscript_cohorts_detail_1897_1911.csv` | 1904 (XXVIII) | `NSI010000277` | NSI Digital Library (`statlib.nsi.bg`) mislabels `NSI010000277` as '1901', whereas the scanned PDF is the printed **XXVIII 1904** thematic statistical volume (`35,534` fit); the 1901 conscription volume is absent from NSI's digital upload. |
| L02.13 `military_02_conscript_cohorts_detail_1897_1911.csv` | 1903, 1905, 1908 | `NSI010000360`, `0362`, `0403` | 400-DPI verified print quirks: `1903` p.XI BG printed `154 cm = 358` vs FR & Tab. VIII exact `353`; `1905` p.XI deferral 'Other' printed `86` omitting Tab. XIX col. 19 (`11`) vs exact `97`; `1908` p.X printed `173 cm` share as `1.32%` vs exact `2.32%` (`906 / 39,056`). |
| L03.3 `economy_01_farms_machinery_16_okruzi_1926.csv` | 1926 Sofia & Kingdom | `NSI010001058` pp. 13, 169 | (a) Sofia Okrug Tabl. 6 printed Total threshers `65` vs Urban `9` + Rural `57` = `66` (16-Okrug sum = `3,096` vs Kingdom `3,097`); (b) 16-Okrug winnowers sum = `145,855`, matching printed Kingdom Total `145,855` verbatim (vs Urban `2,673` + Rural `143,183` = `145,856`). |
| L03.4 `education_01_ottoman_macedonia_thrace_1893_1896.csv` | 1895–1896 | `NSI010000145` pp. 64–67, 84–85 | (a) p. 66 printed Salonica Vilayet Primary total (`124` schools, `6,381` pupils) erroneously omitted Salonica Sandjak (`133` schools, `7,214` pupils) — reconstructed from all 3 printed Sandjaks (`257` schools, `13,595` pupils); (b) p. 84 Secondary recap transposed Skopje & Salonica labels (restored to verified unit-table Vilayets). |
| L03.6 `politics_01_elections_okrug_votes_1914_1923.csv` | XVIII (1919) | `NSI010000744` pp. 50–53 | Okrug tables sum to `180` primary + `56` supplementary = `236` seats (Broad Socialists `28+10=38`), whereas p. 53 Recap misprinted `27+11=38` (`179+57=236`). |

## 2b. Summary / Total Rows Mixed with Breakdowns (Double-Count Prevention)

Three tables retain published aggregate/Total rows alongside breakdown rows for diplomatic fidelity (`census_01_1934_religion_language_education.csv` [`scope`], `economy_01_farms_machinery_16_okruzi_1926.csv` [`settlement_type = 'Total'`], and `households_01_budgets_16_okruzi_1925.csv` [`region_en = 'Kingdom Total'`]). Always apply the mandatory filter rules in [`README_SPSS.md`](README_SPSS.md) and [`spss_excel_format_manifest.csv`](spss_excel_format_manifest.csv) before aggregating.

## 3. Complete Variable Inventory (All 27 Primary CSVs)

*(Generated deterministically from [`codebook_master.csv`](codebook_master.csv) via [`build_codebooks.py`](build_codebooks.py). Every table also has a standalone diplomatic codebook under `datasets/codebooks/<layer>/<table_stem>_codebook.md` with full source-page locations and D1–D4 derivation formulas. Zero auto-generated placeholder stubs.)*

### 1. `datasets/01_national_time_series/tables/demography_01_orthodox_divorces_1886_1900.csv` (`15` rows × `18` columns)
- **Standalone Codebook:** [`demography_01_orthodox_divorces_1886_1900_codebook.md`](codebooks/01_national_time_series/demography_01_orthodox_divorces_1886_1900_codebook.md) | **BG Title:** Таблица I. — БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ. | **FR Title:** Tableau I. — Divorces entre la population orthodoxe bulgare.

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | ГОДИНИ | ANNÉES | Calendar year | — | 0 | `1886`, `1887`, `1888` |
| `orthodox_divorces_urban` | integer | `scale` | `printed_primary` | Брой на бракоразводитѣ -> Градски | Nombre des divorces -> Urbains | Number of divorces among the Bulgarian Orthodox population, urban | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `125`, `105`, `119` |
| `orthodox_divorces_rural` | integer | `scale` | `printed_primary` | Брой на бракоразводитѣ -> Селски | Nombre des divorces -> Ruraux | Number of divorces among the Bulgarian Orthodox population, rural | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `136`, `99`, `115` |
| `orthodox_divorces_total` | integer | `scale` | `printed_primary` | Брой на бракоразводитѣ -> Всичко | Nombre des divorces -> Total | Number of divorces among the Bulgarian Orthodox population, total | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `261`, `204`, `234` |
| `prior_bachelor_maiden` | integer | `scale` | `printed_primary` | Разведенитѣ при женитбата сѫ били: -> Момъкъ и мома | Les divorcés lors du mariage ont été: -> Garçon et fille | Divorced persons at time of marriage were: bachelor and maiden | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `226`, `170`, `194` |
| `prior_bachelor_widow` | integer | `scale` | `printed_primary` | Разведенитѣ при женитбата сѫ били: -> Момъкъ и вдовица | Les divorcés lors du mariage ont été: -> Garçon et veuve | Divorced persons at time of marriage were: bachelor and widow | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `6`, `4`, `10` |
| `prior_widower_maiden` | integer | `scale` | `printed_primary` | Разведенитѣ при женитбата сѫ били: -> Вдовецъ и мома | Les divorcés lors du mariage ont été: -> Veuf et fille | Divorced persons at time of marriage were: widower and maiden | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `7`, `10`, `6` |
| `prior_widower_widow` | integer | `scale` | `printed_primary` | Разведенитѣ при женитбата сѫ били: -> Вдовецъ и вдовица | Les divorcés lors du mariage ont été: -> Veuf et veuve | Divorced persons at time of marriage were: widower and widow | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `22`, `20`, `24` |
| `children_0` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Нѣматъ дѣца | Parmi les divorcés, dont: -> N'ont pas d'enfants | Among the divorced, those who have no children | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `111`, `63`, `104` |
| `children_1` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Иматъ дѣца: -> Едно дѣте | Parmi les divorcés, dont: -> Ils ont des enfants: -> Un enfant | Among the divorced, those who have 1 child | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `54`, `36`, `45` |
| `children_2` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Иматъ дѣца: -> Двѣ дѣца | Parmi les divorcés, dont: -> Ils ont des enfants: -> Deux enfants | Among the divorced, those who have 2 children | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `24`, `18`, `32` |
| `children_3` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Иматъ дѣца: -> Три дѣца | Parmi les divorcés, dont: -> Ils ont des enfants: -> Trois enfants | Among the divorced, those who have 3 children | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `0`, `8`, `10` |
| `children_4` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Иматъ дѣца: -> Четири дѣца | Parmi les divorcés, dont: -> Ils ont des enfants: -> Quatre enfants | Among the divorced, those who have 4 children | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `2`, `4`, `12` |
| `children_5` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Иматъ дѣца: -> Петь дѣца | Parmi les divorcés, dont: -> Ils ont des enfants: -> Cinq enfants | Among the divorced, those who have 5 children | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `1`, `3`, `0` |
| `children_over5` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Иматъ дѣца: -> Повече отъ петь дѣца | Parmi les divorcés, dont: -> Ils ont des enfants: -> Au-dessus de 5 enfants | Among the divorced, those who have more than 5 children | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `1`, `0`, `3` |
| `children_unknown` | integer | `scale` | `printed_primary` | Отъ разведенитѣ които: -> Непоказано дали иматъ дѣца | Parmi les divorcés, dont: -> Inconnu s'ils ont des enfants | Among the divorced, unknown whether they have children | "БРАКОРАЗВОДИ МЕЖДУ БЪЛГАРСКОТО ПРАВОСЛАВНО НАСЕЛЕНИЕ — Divorces entre la population orthodoxe bulgare" (NSI010000270 p.IV) | 0 | `68`, `74`, `57` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator editorial and source footnote text | — | 0 | `Orthodox Bulgarian populatio...` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source volume and page reference string | — | 0 | `NSI010000270_pIV_pdf004` |

### 2. `datasets/01_national_time_series/tables/demography_02_emigration_religion_dest_1893_1902.csv` (`10` rows × `23` columns)
- **Standalone Codebook:** [`demography_02_emigration_religion_dest_1893_1902_codebook.md`](codebooks/01_national_time_series/demography_02_emigration_religion_dest_1893_1902_codebook.md) | **BG Title:** Изселявания прѣзъ 1893—1902 година, по държави. | **FR Title:** Émigration permanente en 1893—1902, par principaux pays de destination.

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години | Années | Calendar year | — | 0 | `1893`, `1894`, `1895` |
| `families_n` | integer | `scale` | `printed_primary` | Брой на семействата [Всичко] | Nombre des familles [Total] | Number of emigrating families, annual total | — | 0 | `2509`, `1925`, `1195` |
| `emigrants_male` | integer | `scale` | `printed_primary` | Брой на лицата -> Мѫжки [Всичко] | Nombre des personnes -> Mascul. [Total] | Number of emigrants, males, annual total | — | 0 | `5861`, `4487`, `2586` |
| `emigrants_female` | integer | `scale` | `printed_primary` | Брой на лицата -> Женски [Всичко] | Nombre des personnes -> Fémin. [Total] | Number of emigrants, females, annual total | — | 0 | `5758`, `4445`, `2658` |
| `emigrants_total` | integer | `scale` | `printed_primary` | Брой на лицата -> Всичко [Всичко] | Nombre des personnes -> Total [Total] | Number of emigrants, total persons, annual total | — | 0 | `11619`, `8932`, `5244` |
| `rel_orthodox` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Правос. -> Брой на лицата Всичко | Religion -> Gr.-Orth. -> Nombre des personnes Total | Permanent emigrants by religion, Greek-Orthodox, total persons | — | 0 | `191`, `145`, `185` |
| `rel_muslim` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Мохам. -> Брой на лицата Всичко | Religion -> Mahom. -> Nombre des personnes Total | Permanent emigrants by religion, Mohammedan (Muslim), total persons | — | 0 | `11412`, `8747`, `5006` |
| `rel_jewish` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Израил. -> Брой на лицата Всичко | Religion -> Israélit. -> Nombre des personnes Total | Permanent emigrants by religion, Israelite (Jewish), total persons | — | 0 | `1`, `30`, `24` |
| `rel_armenian_gregorian` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Ар.-Григ. -> Брой на лицата Всичко | Religion -> Ar.-Grég. -> Nombre des personnes Total | Permanent emigrants by religion, Armenian-Gregorian, total persons | — | 0 | `0`, `2`, `9` |
| `rel_catholic` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Катол. -> Брой на лицата Всичко | Religion -> Catholiq. -> Nombre des personnes Total | Permanent emigrants by religion, Catholic, total persons | — | 0 | `6`, `8`, `29` |
| `rel_protestant` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Протест. -> Брой на лицата Всичко | Religion -> Protest. -> Nombre des personnes Total | Permanent emigrants by religion, Protestant, total persons | — | 0 | `9`, `0`, `3` |
| `dest_turkey_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Турция -> Мѫжки | Émigrés pour la: -> Turquie -> Mascul. | Permanent emigrants destined for Turkey, males | — | 0 | `5771`, `4422`, `2492` |
| `dest_turkey_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Турция -> Женски | Émigrés pour la: -> Turquie -> Fémin. | Permanent emigrants destined for Turkey, females | — | 0 | `5689`, `4415`, `2603` |
| `dest_serbia_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Сърбия -> Мѫжки | Émigrés pour la: -> Serbie -> Mascul. | Permanent emigrants destined for Serbia, males | — | 0 | `59`, `18`, `46` |
| `dest_serbia_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Сърбия -> Женски | Émigrés pour la: -> Serbie -> Fémin. | Permanent emigrants destined for Serbia, females | — | 0 | `47`, `17`, `23` |
| `dest_romania_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Ромѫния -> Мѫжки | Émigrés pour la: -> Roumanie -> Mascul. | Permanent emigrants destined for Romania, males | — | 0 | `23`, `18`, `65` |
| `dest_romania_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Ромѫния -> Женски | Émigrés pour la: -> Roumanie -> Fémin. | Permanent emigrants destined for Romania, females | — | 0 | `16`, `13`, `24` |
| `dest_austria_hungary_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Ав.-Унгария -> Мѫжки | Émigrés pour la: -> Autriche -> Mascul. | Permanent emigrants destined for Austria-Hungary, males | — | 0 | `6`, `13`, `17` |
| `dest_austria_hungary_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Ав.-Унгария -> Женски | Émigrés pour la: -> Autriche -> Fémin. | Permanent emigrants destined for Austria-Hungary, females | — | 0 | `4`, `0`, `3` |
| `dest_other_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Други държави -> Мѫжки | Émigrés pour la: -> Autres pays -> Mascul. | Permanent emigrants destined for other countries, males | — | 0 | `2`, `18`, `12` |
| `dest_other_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Други държави -> Женски | Émigrés pour la: -> Autres pays -> Fémin. | Permanent emigrants destined for other countries, females | — | 0 | `2`, `0`, `5` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator editorial and source footnote text | — | 9 | `Original 1905 print quirk on...` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source volume and page reference string | — | 0 | `NSI010000247_pIV-V_pdf004-00...` |

### 3. `datasets/01_national_time_series/tables/economy_01_trade_partners_1886_1905.csv` (`20` rows × `45` columns)
- **Standalone Codebook:** [`economy_01_trade_partners_1886_1905_codebook.md`](codebooks/01_national_time_series/economy_01_trade_partners_1886_1905_codebook.md) | **BG Title:** АНАЛИТИЧЕСКИ ПРѢГЛЕДЪ. [предоставени изрези p.XXX–XXXIII; основнитѣ таблици за външната търговия по държави сѫ на pp.10–15] | **FR Title:** RÉSUMÉ ANALYTIQUE. [extraits fournis p.XXX–XXXIII; tableaux principaux par pays aux pp.10–15]

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | [Отъ pp.10–15 на тома; изрезите p.XXX–XXXIII показват аналитически прѣгледъ] | [Des pp.10–15 du volume; les extraits p.XXX–XXXIII montrent le Résumé analytique] | Calendar year (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `1886`, `1887`, `1888` |
| `imports_total_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ Всичко, лева] | [Des pp.10–15: Importation Total, leva] | Total imports value in gold leva (from NSI010000269/411 pp.10–15; not on p.XXX–XXXIII crops) | — | 0 | `64285209`, `64742481`, `66362431` |
| `exports_total_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ Всичко, лева] | [Des pp.10–15: Exportation Total, leva] | Total exports value in gold leva (from NSI010000269/411 pp.10–15; not on p.XXX–XXXIII crops) | — | 0 | `50404314`, `45747247`, `64198634` |
| `trade_balance_leva` | integer | `scale` | `curator_derived` | — | — | Trade balance in gold leva (exports_total_leva minus imports_total_leva) [D2: exports_total_leva - imports_total_leva] | — | 0 | `-13880895`, `-18995234`, `-2163797` |
| `imports_austria_hungary_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Austria-Hungary, лева] | [Des pp.10–15: Importation de Austria-Hungary, leva] | Imports from Austria-Hungary in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `17055785`, `15276658`, `18186754` |
| `imports_uk_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ United Kingdom, лева] | [Des pp.10–15: Importation de United Kingdom, leva] | Imports from United Kingdom in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `18290539`, `21923776`, `19519326` |
| `imports_germany_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Germany, лева] | [Des pp.10–15: Importation de Germany, leva] | Imports from Germany in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `2116839`, `2940161`, `4390403` |
| `imports_turkey_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Turkey, лева] | [Des pp.10–15: Importation de Turkey, leva] | Imports from Turkey in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `11219829`, `9586611`, `9871138` |
| `imports_france_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ France, лева] | [Des pp.10–15: Importation de France, leva] | Imports from France in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `3783783`, `4140080`, `3891592` |
| `imports_italy_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Italy, лева] | [Des pp.10–15: Importation de Italy, leva] | Imports from Italy in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `1371316`, `1115763`, `1017334` |
| `imports_russia_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Russia, лева] | [Des pp.10–15: Importation de Russia, leva] | Imports from Russia in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `3596169`, `3277412`, `3008139` |
| `imports_romania_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Romania, лева] | [Des pp.10–15: Importation de Romania, leva] | Imports from Romania in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `3279638`, `2924753`, `2204042` |
| `imports_belgium_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Belgium, лева] | [Des pp.10–15: Importation de Belgium, leva] | Imports from Belgium in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `638125`, `1061580`, `1333776` |
| `imports_serbia_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Serbia, лева] | [Des pp.10–15: Importation de Serbia, leva] | Imports from Serbia in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `844853`, `793602`, `1484331` |
| `imports_switzerland_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Switzerland, лева] | [Des pp.10–15: Importation de Switzerland, leva] | Imports from Switzerland in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `758243`, `908655`, `1001728` |
| `imports_greece_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Greece, лева] | [Des pp.10–15: Importation de Greece, leva] | Imports from Greece in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `479592`, `356957`, `285589` |
| `imports_usa_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ United States, лева] | [Des pp.10–15: Importation de United States, leva] | Imports from United States in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `528141`, `421247`, `144668` |
| `imports_netherlands_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Netherlands, лева] | [Des pp.10–15: Importation de Netherlands, leva] | Imports from Netherlands in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `12785`, `15226`, `23611` |
| `imports_sweden_norway_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Sweden and Norway, лева] | [Des pp.10–15: Importation de Sweden and Norway, leva] | Imports from Sweden and Norway in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `0`, `32637`, `117752` |
| `imports_spain_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Spain, лева] | [Des pp.10–15: Importation de Spain, leva] | Imports from Spain in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 15 | `19359`, `124801`, `166622` |
| `imports_egypt_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Egypt, лева] | [Des pp.10–15: Importation de Egypt, leva] | Imports from Egypt in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 15 | `28865`, `49319`, `42531` |
| `imports_crete_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ Crete, лева] | [Des pp.10–15: Importation de Crete, leva] | Imports from Crete in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 15 | `28458`, `14739`, `48224` |
| `imports_other_countries_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Вносъ отъ other countries, лева] | [Des pp.10–15: Importation de other countries, leva] | Imports from other countries in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `309572`, `0`, `56` |
| `exports_austria_hungary_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Austria-Hungary, лева] | [Des pp.10–15: Exportation pour Austria-Hungary, leva] | Exports to Austria-Hungary in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `2452085`, `3618766`, `2628669` |
| `exports_uk_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за United Kingdom, лева] | [Des pp.10–15: Exportation pour United Kingdom, leva] | Exports to United Kingdom in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `4636018`, `5802411`, `10275628` |
| `exports_germany_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Germany, лева] | [Des pp.10–15: Exportation pour Germany, leva] | Exports to Germany in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `89902`, `299399`, `265012` |
| `exports_turkey_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Turkey, лева] | [Des pp.10–15: Exportation pour Turkey, leva] | Exports to Turkey in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `29235085`, `24860563`, `27747688` |
| `exports_france_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за France, лева] | [Des pp.10–15: Exportation pour France, leva] | Exports to France in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `9623445`, `6456087`, `13883006` |
| `exports_italy_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Italy, лева] | [Des pp.10–15: Exportation pour Italy, leva] | Exports to Italy in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `1496696`, `857603`, `1020599` |
| `exports_russia_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Russia, лева] | [Des pp.10–15: Exportation pour Russia, leva] | Exports to Russia in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `266405`, `118106`, `31260` |
| `exports_romania_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Romania, лева] | [Des pp.10–15: Exportation pour Romania, leva] | Exports to Romania in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `1290371`, `607580`, `2375976` |
| `exports_belgium_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Belgium, лева] | [Des pp.10–15: Exportation pour Belgium, leva] | Exports to Belgium in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `0`, `386115`, `622965` |
| `exports_serbia_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Serbia, лева] | [Des pp.10–15: Exportation pour Serbia, leva] | Exports to Serbia in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `261800`, `272482`, `267633` |
| `exports_switzerland_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Switzerland, лева] | [Des pp.10–15: Exportation pour Switzerland, leva] | Exports to Switzerland in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `0`, `25`, `1377` |
| `exports_greece_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Greece, лева] | [Des pp.10–15: Exportation pour Greece, leva] | Exports to Greece in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `575129`, `362005`, `755974` |
| `exports_usa_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за United States, лева] | [Des pp.10–15: Exportation pour United States, leva] | Exports to United States in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `0`, `6700`, `7722` |
| `exports_netherlands_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Netherlands, лева] | [Des pp.10–15: Exportation pour Netherlands, leva] | Exports to Netherlands in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 0 | `0`, `396420`, `292528` |
| `exports_sweden_norway_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Sweden and Norway, лева] | [Des pp.10–15: Exportation pour Sweden and Norway, leva] | Exports to Sweden and Norway in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 14 | `0`, `322` |
| `exports_spain_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Spain, лева] | [Des pp.10–15: Exportation pour Spain, leva] | Exports to Spain in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 14 | `0`, `824783`, `777` |
| `exports_egypt_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Egypt, лева] | [Des pp.10–15: Exportation pour Egypt, leva] | Exports to Egypt in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 14 | `0`, `57338`, `247413` |
| `exports_crete_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за Crete, лева] | [Des pp.10–15: Exportation pour Crete, leva] | Exports to Crete in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 14 | `0`, `9774`, `3722` |
| `exports_other_countries_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за other countries, лева] | [Des pp.10–15: Exportation pour other countries, leva] | Exports to other countries in gold leva (from NSI010000269/411 pp.10–15; provided crops show analytical review pp.XXX–XXXIII) | — | 10 | `4836573`, `2911877`, `818528` |
| `exports_indeterminate_leva` | integer | `scale` | `printed_primary` | [Отъ pp.10–15: Износъ за неопредѣлени държави, лева] | [Des pp.10–15: Exportation pays indéterminés, leva] | Exports to indeterminate destination in gold leva (from NSI010000269/411 pp.10–15; not on p.XXX–XXXIII crops) | — | 4 | `477378`, `2106115`, `4316149` |
| `source_volume` | string | `nominal` | `structural_key` | — | — | Source publication volume and page range string | — | 0 | `NSI010000269_pp10-15`, `NSI010000411_pp10-15` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator editorial and source footnote text | — | 0 | `Gold leva (1 lev = 1 French ...`, `Gold leva; Imports Spain/Egy...`, `Gold leva; Spain, Egypt, and...` |

### 4. `datasets/01_national_time_series/tables/economy_02_industry_output_1939_1944.csv` (`6` rows × `48` columns)
- **Standalone Codebook:** [`economy_02_industry_output_1939_1944_codebook.md`](codebooks/01_national_time_series/economy_02_industry_output_1939_1944_codebook.md) | **BG Title:** 1. Общъ преглед — Мини, кариери, солници [и Индустрия] | **FR Title:** 1. Aperçu général — Mines, carrières, salines [et Industrie]

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | [Години до 'Мини, кариери, солници'] | [Années à côté de 'Mines, carrières, salines'] | Calendar year | — | 0 | `1939`, `1940`, `1941` |
| `mines_quarries_salt_estab_total` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Заведения по правна форма -> всичко | Mines, carrières, salines -> Etablissements selon la forme juridique -> total | Mines, quarries, and saltworks: Establishments by legal form, total | — | 0 | `58`, `63`, `73` |
| `mines_quarries_salt_estab_reporting` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Заведения представили сведения | Mines, carrières, salines -> Etablissements ayant présenté des renseignements | Mines, quarries, and saltworks: Establishments having submitted returns | — | 0 | `58`, `63`, `72` |
| `mines_quarries_salt_employed_total` | integer | `scale` | `printed_agg_rate` | Мини, кариери, солници -> Заети лица -> всичко (плащани и неплащани) -> среден дневен брой | Mines, carrières, salines -> Personnes occupées -> total (payées et non payées) -> nombre moyen journalier | Mines, quarries, and saltworks: Occupied persons (paid and unpaid), total, average daily number | "среден дневен брой — nombre moyen journalier" (p.2) | 0 | `11355`, `13621`, `16373` |
| `mines_quarries_salt_employed_paid` | integer | `scale` | `printed_agg_rate` | Мини, кариери, солници -> Заети лица -> отъ тях плащани -> всичко -> среден дневен брой | Mines, carrières, salines -> Personnes occupées -> dont payés -> total -> nombre moyen journalier | Mines, quarries, and saltworks: Occupied persons, of which paid, total, average daily number | "среден дневен брой — nombre moyen journalier" (p.2) | 0 | `11331`, `13602`, `16349` |
| `mines_quarries_salt_workers_n` | integer | `scale` | `printed_agg_rate` | Мини, кариери, солници -> Заети лица -> отъ тях плащани -> отъ тях работници -> среден дневен брой | Mines, carrières, salines -> Personnes occupées -> dont payés -> dont ouvriers -> nombre moyen journalier | Mines, quarries, and saltworks: Occupied persons, of which workers, average daily number | "среден дневен брой — nombre moyen journalier" (p.2) | 0 | `10268`, `12494`, `15072` |
| `mines_quarries_salt_worker_days` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Надници изработени отъ работницитѣ -> брой | Mines, carrières, salines -> Journées travaillées par les ouvriers -> nombre | Mines, quarries, and saltworks: Days worked by workers, number | — | 0 | `2985168`, `3705565`, `4499342` |
| `mines_quarries_salt_payroll_total_1000_lv` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Платено възнаграждение на заетите лица -> общо -> хиляди лева | Mines, carrières, salines -> Rémunération payée aux personnes occupées -> total -> milliers de leva | Mines, quarries, and saltworks: Remuneration paid to occupied persons, total, thousand leva | — | 0 | `306906`, `394572`, `546695` |
| `mines_quarries_salt_payroll_workers_1000_lv` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Платено възнаграждение на заетите лица -> от него -> само за работницитѣ -> хиляди лева | Mines, carrières, salines -> Rémunération payée aux personnes occupées -> dont -> seulement pour les ouvriers -> milliers de leva | Mines, quarries, and saltworks: Remuneration paid to occupied persons, only for workers, thousand leva | — | 0 | `249816`, `334058`, `466688` |
| `mines_quarries_salt_hp_primary` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Мощность на двигателитѣ -> на първичнитѣ -> конски сили | Mines, carrières, salines -> Puissance des moteurs -> des moteurs primaires -> chevaux-vapeur | Mines, quarries, and saltworks: Power of prime movers (primary engines), horsepower | — | 0 | `2391`, `2498`, `4586` |
| `mines_quarries_salt_hp_electric` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Мощность на двигателитѣ -> на електрическитѣ -> всичко -> конски сили | Mines, carrières, salines -> Puissance des moteurs -> des moteurs électriques -> total -> chevaux-vapeur | Mines, quarries, and saltworks: Power of electric motors, total, horsepower | — | 0 | `13605`, `15963`, `19905` |
| `mines_quarries_salt_materials_1000_lv` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Употребени в производството -> материали -> хиляди лева | Mines, carrières, salines -> Employés dans la production -> matériaux -> milliers de leva | Mines, quarries, and saltworks: Used in production, materials, thousand leva | — | 0 | `45222`, `51389`, `61048` |
| `mines_quarries_salt_fuel_1000_lv` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Употребени в производството -> горива -> хиляди лева | Mines, carrières, salines -> Employés dans la production -> combustibles -> milliers de leva | Mines, quarries, and saltworks: Used in production, fuels, thousand leva | — | 0 | `15263`, `20384`, `38909` |
| `mines_quarries_salt_elec_bought_1000_lv` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Употребени в производството -> електрическа енергия — купена -> хиляди лева | Mines, carrières, salines -> Employés dans la production -> énergie électrique achetée -> milliers de leva | Mines, quarries, and saltworks: Used in production, purchased electric energy, thousand leva | — | 0 | `14081`, `18997`, `25360` |
| `mines_quarries_salt_output_1000_lv` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Производство -> хиляди лева | Mines, carrières, salines -> Production -> milliers de leva | Mines, quarries, and saltworks: Production value, thousand leva | — | 0 | `734099`, `955875`, `1218372` |
| `mines_quarries_salt_sales_1000_lv` | integer | `scale` | `printed_primary` | Мини, кариери, солници -> Продажби в страната и чужбина*) -> хиляди лева | Mines, carrières, salines -> Ventes dans le pays et à l'étranger*) -> milliers de leva | Mines, quarries, and saltworks: Sales in the country and abroad, thousand leva | — | 0 | `713722`, `936600`, `1126300` |
| `manuf_estab_total` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Заведения по правна форма -> всичко | [Industrie — pages suivantes de l'Aperçu général]: Etablissements selon la forme juridique -> total | Manufacturing industry (from subsequent pages of Aperçu général): Establishments by legal form, total | — | 0 | `3297`, `3462`, `3799` |
| `manuf_estab_reporting` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Заведения представили сведения | [Industrie — pages suivantes de l'Aperçu général]: Etablissements ayant présenté des renseignements | Manufacturing industry (from subsequent pages of Aperçu général): Establishments having submitted returns | — | 0 | `3282`, `3436`, `3795` |
| `manuf_employed_total` | integer | `scale` | `printed_agg_rate` | [Индустрия — отъ следващитѣ страници на общия преглед]: Заети лица -> всичко (плащани и неплащани) -> среден дневен брой | [Industrie — pages suivantes de l'Aperçu général]: Personnes occupées -> total (payées et non payées) -> nombre moyen journalier | Manufacturing industry (from subsequent pages of Aperçu général): Occupied persons (paid and unpaid), total, average daily number | "среден дневен брой — nombre moyen journalier" (p.2) | 0 | `92686`, `93954`, `100246` |
| `manuf_employed_paid` | integer | `scale` | `printed_agg_rate` | [Индустрия — отъ следващитѣ страници на общия преглед]: Заети лица -> отъ тях плащани -> всичко -> среден дневен брой | [Industrie — pages suivantes de l'Aperçu général]: Personnes occupées -> dont payés -> total -> nombre moyen journalier | Manufacturing industry (from subsequent pages of Aperçu général): Occupied persons, of which paid, total, average daily number | "среден дневен брой — nombre moyen journalier" (p.2) | 0 | `89742`, `90819`, `96858` |
| `manuf_workers_n` | integer | `scale` | `printed_agg_rate` | [Индустрия — отъ следващитѣ страници на общия преглед]: Заети лица -> отъ тях плащани -> отъ тях работници -> среден дневен брой | [Industrie — pages suivantes de l'Aperçu général]: Personnes occupées -> dont payés -> dont ouvriers -> nombre moyen journalier | Manufacturing industry (from subsequent pages of Aperçu général): Occupied persons, of which workers, average daily number | "среден дневен брой — nombre moyen journalier" (p.2) | 0 | `82858`, `83631`, `89219` |
| `manuf_worker_days` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Надници изработени отъ работницитѣ -> брой | [Industrie — pages suivantes de l'Aperçu général]: Journées travaillées par les ouvriers -> nombre | Manufacturing industry (from subsequent pages of Aperçu général): Days worked by workers, number | — | 0 | `21912742`, `22220908`, `23626726` |
| `manuf_payroll_total_1000_lv` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Платено възнаграждение на заетите лица -> общо -> хиляди лева | [Industrie — pages suivantes de l'Aperçu général]: Rémunération payée aux personnes occupées -> total -> milliers de leva | Manufacturing industry (from subsequent pages of Aperçu général): Remuneration paid to occupied persons, total, thousand leva | — | 0 | `1459391`, `1640345`, `2073674` |
| `manuf_payroll_workers_1000_lv` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Платено възнаграждение на заетите лица -> от него -> само за работницитѣ -> хиляди лева | [Industrie — pages suivantes de l'Aperçu général]: Rémunération payée aux personnes occupées -> dont -> seulement pour les ouvriers -> milliers de leva | Manufacturing industry (from subsequent pages of Aperçu général): Remuneration paid to occupied persons, only for workers, thousand leva | — | 0 | `1147562`, `1296814`, `1652825` |
| `manuf_hp_primary` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Мощность на двигателитѣ -> на първичнитѣ -> конски сили | [Industrie — pages suivantes de l'Aperçu général]: Puissance des moteurs -> des moteurs primaires -> chevaux-vapeur | Manufacturing industry (from subsequent pages of Aperçu général): Power of prime movers (primary engines), horsepower | — | 0 | `244916`, `251830`, `259821` |
| `manuf_hp_electric` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Мощность на двигателитѣ -> на електрическитѣ -> всичко -> конски сили | [Industrie — pages suivantes de l'Aperçu général]: Puissance des moteurs -> des moteurs électriques -> total -> chevaux-vapeur | Manufacturing industry (from subsequent pages of Aperçu général): Power of electric motors, total, horsepower | — | 0 | `119036`, `127654`, `139413` |
| `manuf_materials_1000_lv` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Употребени в производството -> материали -> хиляди лева | [Industrie — pages suivantes de l'Aperçu général]: Employés dans la production -> matériaux -> milliers de leva | Manufacturing industry (from subsequent pages of Aperçu général): Used in production, materials, thousand leva | — | 0 | `7335453`, `8953103`, `11802995` |
| `manuf_fuel_1000_lv` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Употребени в производството -> горива -> хиляди лева | [Industrie — pages suivantes de l'Aperçu général]: Employés dans la production -> combustibles -> milliers de leva | Manufacturing industry (from subsequent pages of Aperçu général): Used in production, fuels, thousand leva | — | 0 | `356945`, `432583`, `551373` |
| `manuf_elec_bought_1000_lv` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Употребени в производството -> електрическа енергия — купена -> хиляди лева | [Industrie — pages suivantes de l'Aperçu général]: Employés dans la production -> énergie électrique achetée -> milliers de leva | Manufacturing industry (from subsequent pages of Aperçu général): Used in production, purchased electric energy, thousand leva | — | 0 | `196015`, `222172`, `247584` |
| `manuf_output_1000_lv` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Производство -> хиляди лева | [Industrie — pages suivantes de l'Aperçu général]: Production -> milliers de leva | Manufacturing industry (from subsequent pages of Aperçu général): Production value, thousand leva | — | 0 | `11932975`, `14565332`, `18458444` |
| `manuf_sales_1000_lv` | integer | `scale` | `printed_primary` | [Индустрия — отъ следващитѣ страници на общия преглед]: Продажби в страната и чужбина*) -> хиляди лева | [Industrie — pages suivantes de l'Aperçu général]: Ventes dans le pays et à l'étranger*) -> milliers de leva | Manufacturing industry (from subsequent pages of Aperçu général): Sales in the country and abroad, thousand leva | — | 0 | `20625098`, `13653463`, `18448718` |
| `total_estab_calc` | integer | `scale` | `curator_derived` | — | — | Total establishments (mines, quarries, saltworks plus manufacturing), derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `3355`, `3525`, `3872` |
| `total_estab_reporting_calc` | integer | `scale` | `curator_derived` | — | — | Total reporting establishments (mines, quarries, saltworks plus manufacturing), derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `3340`, `3499`, `3867` |
| `total_employed_calc` | integer | `scale` | `curator_derived` | — | — | Total occupied persons, average daily number (mines, quarries, saltworks plus manufacturing), derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `104041`, `107575`, `116619` |
| `total_employed_paid_calc` | integer | `scale` | `curator_derived` | — | — | Total paid occupied persons, average daily number (mines, quarries, saltworks plus manufacturing), derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `101073`, `104421`, `113207` |
| `total_workers_calc` | integer | `scale` | `curator_derived` | — | — | Total workers, average daily number (mines, quarries, saltworks plus manufacturing), derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `93126`, `96125`, `104291` |
| `total_workdays_calc` | integer | `scale` | `curator_derived` | — | — | Total days worked by workers (mines, quarries, saltworks plus manufacturing), derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `24897910`, `25926473`, `28126068` |
| `total_payroll_1000_lv_calc` | integer | `scale` | `curator_derived` | — | — | Total remuneration paid to occupied persons, thousand leva, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `1766297`, `2034917`, `2620369` |
| `total_payroll_workers_1000_lv_calc` | integer | `scale` | `curator_derived` | — | — | Total remuneration paid to workers, thousand leva, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `1397378`, `1630872`, `2119513` |
| `total_hp_primary_calc` | integer | `scale` | `curator_derived` | — | — | Total horsepower of primary engines, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `247307`, `254328`, `264407` |
| `total_hp_electric_calc` | integer | `scale` | `curator_derived` | — | — | Total horsepower of electric motors, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `132641`, `143617`, `159318` |
| `total_materials_1000_lv_calc` | integer | `scale` | `curator_derived` | — | — | Total materials used in production, thousand leva, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `7380675`, `9004492`, `11864043` |
| `total_fuel_1000_lv_calc` | integer | `scale` | `curator_derived` | — | — | Total fuels used in production, thousand leva, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `372208`, `452967`, `590282` |
| `total_elec_bought_1000_lv_calc` | integer | `scale` | `curator_derived` | — | — | Total purchased electric energy used in production, thousand leva, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `210096`, `241169`, `272944` |
| `total_output_1000_lv_calc` | integer | `scale` | `curator_derived` | — | — | Total production value, thousand leva, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `12667074`, `15521207`, `19676816` |
| `total_sales_1000_lv_calc` | integer | `scale` | `curator_derived` | — | — | Total sales in the country and abroad, thousand leva, derived sum [D1: mines_quarries_saltworks + manufacturing (exact archival sum of the 2 printed industrial sub-sectors)] | — | 0 | `21338820`, `14590063`, `19575018` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator editorial and source footnote text | — | 3 | `Revised final 1939 figures s...`, `From 1941 onward, includes S...`, `1944 sales include special e...` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source volume and page reference string | — | 0 | `NSI010001531_p2-5_pdf014-017` |

### 5. `datasets/01_national_time_series/tables/health_01_urban_causes_of_death_1927_1944.csv` (`18` rows × `48` columns)
- **Standalone Codebook:** [`health_01_urban_causes_of_death_1927_1944_codebook.md`](codebooks/01_national_time_series/health_01_urban_causes_of_death_1927_1944_codebook.md) | **BG Title:** — | **FR Title:** Décès suivant les causes, la religion et l'état civil (running header: Mouvement de la population en 1927 / Causes de décès dans les villes)

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | Mouvement de la population en 1927 | Year of observation | — | 0 | `1927`, `1928`, `1929` |
| `icd_revision` | string | `nominal` | `structural_key` | — | № selon la nomenclature internationale abrégée 1920 | International abridged nomenclature revision | — | 0 | `ICD-3 (1920)`, `ICD-4 (1929)`, `ICD-5 (1938)` |
| `cities_covered` | integer | `scale` | `structural_key` | — | Causes de décès dans les villes | Number of cities/towns covered | — | 0 | `80`, `97`, `104` |
| `deaths_total` | integer | `scale` | `curator_derived` | Всичко умрѣли | Total des décédés | Total deceased (both sexes, all causes) [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `19094`, `18373`, `18865` |
| `deaths_male` | integer | `scale` | `printed_agg_rate` | Всичко умрѣли -> м. | Total des décédés -> h. | Total deceased, males (all causes) | — | 0 | `9938`, `9733`, `9909` |
| `deaths_female` | integer | `scale` | `printed_agg_rate` | Всичко умрѣли -> ж. | Total des décédés -> f. | Total deceased, females (all causes) | — | 0 | `9156`, `8640`, `8956` |
| `deaths_typhoid_paratyphoid` | integer | `scale` | `curator_derived` | — | Causes de décès -> 1. Fièvre typhoïde (Typhus abdominal) ou paratyphoïde | Deceased from typhoid fever (abdominal typhus) or paratyphoid [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `117`, `83`, `116` |
| `deaths_typhus_exanthematic` | integer | `scale` | `curator_derived` | — | Causes de décès -> 2. Typhus exanthématique | Deceased from exanthematic typhus [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `16`, `11`, `6` |
| `deaths_malaria` | integer | `scale` | `curator_derived` | — | Causes de décès -> 3. Fièvre ou cachexie paludéennes | Deceased from malarial fever or cachexia [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `100`, `159`, `200` |
| `deaths_measles` | integer | `scale` | `curator_derived` | — | Causes de décès -> 5. Rougeole | Deceased from measles [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `47`, `86`, `15` |
| `deaths_scarlet_fever` | integer | `scale` | `curator_derived` | — | Causes de décès -> 6. Scarlatine | Deceased from scarlet fever [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `110`, `31`, `15` |
| `deaths_whooping_cough` | integer | `scale` | `curator_derived` | — | Causes de décès -> 7. Coqueluche | Deceased from whooping cough [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `103`, `164`, `131` |
| `deaths_diphtheria` | integer | `scale` | `curator_derived` | — | Causes de décès -> 8. Diphtérie et croup | Deceased from diphtheria and croup [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `101`, `51`, `84` |
| `deaths_influenza` | integer | `scale` | `curator_derived` | — | Causes de décès -> 9. Grippe | Deceased from influenza [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1268`, `462`, `210` |
| `deaths_other_infectious_parasitic` | integer | `scale` | `curator_derived` | — | Causes de décès -> 12. Autres maladies épidémiques | Deceased from other epidemic diseases (1927 ICD-3 line 12) [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `108`, `100`, `86` |
| `deaths_tb_respiratory` | integer | `scale` | `curator_derived` | — | Causes de décès -> 13. Tuberculose de l'appareil respiratoire | Deceased from tuberculosis of the respiratory system [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `2737`, `2674`, `2589` |
| `deaths_tb_meninges_and_other` | integer | `scale` | `curator_derived` | — | Causes de décès -> 14. Tuberculose des méning. et du système nerveux central + 15. Autres tuberculoses | Deceased from tuberculosis of meninges/CNS and other tuberculosis [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `730`, `742`, `670` |
| `deaths_cancer_malignant` | integer | `scale` | `curator_derived` | — | Causes de décès -> 16. Cancer et autres tumeurs malignes | Deceased from cancer and other malignant tumors [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `710`, `665`, `755` |
| `deaths_apoplexy_cerebral_softening` | integer | `scale` | `curator_derived` | — | Causes de décès -> 18. Apoplexie et ramollissement du cerveau | Deceased from apoplexy and softening of the brain [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `883`, `999`, `1047` |
| `deaths_heart_diseases` | integer | `scale` | `curator_derived` | — | Causes de décès -> 19. Maladies du coeur | Deceased from diseases of the heart [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1564`, `1750`, `1933` |
| `deaths_bronchitis` | integer | `scale` | `curator_derived` | — | Causes de décès -> 20. Bronchite aiguë (y compris les bronch. sans épithète de moins de 5 ans) [+ chronique] | Deceased from bronchitis (acute and chronic) [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `148`, `137`, `174` |
| `deaths_pneumonia` | integer | `scale` | `curator_derived` | — | — | Deceased from pneumonia [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1066`, `983`, `1049` |
| `deaths_other_respiratory` | integer | `scale` | `curator_derived` | — | — | Deceased from other diseases of the respiratory system [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1450`, `1665`, `1669` |
| `deaths_diarrhea_enteritis` | integer | `scale` | `curator_derived` | — | — | Deceased from diarrhea and enteritis [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1682`, `1392`, `1427` |
| `deaths_appendicitis` | integer | `scale` | `curator_derived` | — | — | Deceased from appendicitis [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `61`, `85`, `97` |
| `deaths_nephritis` | integer | `scale` | `curator_derived` | — | — | Deceased from nephritis [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `362`, `372`, `416` |
| `deaths_maternal_puerperal` | integer | `scale` | `curator_derived` | — | — | Deceased from puerperal diseases [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `172`, `167`, `182` |
| `deaths_congenital_prematurity` | integer | `scale` | `curator_derived` | — | — | Deceased from congenital debility and premature birth [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1064`, `1150`, `1160` |
| `deaths_senility` | integer | `scale` | `curator_derived` | — | — | Deceased from senility [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1474`, `1390`, `1570` |
| `deaths_suicides` | integer | `scale` | `curator_derived` | — | — | Deceased from suicide [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `182`, `205`, `183` |
| `deaths_violent_homicide_accidental` | integer | `scale` | `curator_derived` | — | — | Deceased from violent deaths (homicide and accidental) [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `453`, `532`, `565` |
| `deaths_other_defined_diseases` | integer | `scale` | `curator_derived` | — | — | Deceased from other defined diseases [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `1845`, `1833`, `2012` |
| `deaths_ill_defined_unspecified` | integer | `scale` | `curator_derived` | — | — | Deceased from unknown or ill-defined causes [D1: Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports] | — | 0 | `541`, `485`, `537` |
| `tb_respiratory_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. / 13. Tuberculose de l'appareil respiratoire | Deceased from tuberculosis of the respiratory system, males | — | 0 | `1399`, `1391`, `1357` |
| `tb_respiratory_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. / 13. Tuberculose de l'appareil respiratoire | Deceased from tuberculosis of the respiratory system, females | — | 0 | `1338`, `1283`, `1232` |
| `cancer_malignant_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. / 16. Cancer et autres tumeurs malignes | Deceased from cancer and other malignant tumors, males | — | 0 | `354`, `330`, `370` |
| `cancer_malignant_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. / 16. Cancer et autres tumeurs malignes | Deceased from cancer and other malignant tumors, females | — | 0 | `356`, `335`, `385` |
| `heart_diseases_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. / 19. Maladies du coeur | Deceased from diseases of the heart, males | — | 0 | `793`, `920`, `991` |
| `heart_diseases_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. / 19. Maladies du coeur | Deceased from diseases of the heart, females | — | 0 | `771`, `830`, `942` |
| `suicides_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. | Deceased from suicide, males | — | 0 | `129`, `161`, `140` |
| `suicides_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. | Deceased from suicide, females | — | 0 | `53`, `44`, `43` |
| `violent_homicide_accidental_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. | Deceased from violent deaths (homicide and accidental), males | — | 0 | `325`, `412`, `429` |
| `violent_homicide_accidental_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. | Deceased from violent deaths (homicide and accidental), females | — | 0 | `128`, `120`, `136` |
| `memo_syphilis` | integer | `scale` | `printed_primary` | — | — | Memorandum count: deaths from syphilis | — | 4 | `22`, `38`, `32` |
| `memo_homicides` | integer | `scale` | `printed_primary` | — | — | Memorandum count: deaths from homicides | — | 4 | `125`, `168`, `162` |
| `memo_auto_accidents` | integer | `scale` | `printed_primary` | — | — | Memorandum count: deaths from automobile accidents | — | 13 | `32`, `80`, `43` |
| `source_volume` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier and page | — | 0 | `NSI010000896_p125`, `NSI010000897_p127`, `NSI010000898_p127` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator methodological note | — | 0 | `80 towns; ICD-3 1920 abridge...`, `97 towns; ICD-4 1929 abridge...`, `97 towns; ICD-5 1938 abridge...` |

### 6. `datasets/01_national_time_series/tables/military_01_conscription_cohorts_1897_1911.csv` (`15` rows × `38` columns)
- **Standalone Codebook:** [`military_01_conscription_cohorts_1897_1911_codebook.md`](codebooks/01_national_time_series/military_01_conscription_cohorts_1897_1911_codebook.md) | **BG Title:** Сравнителна таблица за наборитѣ отъ 1897 до 1911 години | **FR Title:** Tableau comparatif des recrutements de 1897 à 1911.

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | 1897 год. ... 1911 год. | 1897 год. ... 1911 год. | Conscription year | — | 0 | `1897`, `1898`, `1899` |
| `cohort_roman` | string | `nominal` | `structural_key` | XXI ... XXXV | XXI ... XXXV | Conscription cohort Roman numeral | — | 0 | `XXI`, `XXII`, `XXIII` |
| `conscripts_presented_total` | integer | `scale` | `printed_agg_rate` | а) Правилно прѣдставени прѣдъ наборнитѣ комисии младежи -> Всичко | a) Jeunes gens présentés régulièrement devant les commissions de recrutement -> Total | Total young men regularly presented before recruitment commissions | — | 0 | `46209`, `43968`, `52110` |
| `nat_bulgarians` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Българи | b) Répartition des jeunes gens par nationalité -> Bulgares | Young men by nationality: Bulgarians | — | 0 | `36104`, `34250`, `41742` |
| `nat_turks` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Турци | b) Répartition des jeunes gens par nationalité -> Turcs | Young men by nationality: Turks | — | 0 | `7198`, `6807`, `6602` |
| `nat_greeks` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Гърци | b) Répartition des jeunes gens par nationalité -> Grecs | Young men by nationality: Greeks | — | 0 | `655`, `805`, `1114` |
| `nat_jews` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Евреи | b) Répartition des jeunes gens par nationalité -> Juifs | Young men by nationality: Jews | — | 0 | `417`, `391`, `394` |
| `nat_armenians` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Арменци | b) Répartition des jeunes gens par nationalité -> Arméniens | Young men by nationality: Armenians | — | 0 | `96`, `90`, `97` |
| `nat_roma` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Цигани | b) Répartition des jeunes gens par nationalité -> Tziganes | Young men by nationality: Tziganes (Roma) | — | 0 | `567`, `712`, `1142` |
| `nat_other_unknown` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Други народности и непоказани | b) Répartition des jeunes gens par nationalité -> Autres nationalités et nationalités inconnues | Young men by nationality: other nationalities and unknown nationalities | — | 0 | `1172`, `913`, `1019` |
| `bg_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Българи -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Bulgares -> illettrés | Bulgarian young men, illiterate | — | 0 | `15729`, `13281`, `13495` |
| `bg_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Българи -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Bulgares -> lettrés | Bulgarian young men, literate | — | 0 | `20343`, `20960`, `28173` |
| `turk_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Турци -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Turcs -> illettrés | Turkish young men, illiterate | — | 0 | `6843`, `6420`, `6185` |
| `turk_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Турци -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Turcs -> lettrés | Turkish young men, literate | — | 0 | `354`, `382`, `406` |
| `greek_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Гърци -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Grecs -> illettrés | Greek young men, illiterate | — | 0 | `294`, `377`, `561` |
| `greek_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Гърци -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Grecs -> lettrés | Greek young men, literate | — | 0 | `360`, `428`, `552` |
| `jew_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Евреи -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Juifs -> illettrés | Jewish young men, illiterate | — | 0 | `72`, `34`, `43` |
| `jew_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Евреи -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Juifs -> lettrés | Jewish young men, literate | — | 0 | `345`, `355`, `350` |
| `armenian_illiterate` | integer | `scale` | `printed_primary` | — | — | Armenian young men, illiterate | — | 0 | `19`, `12`, `11` |
| `armenian_literate` | integer | `scale` | `printed_primary` | — | — | Armenian young men, literate | — | 0 | `77`, `78`, `86` |
| `roma_illiterate` | integer | `scale` | `printed_primary` | — | — | Tzigane (Roma) young men, illiterate | — | 0 | `544`, `686`, `1080` |
| `roma_literate` | integer | `scale` | `printed_primary` | — | — | Tzigane (Roma) young men, literate | — | 0 | `23`, `26`, `62` |
| `other_illiterate` | integer | `scale` | `printed_primary` | — | — | Other nationality young men, illiterate | — | 0 | `830`, `604`, `696` |
| `other_literate` | integer | `scale` | `printed_primary` | — | — | Other nationality young men, literate | — | 0 | `342`, `309`, `319` |
| `literacy_unknown` | integer | `scale` | `printed_primary` | — | — | Young men with unknown literacy | — | 0 | `34`, `16`, `91` |
| `total_illiterate` | integer | `scale` | `printed_agg_rate` | — | — | Total illiterate young men | — | 0 | `24331`, `21414`, `22071` |
| `total_literate` | integer | `scale` | `printed_agg_rate` | — | — | Total literate young men | — | 0 | `21844`, `22538`, `29948` |
| `fit_regular` | integer | `scale` | `printed_primary` | — | — | Young men declared fit for military service without dispensation | — | 0 | `18571`, `23751`, `21867` |
| `fit_with_dispensation` | integer | `scale` | `printed_primary` | — | — | Young men declared fit for military service with dispensation | — | 0 | `4256`, `3981`, `3719` |
| `fit_total` | integer | `scale` | `printed_agg_rate` | — | — | Total young men declared fit for military service | — | 0 | `22827`, `27732`, `25586` |
| `deferred_next_year` | integer | `scale` | `printed_primary` | — | — | Young men deferred to the next year | — | 0 | `19574`, `11645`, `21933` |
| `exempt_permanent` | integer | `scale` | `printed_primary` | — | — | Young men permanently exempted | — | 0 | `3765`, `4589`, `4590` |
| `result_unknown` | integer | `scale` | `printed_primary` | — | — | Young men with unknown recruitment decision | — | 0 | `43`, `2`, `1` |
| `bg_literacy_pct_calc` | numeric | `scale` | `curator_derived` | — | — | Curator-calculated percentage literate among Bulgarians (excluding unknown literacy) [D3: 100 * bg_literate / (bg_literate + bg_illiterate)] | — | 0 | `56.4`, `61.21`, `67.61` |
| `total_literacy_pct_calc` | numeric | `scale` | `curator_derived` | — | — | Curator-calculated percentage literate among all conscripts (excluding unknown literacy) [D3: 100 * total_literate / (total_literate + total_illiterate)] | — | 0 | `47.31`, `51.28`, `57.57` |
| `fit_pct_calc` | numeric | `scale` | `curator_derived` | — | — | Curator-calculated percentage fit among presented conscripts [D3: 100 * fit_total / presented_total] | — | 0 | `49.4`, `63.07`, `49.1` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | 0 | `Exemption-buyout law (1902) ...` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source NSI volume and page reference | — | 0 | `NSI010000466_p2-3_pdf012-013` |

### 7. `datasets/01_national_time_series/tables/politics_01_elections_national_parties_1908_1923.csv` (`168` rows × `15` columns)
- **Standalone Codebook:** [`politics_01_elections_national_parties_1908_1923_codebook.md`](codebooks/01_national_time_series/politics_01_elections_national_parties_1908_1923_codebook.md) | **BG Title:** — (crop p. XVI shows district turnout table; party summary table not on provided crop) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `election_year` | integer | `scale` | `structural_key` | — | — | Election year | — | 0 | `1908`, `1911`, `1914` |
| `election_date` | string | `nominal` | `structural_key` | — | — | Election date | — | 0 | `1908-05-25`, `1911-06-05`, `1911-09-04` |
| `assembly` | string | `nominal` | `structural_key` | — | — | National Assembly designation | — | 0 | `XIV Ordinary National Assemb...`, `V Grand National Assembly`, `XV Ordinary National Assembl...` |
| `candidacy_type` | string | `nominal` | `structural_key` | — | — | Candidacy registration type | — | 0 | `registered`, `unregistered_30plus` |
| `party_bg` | string | `nominal` | `structural_key` | — | — | Political party name in Bulgarian | — | 0 | `Демократическа`, `Земеделчески съюз`, `Либерална` |
| `party_en` | string | `nominal` | `structural_key` | — | — | Political party name in English | — | 0 | `Democratic Party`, `Bulgarian Agrarian National ...`, `Liberal Party (Radoslavist)` |
| `candidates_elected` | integer | `scale` | `printed_primary` | — | — | Number of elected candidates | — | 0 | `166`, `23`, `5` |
| `candidates_supplementary` | integer | `scale` | `printed_primary` | — | — | Number of supplementary candidates | — | 104 | `114`, `112`, `29` |
| `candidates_not_elected` | integer | `scale` | `printed_primary` | — | — | Number of non-elected candidates | — | 0 | `41`, `30`, `43` |
| `candidates_total` | integer | `scale` | `printed_agg_rate` | — | — | Total number of candidates | — | 0 | `207`, `53`, `48` |
| `votes_with_mandates` | integer | `scale` | `printed_primary` | — | — | Votes cast for candidates/lists winning mandates | — | 0 | `531901`, `70249`, `17927` |
| `votes_without_mandates` | integer | `scale` | `printed_primary` | — | — | Votes cast for candidates/lists without mandates | — | 0 | `54451`, `34730`, `28504` |
| `votes_total` | integer | `scale` | `printed_agg_rate` | — | — | Total votes cast | — | 0 | `586352`, `104979`, `46431` |
| `source_volume` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier and page | — | 0 | `NSI010000337_pXIV`, `NSI010000440_pXV`, `NSI010000440_pXVI` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator electoral-system note | — | 0 | `Pre-PR / mixed candidacy sys...`, `Proportional representation ...` |

### 8. `datasets/02_censuses_and_surveys/tables/census_01_1934_religion_language_education.csv` (`621` rows × `14` columns)
- **Standalone Codebook:** [`census_01_1934_religion_language_education_codebook.md`](codebooks/02_censuses_and_surveys/census_01_1934_religion_language_education_codebook.md) | **BG Title:** 6. Налично население въ Царството по вѣроизповѣдание и говоримъ езикъ — / 12. Налично население въ Царството и областитѣ, по говоримъ езикъ и грамотность | **FR Title:** Population présente dans le Royaume par religion et par langue parlée / Population présente dans le Royaume et les régions administratives, d'après la langue parlée et le degré d'instruction

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Преброяване на населението — 1934 | Recensement de la population — 1934 | Population census year | — | 0 | `1934` |
| `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | 0 | `A_religion_x_language_nation...`, `B_literacy_x_language_settle...`, `C_literacy_x_language_oblast` |
| `scope` | string | `nominal` | `structural_key` | Цѣлото население — / Градско население — / Селско население — / Область Бургасъ — | Population totale / Population urbaine / Population rurale / Région de Bourgas | Territorial or settlement scope (Kingdom, Urban, Rural, Oblast) | — | 0 | `Kingdom Total`, `Urban`, `Rural` |
| `age_group` | string | `nominal` | `structural_key` | Цѣлото население / Население на възрасть 10 и повече години | Population totale / Population à l'âge de 10 ans et au-dessus | Age scope (total population vs age 10 years and above) | — | 0 | `All ages`, `Age 10+` |
| `language_bg` | string | `nominal` | `structural_key` | Говоримъ езикъ | Langue parlée | Spoken language in Bulgarian | — | 0 | `Български`, `Полски`, `Руски` |
| `language_en` | string | `nominal` | `structural_key` | Говоримъ езикъ | Langue parlée | Spoken language in English | — | 0 | `Bulgarian`, `Polish`, `Russian` |
| `attribute_domain` | string | `nominal` | `structural_key` | — | — | Cross-tabulated attribute domain (Religion or Literacy) | — | 0 | `Religion`, `Literacy` |
| `attribute_bg` | string | `nominal` | `structural_key` | вѣроизповѣдание / Грамотность | religion / Degré d'instruction | Religion or literacy category in Bulgarian | — | 0 | `Източноправославно`, `Католическо`, `Протестантско` |
| `attribute_en` | string | `nominal` | `structural_key` | вѣроизповѣдание / Грамотность | religion / Degré d'instruction | Religion or literacy category in English | — | 0 | `Eastern Orthodox`, `Catholic`, `Protestant` |
| `males` | integer | `scale` | `printed_primary` | мѫже / м | hom. / h | Present population, males | — | 0 | `2543938`, `20116`, `2445` |
| `females` | integer | `scale` | `printed_primary` | жени / ж | fem. / f | Present population, females | — | 0 | `2528670`, `20563`, `2538` |
| `total` | integer | `scale` | `printed_agg_rate` | общо | total | Present population, total (both sexes) | — | 0 | `5072608`, `40679`, `4983` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010000901` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 22-23`, `pp. 46-47` |

### 9. `datasets/02_censuses_and_surveys/tables/census_02_active_pop_class_1910_1934.csv` (`181` rows × `13` columns)
- **Standalone Codebook:** [`census_02_active_pop_class_1910_1934_codebook.md`](codebooks/02_censuses_and_surveys/census_02_active_pop_class_1910_1934_codebook.md) | **BG Title:** Активното население на Царството, споредъ положен. въ занятието, по главни категории професии / 1. Налично население на Царството по занятие (клонъ на стопанска дейность), положение въ занятието и възрасть | **FR Title:** 1. Population présente du Royaume par profession (branche de l'activité économique), d'après la situation dans la profession et l'âge

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | 0 | `A_active_6_sectors_1910_1926`, `B_active_10_divisions_1920_1...`, `C_total_pop_9_domains_1934` |
| `year` | integer | `scale` | `structural_key` | 1926, 1920, 1910 / Преброяване на населението — 1934 | Recensement de la population — 1934 | Population census year | — | 0 | `1910`, `1920`, `1926` |
| `activity_status` | string | `nominal` | `structural_key` | Активното население / Положение въ занятието | Situation dans la profession | Economic activity status (active vs dependent/inactive) | — | 0 | `Active`, `Inactive_Dependent` |
| `sector_bg` | string | `nominal` | `structural_key` | Главни категории професии / Области и клонове на стопанска дейность | Domaines et branches d'activité économique | Occupation category or economic activity branch in Bulgarian | — | 0 | `Земеделие и селско стопанств...`, `Индустрия, занаяти и транспо...`, `Търговия (отдел V и гр. 484)` |
| `sector_en` | string | `nominal` | `structural_key` | Главни категории професии / Области и клонове на стопанска дейность | Domaines et branches d'activité économique | Occupation category or economic activity branch in English | — | 0 | `Agriculture, livestock, fish...`, `Industry, crafts, mining and...`, `Trade (section V and gr. 484...` |
| `social_position_code` | string | `nominal` | `structural_key` | Положение въ занятието (с, п, сл, р, сч, пч, слч, рч, вс) | Situation dans la profession (p, a, e, o, pi, al, ei, oi, t) | Position in occupation code | — | 0 | `ind`, `aid_sal`, `wrk` |
| `social_position_bg` | string | `nominal` | `structural_key` | Самостоятелни / Помощници и служащи / Работници | Personnes indépendantes / Aidés et employés / Ouvriers | Position in occupation in Bulgarian | — | 0 | `Самостоятелни`, `Помощници и служащи`, `Работници` |
| `social_position_en` | string | `nominal` | `structural_key` | Самостоятелни / Помощници и служащи / Работници | Personnes indépendantes / Aidés et employés / Ouvriers | Position in occupation in English | — | 0 | `Independent / self-employed`, `Assisting family members and...`, `Workers` |
| `males` | integer | `scale` | `printed_primary` | мѫже / м | hommes / h | Population, males | — | 0 | `465827`, `357031`, `106092` |
| `females` | integer | `scale` | `printed_primary` | жени / ж | femmes / f | Population, females | — | 0 | `9623`, `827300`, `54928` |
| `total` | integer | `scale` | `printed_agg_rate` | общо (1934; not printed in 1926 summary table I) | total | Population, total (both sexes) | — | 0 | `475450`, `1184331`, `161020` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010000989`, `NSI010001322` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 2-3`, `pp. 2-10` |

### 10. `datasets/02_censuses_and_surveys/tables/census_03_households_religion_marital_1934.csv` (`70` rows × `40` columns)
- **Standalone Codebook:** [`census_03_households_religion_marital_1934_codebook.md`](codebooks/02_censuses_and_surveys/census_03_households_religion_marital_1934_codebook.md) | **BG Title:** 1. Обикновени домакинства споредъ броя на членоветѣ и вѣроизповѣданието и семейното положение на главата на домакинството — общо въ Царството | **FR Title:** 1. Ménages ordinaires dans le Royaume d'après le nombre des membres, la religion et l'état civil du chef du ménage — pour l'ensemble du Royaume

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Преброяване на населението — 1934 | Recensement de la population — 1934 | Population census year | — | 0 | `1934` |
| `settlement_type` | string | `nominal` | `structural_key` | Градове — / Общо — | Villes / Ensemble | Settlement type (cities/towns vs villages) | — | 0 | `Urban`, `Rural` |
| `religion_bg` | string | `nominal` | `structural_key` | Вѣроизповѣдание | Religion | Religion of the head of household in Bulgarian | — | 0 | `Източноправославни`, `Мохамедани`, `Израилтяни` |
| `religion_en` | string | `nominal` | `structural_key` | Вѣроизповѣдание | Religion | Religion of the head of household in English | — | 0 | `Eastern Orthodox`, `Muslim`, `Jewish` |
| `marital_status_bg` | string | `nominal` | `structural_key` | Семейно положение | Etat civil | Marital status of the head of household in Bulgarian | — | 0 | `неженени`, `женени`, `овдовели` |
| `marital_status_en` | string | `nominal` | `structural_key` | Семейно положение | Etat civil | Marital status of the head of household in English | — | 0 | `Single`, `Married`, `Widowed` |
| `households_total` | integer | `scale` | `printed_agg_rate` | Домакинства съ членове — -> Всичко | Ménages ayant des membres -> Total | Total ordinary households | — | 0 | `52041`, `218870`, `40129` |
| `hh_size_1` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 1 | Ménages ayant des membres -> 1 | Ordinary households with 1 member | — | 0 | `38773`, `9185`, `10021` |
| `hh_size_2` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 2 | Ménages ayant des membres -> 2 | Ordinary households with 2 members | — | 0 | `7887`, `30351`, `9800` |
| `hh_size_3` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 3 | Ménages ayant des membres -> 3 | Ordinary households with 3 members | — | 0 | `3058`, `48680`, `8467` |
| `hh_size_4` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 4 | Ménages ayant des membres -> 4 | Ordinary households with 4 members | — | 0 | `1347`, `54677`, `5724` |
| `hh_size_5` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 5 | Ménages ayant des membres -> 5 | Ordinary households with 5 members | — | 0 | `545`, `39691`, `3300` |
| `hh_size_6` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 6 | Ménages ayant des membres -> 6 | Ordinary households with 6 members | — | 0 | `246`, `21146`, `1645` |
| `hh_size_7` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 7 | Ménages ayant des membres -> 7 | Ordinary households with 7 members | — | 0 | `98`, `9064`, `700` |
| `hh_size_8` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 8 | Ménages ayant des membres -> 8 | Ordinary households with 8 members | — | 0 | `42`, `3704`, `261` |
| `hh_size_9` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 9 | Ménages ayant des membres -> 9 | Ordinary households with 9 members | — | 0 | `19`, `1406`, `114` |
| `hh_size_10` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 10 | Ménages ayant des membres -> 10 | Ordinary households with 10 members | — | 0 | `14`, `587`, `49` |
| `hh_size_11` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 11 | Ménages ayant des membres -> 11 | Ordinary households with 11 members | — | 0 | `4`, `176`, `22` |
| `hh_size_12` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 12 | Ménages ayant des membres -> 12 | Ordinary households with 12 members | — | 0 | `1`, `88`, `9` |
| `hh_size_13` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 13 | Ménages ayant des membres -> 13 | Ordinary households with 13 members | — | 0 | `2`, `36`, `7` |
| `hh_size_14` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 14 | Ménages ayant des membres -> 14 | Ordinary households with 14 members | — | 0 | `0`, `27`, `2` |
| `hh_size_15` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 15 | Ménages ayant des membres -> 15 | Ordinary households with 15 members | — | 0 | `0`, `20`, `3` |
| `hh_size_16` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 16 | Ménages ayant des membres -> 16 | Ordinary households with 16 members | — | 0 | `0`, `8`, `1` |
| `hh_size_17` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 17 | Ménages ayant des membres -> 17 | Ordinary households with 17 members | — | 0 | `1`, `11`, `0` |
| `hh_size_18` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 18 | Ménages ayant des membres -> 18 | Ordinary households with 18 members | — | 0 | `2`, `7`, `0` |
| `hh_size_19` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 19 | Ménages ayant des membres -> 19 | Ordinary households with 19 members | — | 0 | `0`, `3`, `1` |
| `hh_size_20` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 20 | Ménages ayant des membres -> 20 | Ordinary households with 20 members | — | 0 | `0`, `1`, `131` |
| `hh_size_21` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 21 | Ménages ayant des membres -> 21 | Ordinary households with 21 members | — | 0 | `0`, `62`, `12` |
| `hh_size_22` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 22 | Ménages ayant des membres -> 22 | Ordinary households with 22 members | — | 0 | `0`, `1`, `46` |
| `hh_size_23` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 23 | Ménages ayant des membres -> 23 | Ordinary households with 23 members | — | 0 | `0`, `38`, `7` |
| `hh_size_24` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 24 | Ménages ayant des membres -> 24 | Ordinary households with 24 members | — | 0 | `0`, `1`, `23` |
| `hh_size_25` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 25 | Ménages ayant des membres -> 25 | Ordinary households with 25 members | — | 0 | `0`, `13`, `2` |
| `hh_size_26` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 26 | Ménages ayant des membres -> 26 | Ordinary households with 26 members | — | 0 | `0`, `9`, `1` |
| `hh_size_27` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 27 | Ménages ayant des membres -> 27 | Ordinary households with 27 members | — | 0 | `0`, `1`, `9` |
| `hh_size_28` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 28 | Ménages ayant des membres -> 28 | Ordinary households with 28 members | — | 0 | `0`, `3`, `1` |
| `hh_size_29` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 29 | Ménages ayant des membres -> 29 | Ordinary households with 29 members | — | 0 | `0`, `2` |
| `hh_size_30` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 30 | Ménages ayant des membres -> 30 | Ordinary households with 30 members | — | 0 | `0`, `4`, `2` |
| `hh_size_31_plus` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 31 и повече | Ménages ayant des membres -> 31 et plus | Ordinary households with 31 and more members | — | 0 | `2`, `0`, `1` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010001323` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 2-5` |

### 11. `datasets/02_censuses_and_surveys/tables/economy_01_industry_encouraged_1904.csv` (`10` rows × `35` columns)
- **Standalone Codebook:** [`economy_01_industry_encouraged_1904_codebook.md`](codebooks/02_censuses_and_surveys/economy_01_industry_encouraged_1904_codebook.md) | **BG Title:** Таблица I. Пласиранъ въ земя, сгради, инсталации и машини капиталъ *). | **FR Title:** Tableau 1. Capital placé en terrain, bâtiments, installations et machines *).

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | — | Survey reference year (1904) | — | 0 | `1904` |
| `industry_code` | string | `nominal` | `structural_key` | Означение на индустриитѣ (I., II., III.) | Désignation des industries (I., II., III.) | Industry group Roman numeral code | — | 0 | `I`, `II`, `III` |
| `industry_bg` | string | `nominal` | `structural_key` | Означение на индустриитѣ | Désignation des industries | Designation of industries in Bulgarian | — | 0 | `Минни индустрии`, `Метални индустрии`, `Керамически индустрии` |
| `industry_en` | string | `nominal` | `structural_key` | Означение на индустриитѣ | Désignation des industries | Designation of industries in English | — | 0 | `Mining industries`, `Metal industries`, `Ceramic industries` |
| `establishments` | integer | `scale` | `printed_primary` | Брой на заведенията | Nombre des établissements | Number of establishments | — | 0 | `3`, `8`, `6` |
| `initial_capital_leva` | numeric | `scale` | `printed_agg_rate` | Първоначаленъ капиталъ -> Всичко [лева, ст.] | Capital initial -> Total [frcs, cts] | Initial capital placed in land, buildings, installations and machines, total (leva/francs) | — | 0 | `66750.92`, `191641.84`, `1730237.16` |
| `placed_capital_1904_leva` | numeric | `scale` | `printed_agg_rate` | Вложенъ до 31. XII. 1904 г. капиталъ -> Всичко [лева, ст.] | Capital placé jusqu'au 31. XII. 1904 -> Total [frcs, cts] | Capital placed up to 31 December 1904 in land, buildings, installations and machines, total (leva/francs) | — | 0 | `1463399.68`, `399083.50`, `2490540.39` |
| `inventory_value_1904_leva` | numeric | `scale` | `printed_agg_rate` | Инвентарна стойность на 31. XII. 1904 г. -> Всичко [лева, ст.] | Valeur d'inventaire au 31. XII. 1904 -> Total [frcs, cts] | Inventory value on 31 December 1904 of land, buildings, installations and machines, total (leva/francs) | — | 0 | `774077.52`, `369698.34`, `1926898.87` |
| `admin_tech_male` | integer | `scale` | `printed_primary` | — | — | Administrative and technical personnel, males | — | 0 | `72`, `28`, `37` |
| `admin_tech_female` | integer | `scale` | `printed_primary` | — | — | Administrative and technical personnel, females | — | 0 | `0`, `1`, `3` |
| `admin_tech_total` | integer | `scale` | `printed_agg_rate` | — | — | Administrative and technical personnel, total | — | 0 | `72`, `28`, `37` |
| `workers_male` | integer | `scale` | `printed_primary` | — | — | Workers, males | — | 0 | `1347`, `238`, `170` |
| `workers_female` | integer | `scale` | `printed_primary` | — | — | Workers, females | — | 0 | `0`, `65`, `106` |
| `workers_total` | integer | `scale` | `printed_agg_rate` | — | — | Workers, total | — | 0 | `1347`, `238`, `170` |
| `personnel_total` | integer | `scale` | `printed_agg_rate` | — | — | Total personnel | — | 0 | `1419`, `266`, `207` |
| `establishments_with_motors` | integer | `scale` | `printed_primary` | — | — | Establishments equipped with motors | — | 0 | `2`, `6`, `5` |
| `motors_steam_stationary_n` | integer | `scale` | `printed_primary` | — | — | Stationary steam motors, number | — | 0 | `2`, `4`, `3` |
| `motors_steam_stationary_hp` | numeric | `scale` | `printed_primary` | — | — | Stationary steam motors, horsepower | — | 0 | `70.0`, `22.0`, `142.0` |
| `motors_locomobiles_n` | integer | `scale` | `printed_primary` | — | — | Locomobile steam engines, number | — | 0 | `0`, `1`, `7` |
| `motors_locomobiles_hp` | numeric | `scale` | `printed_primary` | — | — | Locomobile steam engines, horsepower | — | 0 | `0.0`, `3.0`, `64.0` |
| `motors_turbines_n` | integer | `scale` | `printed_primary` | — | — | Turbine motors, number | — | 0 | `0`, `9`, `7` |
| `motors_turbines_hp` | numeric | `scale` | `printed_primary` | — | — | Turbine motors, horsepower | — | 0 | `0.0`, `321.0`, `182.0` |
| `motors_waterwheels_n` | integer | `scale` | `printed_primary` | — | — | Waterwheel motors, number | — | 0 | `0`, `11`, `4` |
| `motors_waterwheels_hp` | numeric | `scale` | `printed_primary` | — | — | Waterwheel motors, horsepower | — | 0 | `0.0`, `29.0`, `65.0` |
| `motors_oil_benzine_n` | integer | `scale` | `printed_primary` | — | — | Oil and benzine motors, number | — | 0 | `0`, `2`, `1` |
| `motors_oil_benzine_hp` | numeric | `scale` | `printed_primary` | — | — | Oil and benzine motors, horsepower | — | 0 | `0.0`, `16.0`, `3.0` |
| `motors_electric_n` | integer | `scale` | `printed_primary` | — | — | Electric motors, number | — | 0 | `1`, `0`, `4` |
| `motors_electric_hp` | numeric | `scale` | `printed_primary` | — | — | Electric motors, horsepower | — | 0 | `1.25`, `2.0`, `0.0` |
| `motors_other_n` | integer | `scale` | `printed_primary` | — | — | Other motors, number | — | 0 | `0`, `1`, `4` |
| `motors_other_hp` | numeric | `scale` | `printed_primary` | — | — | Other motors, horsepower | — | 0 | `0.0`, `12.0`, `7.0` |
| `motors_total_n` | integer | `scale` | `printed_agg_rate` | — | — | Total motors, number | — | 0 | `3`, `8`, `11` |
| `motors_total_hp` | numeric | `scale` | `printed_agg_rate` | — | — | Total motors, horsepower | — | 0 | `71.25`, `43.0`, `218.0` |
| `annual_production_value_1904_leva` | numeric | `scale` | `printed_primary` | — | — | Annual production value in 1904 (leva) | — | 0 | `1367924.29`, `502287.19`, `440390.20` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010000255` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 2-5, 10-13, 26-29, 42-45` |

### 12. `datasets/02_censuses_and_surveys/tables/economy_02_establishments_census_1926.csv` (`23` rows × `32` columns)
- **Standalone Codebook:** [`economy_02_establishments_census_1926_codebook.md`](codebooks/02_censuses_and_surveys/economy_02_establishments_census_1926_codebook.md) | **BG Title:** — (crops hit front matter pp. LII-LIX and p. 7; pp. 34-49 not on provided crops) | **FR Title:** — (crops hit pp. LII-LIX and p. 7; pp. 34-49 not on provided crops)

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | — | Establishments census year (1926) | — | 0 | `1926` |
| `division_code` | string | `nominal` | `structural_key` | — | — | Economic division letter code | — | 0 | `A`, `B`, `C` |
| `division_en` | string | `nominal` | `structural_key` | — | — | Economic division name in English | — | 0 | `Non-agricultural horticultur...`, `Mining, quarrying and saltwo...`, `Industry and handicrafts` |
| `class_code` | string | `nominal` | `structural_key` | — | — | Industry class code | — | 0 | `Div_A`, `Div_B`, `I` |
| `branch_bg` | string | `nominal` | `structural_key` | — | Branches économiques (chapitres, classes et espèces selon la nomenclature) | Economic branch in Bulgarian | — | 0 | `Неземеделско градинарство и ...`, `Добиване минерални вещества ...`, `Текстилна индустрия` |
| `branch_en` | string | `nominal` | `structural_key` | — | Branches économiques (chapitres, classes et espèces selon la nomenclature) | Economic branch in English | — | 0 | `Non-agricultural horticultur...`, `Mining, quarrying and saltwo...`, `Textile industry` |
| `establishments_total` | integer | `scale` | `printed_agg_rate` | заведения | établissements | Total establishments | — | 0 | `4346`, `499`, `9768` |
| `employed_male` | integer | `scale` | `printed_primary` | — | — | Occupied persons, males | — | 0 | `6663`, `7202`, `10412` |
| `employed_female` | integer | `scale` | `printed_primary` | — | — | Occupied persons, females | — | 0 | `1342`, `66`, `12772` |
| `employed_total` | integer | `scale` | `printed_agg_rate` | заети лица | pers. occupées | Total occupied persons | — | 0 | `8005`, `7268`, `23184` |
| `owners_male` | integer | `scale` | `printed_primary` | — | — | Owners, males | — | 0 | `3474`, `253`, `3551` |
| `owners_female` | integer | `scale` | `printed_primary` | — | — | Owners, females | — | 0 | `81`, `14`, `3767` |
| `coop_members_male` | integer | `scale` | `printed_primary` | — | — | Cooperative members, males | — | 0 | `253`, `6`, `30` |
| `coop_members_female` | integer | `scale` | `printed_primary` | — | — | Cooperative members, females | — | 0 | `0`, `4`, `1` |
| `directors_male` | integer | `scale` | `printed_primary` | — | — | Directors, males | — | 0 | `44`, `54`, `172` |
| `directors_female` | integer | `scale` | `printed_primary` | — | — | Directors, females | — | 0 | `1`, `0`, `14` |
| `clerical_male` | integer | `scale` | `printed_primary` | — | — | Clerical employees, males | — | 0 | `36`, `212`, `329` |
| `clerical_female` | integer | `scale` | `printed_primary` | — | — | Clerical employees, females | — | 0 | `1`, `3`, `50` |
| `technical_male` | integer | `scale` | `printed_primary` | — | — | Technical employees, males | — | 0 | `16`, `305`, `384` |
| `technical_female` | integer | `scale` | `printed_primary` | — | — | Technical employees, females | — | 0 | `0`, `27`, `1` |
| `workers_male` | integer | `scale` | `printed_primary` | — | — | Workers, males | — | 0 | `1805`, `6329`, `5289` |
| `workers_female` | integer | `scale` | `printed_primary` | — | — | Workers, females | — | 0 | `110`, `41`, `7975` |
| `family_members_male` | integer | `scale` | `printed_primary` | — | — | Assisting family members, males | — | 0 | `1035`, `43`, `657` |
| `family_members_female` | integer | `scale` | `printed_primary` | — | — | Assisting family members, females | — | 0 | `1149`, `8`, `935` |
| `rural_establishments` | integer | `scale` | `printed_primary` | Отъ тѣхъ въ селата на Царството -> заведения | Dont dans les villages du Royaume -> établissements | Establishments in villages of the Kingdom | — | 0 | `2800`, `239`, `5740` |
| `rural_employed_male` | integer | `scale` | `printed_primary` | — | — | Occupied persons in villages, males | — | 0 | `3506`, `6782`, `3460` |
| `rural_employed_female` | integer | `scale` | `printed_primary` | — | — | Occupied persons in villages, females | — | 0 | `897`, `56`, `3427` |
| `rural_employed_total` | integer | `scale` | `printed_agg_rate` | Отъ тѣхъ въ селата на Царството -> заети лица | Dont dans les villages du Royaume -> pers. occupées | Total occupied persons in villages of the Kingdom | — | 0 | `4403`, `6838`, `6887` |
| `urban_establishments` | integer | `scale` | `curator_derived` | — | — | Establishments in cities/towns (Kingdom total minus villages) [D1: kingdom_establishments - rural_establishments (exact exhaustive archival margin reconstruction)] | — | 0 | `1546`, `260`, `4028` |
| `urban_employed_total` | integer | `scale` | `curator_derived` | — | — | Total occupied persons in cities/towns (Kingdom total minus villages) [D1: kingdom_employed_total - rural_employed_total (exact exhaustive archival margin reconstruction)] | — | 0 | `3602`, `430`, `16297` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010000921` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 34-49` |

### 13. `datasets/02_censuses_and_surveys/tables/economy_03_land_ownership_1897_1908.csv` (`76` rows × `11` columns)
- **Standalone Codebook:** [`economy_03_land_ownership_1897_1908_codebook.md`](codebooks/02_censuses_and_surveys/economy_03_land_ownership_1897_1908_codebook.md) | **BG Title:** 1. Експлоатируема земя прѣзъ 1897 и 1908 год., по категории земи. / 3. Експлоатируема земя прѣзъ 1897 и 1908 год. по категории притежания — | **FR Title:** 1. Terres exploitées pendant les années 1897 et 1908, par catégories de terres.

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | 0 | `A_private_holdings_by_size`, `B_kingdom_surface_by_ownersh...`, `C_exploited_land_by_use` |
| `year` | integer | `scale` | `structural_key` | 1897 / 1908 | 1897 / 1908 | Land ownership survey year | — | 0 | `1897`, `1908` |
| `category_bg` | string | `nominal` | `structural_key` | Категории земи / Категории притежания | Catégorie de terres | Land, ownership, or holding-size category in Bulgarian | Footnote 1 (p. 3): 'Ниви / Champs' includes vegetable gardens ('Тукъ влизатъ и градинитѣ съ зеленчукъ — Y compris aussi les jardins potagers.'); Footnote 2 (p. 3): 'Други / Autres' includes marshes, islands, swamps, saltworks, nurseries and other lands ('Тукъ влизатъ: сълзинитѣ, островитѣ, блатата, солницитѣ, разсадницитѣ и други земи — Y compris les marécages, les îles, les marais, les salines, les pépinières et autres terres.') (NSI010000441, p. 3). | 0 | `5 и по-малко декари`, `От 5 до 10 декари`, `От 10 до 20 декари` |
| `category_en` | string | `nominal` | `structural_key` | Категории земи / Категории притежания | Catégorie de terres | Land, ownership, or holding-size category in English | — | 0 | `Up to 5 decares`, `5 to 10 decares`, `10 to 20 decares` |
| `holdings_total` | integer | `scale` | `printed_agg_rate` | — | — | Total number of holdings | — | 40 | `166765`, `180304`, `90508` |
| `holdings_local` | integer | `scale` | `printed_primary` | — | — | Holdings owned by local inhabitants | — | 40 | `65870`, `73609`, `37256` |
| `holdings_non_local` | integer | `scale` | `printed_primary` | — | — | Holdings owned by non-local inhabitants | — | 40 | `100895`, `106695`, `53252` |
| `parcels` | integer | `scale` | `printed_primary` | Парчета | Parcelles | Number of parcels | — | 24 | `248129`, `265626`, `247229` |
| `area_decares` | numeric | `scale` | `printed_primary` | Декари / декари | Décares / décares | Land area in decares | — | 0 | `416514.5`, `462317.4`, `672997.5` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010000441` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page reference | — | 0 | `p. 4`, `p. 3` |

### 14. `datasets/02_censuses_and_surveys/tables/economy_04_farm_tenure_machinery_1926_1934.csv` (`66` rows × `52` columns)
- **Standalone Codebook:** [`economy_04_farm_tenure_machinery_1926_1934_codebook.md`](codebooks/02_censuses_and_surveys/economy_04_farm_tenure_machinery_1926_1934_codebook.md) | **BG Title:** — (crops show front-matter pp. XX, XXI, XXX, XXXI; data pp. 2-4, 8-9, 12-13 not on provided crops) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | ПРЕБРОЯВАНЕ НА 31. XII. 1934 | — | Agricultural census year | — | 0 | `1926`, `1934` |
| `settlement_type` | string | `nominal` | `structural_key` | — | — | Settlement type (urban vs rural) | — | 0 | `Urban`, `Rural` |
| `size_bracket_bg` | string | `nominal` | `structural_key` | — | — | Farm size bracket in Bulgarian (decares) | — | 0 | `До 10 декари`, `10 - 20 декари`, `20 - 30 декари` |
| `size_bracket_en` | string | `nominal` | `structural_key` | — | — | Farm size bracket in English (decares) | — | 0 | `Up to 10 decares`, `10 to 20 decares`, `20 to 30 decares` |
| `farms_total` | integer | `scale` | `printed_agg_rate` | — | — | Total number of agricultural holdings | — | 0 | `40076`, `14281`, `7892` |
| `parcels_total` | integer | `scale` | `printed_agg_rate` | парчета | — | Total number of parcels | — | 34 | `85171`, `70561`, `53316` |
| `exploited_area_decares` | numeric | `scale` | `printed_agg_rate` | стопанисвана земя (decares) | terres exploitées | Exploited area in decares | — | 0 | `165273.1`, `198227.5`, `189439.9` |
| `cultivated_area_decares` | numeric | `scale` | `printed_agg_rate` | — | — | Cultivated area in decares | — | 0 | `149651.0`, `179373.5`, `172229.4` |
| `arable_decares` | numeric | `scale` | `printed_primary` | Ниви (вкл. люцерна и пр.) | — | Arable land in decares | — | 34 | `64537.8`, `126286.3`, `129358.5` |
| `vegetable_gardens_decares` | numeric | `scale` | `printed_primary` | Градини зеленчукови | jardins potagers | Vegetable gardens in decares | — | 34 | `4101.6`, `6353.1`, `4657.3` |
| `vineyards_decares` | numeric | `scale` | `printed_primary` | Лозя | — | Vineyards in decares | — | 34 | `75877.1`, `40719.6`, `22114.6` |
| `orchards_decares` | numeric | `scale` | `printed_primary` | — | — | Orchards in decares | — | 34 | `4923.4`, `5036.1`, `3532.2` |
| `mulberry_decares` | numeric | `scale` | `printed_primary` | — | jardins de mûriers | Mulberry gardens in decares | — | 34 | `1770.0`, `1907.9`, `1413.3` |
| `rose_gardens_decares` | numeric | `scale` | `printed_primary` | — | roseraies | Rose gardens in decares | — | 34 | `1017.9`, `1203.6`, `835.2` |
| `meadows_decares` | numeric | `scale` | `printed_primary` | Ливади | — | Meadows in decares | — | 34 | `7835.8`, `19152.8`, `20718.4` |
| `uncultivated_area_decares` | numeric | `scale` | `printed_agg_rate` | — | — | Uncultivated area in decares | — | 34 | `11814.4`, `17960.6`, `16211.7` |
| `pastures_decares` | numeric | `scale` | `printed_primary` | — | — | Pastures in decares | — | 34 | `881.7`, `2122.7`, `1678.7` |
| `forests_decares` | numeric | `scale` | `printed_primary` | — | — | Forests in decares | — | 34 | `4138.2`, `9944.3`, `10695.8` |
| `wasteland_decares` | numeric | `scale` | `printed_primary` | — | — | Wasteland and uncultivated land in decares | — | 34 | `6662.3`, `5770.4`, `3671.9` |
| `other_uncultivated_decares` | numeric | `scale` | `printed_primary` | — | — | Other uncultivated land in decares | — | 34 | `132.2`, `123.2`, `165.3` |
| `farms_own_only` | integer | `scale` | `printed_primary` | — | — | Holdings with own land only | — | 0 | `35266`, `11546`, `6064` |
| `farms_own_ge50pct` | integer | `scale` | `printed_primary` | — | — | Holdings with own land 50% or more | — | 0 | `736`, `1031`, `861` |
| `farms_own_lt50pct` | integer | `scale` | `printed_primary` | — | — | Holdings with own land less than 50% | — | 0 | `548`, `596`, `440` |
| `farms_rented_only` | integer | `scale` | `printed_primary` | — | — | Holdings with rented land only | — | 0 | `3526`, `1108`, `527` |
| `own_land_decares` | numeric | `scale` | `printed_primary` | — | — | Own land area in decares | — | 0 | `145601.3`, `173533.8`, `163693.8` |
| `rented_land_decares` | numeric | `scale` | `printed_primary` | — | — | Rented land area in decares | — | 0 | `19671.8`, `24693.7`, `25746.1` |
| `own_acquired_inheritance_decares` | numeric | `scale` | `printed_primary` | — | — | Own land acquired by inheritance in decares | — | 32 | `85142.9`, `110180.9`, `108762.4` |
| `own_acquired_purchase_decares` | numeric | `scale` | `printed_primary` | — | — | Own land acquired by purchase in decares | — | 32 | `54054.0`, `55158.0`, `46203.0` |
| `own_acquired_other_decares` | numeric | `scale` | `printed_primary` | — | — | Own land acquired by other means in decares | — | 32 | `6404.4`, `8194.9`, `8728.4` |
| `farms_leasing_out` | integer | `scale` | `printed_primary` | — | — | Holdings leasing out land | — | 34 | `7146`, `2870`, `1367` |
| `leased_out_decares` | numeric | `scale` | `printed_primary` | — | — | Land leased out in decares | — | 34 | `147827.2`, `60619.0`, `36268.2` |
| `mach_wooden_ards` | integer | `scale` | `printed_primary` | — | — | Wooden ards (ralo), count | — | 32 | `1182`, `2538`, `2629` |
| `mach_wooden_plows_trupitsi` | integer | `scale` | `printed_primary` | — | — | Wooden plows (trupitsi), count | — | 32 | `132`, `343`, `412` |
| `mach_iron_plows` | integer | `scale` | `printed_primary` | — | — | Iron plows, count | — | 32 | `522`, `1405`, `1784` |
| `mach_tractors` | integer | `scale` | `printed_primary` | — | — | Tractors, count | — | 32 | `3`, `0`, `1` |
| `mach_cultivators` | integer | `scale` | `printed_primary` | — | — | Cultivators, count | — | 32 | `16`, `22`, `40` |
| `mach_harrows` | integer | `scale` | `printed_primary` | — | — | Harrows, count | — | 32 | `29`, `93`, `142` |
| `mach_rollers` | integer | `scale` | `printed_primary` | — | — | Rollers, count | — | 32 | `5`, `3`, `7` |
| `mach_seeders` | integer | `scale` | `printed_primary` | — | — | Seed drills, count | — | 32 | `1`, `0`, `3` |
| `mach_mowers` | integer | `scale` | `printed_primary` | — | — | Mowers, count | — | 32 | `1`, `2`, `0` |
| `mach_hay_rakes` | integer | `scale` | `printed_primary` | — | — | Hay rakes, count | — | 32 | `0`, `4`, `2` |
| `mach_harvesters` | integer | `scale` | `printed_primary` | — | — | Harvesters/reapers, count | — | 32 | `3`, `8`, `9` |
| `mach_threshers` | integer | `scale` | `printed_primary` | — | — | Threshing machines, count | — | 32 | `18`, `9`, `17` |
| `mach_threshing_sledges_dikani` | integer | `scale` | `printed_primary` | — | — | Threshing sledges (dikani), count | — | 32 | `132`, `576`, `896` |
| `mach_winnowers` | integer | `scale` | `printed_primary` | — | — | Winnowers, count | — | 32 | `24`, `85`, `133` |
| `mach_trieurs` | integer | `scale` | `printed_primary` | — | — | Grain sorters (trieurs), count | — | 32 | `30`, `21`, `16` |
| `mach_corn_shellers` | integer | `scale` | `printed_primary` | — | — | Corn shellers, count | — | 32 | `44`, `51`, `58` |
| `mach_cream_separators` | integer | `scale` | `printed_primary` | — | — | Cream separators, count | — | 32 | `60`, `68`, `45` |
| `mach_sprayers` | integer | `scale` | `printed_primary` | — | — | Vineyard sprayers, count | — | 32 | `4079`, `2516`, `1547` |
| `mach_other` | integer | `scale` | `printed_primary` | — | — | Other agricultural machinery and implements, count | — | 32 | `19`, `13`, `12` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010001058`, `NSI010001387` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 3, 12-13`, `pp. 2-4, 8-9` |

### 15. `datasets/02_censuses_and_surveys/tables/economy_05_cooperatives_1890_1942.csv` (`24` rows × `38` columns)
- **Standalone Codebook:** [`economy_05_cooperatives_1890_1942_codebook.md`](codebooks/02_censuses_and_surveys/economy_05_cooperatives_1890_1942_codebook.md) | **BG Title:** — (crops show pp. 18, 19, 22, 27; Table 1 pp. 2-11 not on provided crops) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | 1941 / 1942 | 1941 / 1942 | Survey reference year (1941 or 1942) | — | 0 | `1941`, `1942` |
| `sector_code` | integer | `nominal` | `structural_key` | — | — | Cooperative sector code | — | 0 | `01`, `02`, `03` |
| `sector_bg` | string | `nominal` | `structural_key` | Видове сдружения | Espèces de coopératives | Cooperative sector/type in Bulgarian | — | 0 | `Сдружения в областта на прои...`, `Сдружения в областта на търг...`, `Сдружения в областта на кред...` |
| `sector_en` | string | `nominal` | `structural_key` | Видове сдружения | Espèces de coopératives | Cooperative sector/type in English | — | 0 | `Production cooperatives`, `Commerce and consumer cooper...`, `Credit cooperatives` |
| `settlement_type` | string | `nominal` | `structural_key` | Местонахождение на сдружението (градове / села) | Siège des coopératives (villes / villages) | Seat of the cooperative (cities/towns vs villages) | — | 0 | `Urban`, `Rural` |
| `coops_active` | integer | `scale` | `printed_primary` | — | — | Active cooperatives | — | 0 | `282`, `619`, `277` |
| `coops_inactive` | integer | `scale` | `printed_primary` | — | — | Inactive cooperatives | — | 0 | `91`, `216`, `86` |
| `coops_merged` | integer | `scale` | `printed_primary` | — | — | Merged cooperatives | — | 0 | `27`, `42`, `28` |
| `coops_permanently_closed` | integer | `scale` | `printed_primary` | — | — | Permanently closed/dissolved cooperatives | — | 0 | `631`, `252`, `660` |
| `coops_total_registered` | integer | `scale` | `printed_agg_rate` | — | — | Total registered cooperatives | — | 0 | `1031`, `1129`, `1051` |
| `coops_transferred_from_other` | integer | `scale` | `printed_primary` | — | — | Cooperatives transferred from other categories | — | 0 | `42`, `29`, `46` |
| `coops_transferred_to_other` | integer | `scale` | `printed_primary` | — | — | Cooperatives transferred to other categories | — | 0 | `76`, `21`, `80` |
| `founded_1890_1900` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1890-1900 | — | 0 | `0`, `7`, `1` |
| `founded_1901_1905` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1901-1905 | — | 0 | `7`, `2`, `13` |
| `founded_1906_1910` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1906-1910 | — | 0 | `27`, `15`, `14` |
| `founded_1911_1915` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1911-1915 | — | 0 | `49`, `26`, `50` |
| `founded_1916_1920` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1916-1920 | — | 0 | `161`, `68`, `159` |
| `founded_1921_1925` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1921-1925 | — | 0 | `286`, `196`, `288` |
| `founded_1926_1930` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1926-1930 | — | 0 | `149`, `196`, `151` |
| `founded_1931_1935` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1931-1935 | — | 0 | `197`, `234`, `235` |
| `founded_1936_1940` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1936-1940 | — | 0 | `177`, `353`, `176` |
| `founded_1941` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1941 | — | 0 | `12`, `31`, `14` |
| `founded_1942` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1942 | — | 0 | `0`, `16`, `25` |
| `founded_total` | integer | `scale` | `printed_agg_rate` | — | — | Total cooperatives founded across all cohorts | — | 0 | `1065`, `1121`, `1085` |
| `active_founded_1890_1900` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1890-1900 | — | 0 | `0`, `3`, `9` |
| `active_founded_1901_1905` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1901-1905 | — | 0 | `3`, `0`, `107` |
| `active_founded_1906_1910` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1906-1910 | — | 0 | `1`, `4`, `3` |
| `active_founded_1911_1915` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1911-1915 | — | 0 | `6`, `13`, `5` |
| `active_founded_1916_1920` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1916-1920 | — | 0 | `28`, `20`, `39` |
| `active_founded_1921_1925` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1921-1925 | — | 0 | `62`, `93`, `59` |
| `active_founded_1926_1930` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1926-1930 | — | 0 | `36`, `107`, `101` |
| `active_founded_1931_1935` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1931-1935 | — | 0 | `62`, `158`, `58` |
| `active_founded_1936_1940` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1936-1940 | — | 0 | `80`, `217`, `68` |
| `active_founded_1941` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1941 | — | 0 | `4`, `7`, `12` |
| `active_founded_1942` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1942 | — | 0 | `0`, `7`, `10` |
| `active_cohorts_total` | integer | `scale` | `printed_agg_rate` | — | — | Total active cooperatives across all cohorts | — | 0 | `282`, `619`, `277` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010001497` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 2-11` |

### 16. `datasets/02_censuses_and_surveys/tables/households_01_budgets_3_classes_1925.csv` (`1617` rows × `12` columns)
- **Standalone Codebook:** [`households_01_budgets_3_classes_1925_codebook.md`](codebooks/02_censuses_and_surveys/households_01_budgets_3_classes_1925_codebook.md) | **BG Title:** ДОМАКИНСКИ БЮДЖЕТИ — АНКЕТА ВЪРХУ СЕМЕЙНИТѢ ПРИХОДИ И РАЗХОДИ НА ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА ПРЕЗЪ МАРТЪ 1925 ГОД. (cover page fallback; data pages not on crop) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | ПРЕЗЪ МАРТЪ 1925 ГОД. | — | Survey year (1925) | — | 0 | `1925` |
| `month` | string | `nominal` | `structural_key` | ПРЕЗЪ МАРТЪ 1925 ГОД. | — | Survey month (March) | — | 0 | `March` |
| `social_class_bg` | string | `nominal` | `structural_key` | ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА | — | Household social class in Bulgarian | — | 0 | `Чиновници`, `Занаятчии`, `Работници` |
| `social_class_en` | string | `nominal` | `structural_key` | ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА | — | Household social class in English | — | 0 | `Civil Servants`, `Artisans`, `Workers` |
| `expenditure_bracket_bg` | string | `nominal` | `structural_key` | — | — | Monthly expenditure bracket in Bulgarian (leva) | — | 0 | `По-малко от 3,000 лв.`, `3,000-4,000 лв.`, `4,000-5,000 лв.` |
| `expenditure_bracket_en` | string | `nominal` | `structural_key` | — | — | Monthly expenditure bracket in English (leva) | — | 0 | `Under 3,000 leva`, `3,000-4,000 leva`, `4,000-5,000 leva` |
| `category_group` | string | `nominal` | `structural_key` | — | — | Expenditure category group | — | 0 | `Food_Drink_Tobacco`, `Clothing_Housing_Other` |
| `item_bg` | string | `nominal` | `structural_key` | — | — | Expenditure item in Bulgarian | — | 0 | `Хляб`, `Брашно`, `Макарони, фиде и др.` |
| `item_en` | string | `nominal` | `structural_key` | — | — | Expenditure item in English | — | 0 | `Bread`, `Flour`, `Macaroni, vermicelli, etc.` |
| `monthly_leva_per_household` | integer | `scale` | `printed_agg_rate` | — | — | Monthly expenditure per household in leva | — | 0 | `982`, `3`, `2` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010014065` |
| `source_page` | string | `nominal` | `structural_key` | — | — | Source page reference | — | 0 | `p. 156`, `p. 190`, `p. 230` |

### 17. `datasets/02_censuses_and_surveys/tables/housing_01_urban_materials_utilities_1934.csv` (`132` rows × `11` columns)
- **Standalone Codebook:** [`housing_01_urban_materials_utilities_1934_codebook.md`](codebooks/02_censuses_and_surveys/housing_01_urban_materials_utilities_1934_codebook.md) | **BG Title:** 1. Брой на сградитѣ по начинъ на използуването — по околии — | **FR Title:** Nombre des bâtiments d'après le mode d'utilisation — par arrondissements / Nombre des bâtiments par étages, d'après les années de construction et le mode d'utilisation / Nombre des bâtiments par étages, matériaux des murs extérieurs et mode d'utilisation

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Преброяване на сградитѣ — 1934 | Recensement des bâtiments — 1934 | Buildings census year (1934) | — | 0 | `1934` |
| `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | 0 | `A_kingdom_buildings_by_use`, `B_urban_construction_era`, `C_urban_wall_materials` |
| `scope` | string | `nominal` | `structural_key` | въ града / въ селата / Общо | dans la ville / dans les villages / Total | Settlement scope (urban vs rural) | — | 0 | `Urban`, `Rural` |
| `stories_group` | string | `nominal` | `structural_key` | — | Bâtiments d'après le nombre des étages (D'un étage / De deux étages / De trois étages et plus / Total) | Buildings by number of stories | — | 0 | `All stories`, `1 story`, `2 stories` |
| `attribute_domain` | string | `nominal` | `structural_key` | — | — | Building attribute domain | — | 0 | `Building_Use`, `Construction_Era`, `Wall_Material` |
| `category_bg` | string | `nominal` | `structural_key` | Жилищни сгради -> само за живѣене (обикновени кѫщи / други сгради за живеене / обслужващи домакинството) / Нежилищни сгради / отъ камъкъ, отъ тухли... | Bâtiments destinés à l'habitation -> seulement pour habitation (maisons ordinaires / autres bâtiments d'habitation / utilisés par le ménage) / Bâtiments non destinés à l'habitation / matériaux des murs extérieurs | Building use, construction era, or exterior wall material category in Bulgarian | — | 0 | `Жилищни — обикновени къщи`, `Жилищни — други сгради за жи...`, `Жилищни — обслужващи домакин...` |
| `category_en` | string | `nominal` | `structural_key` | Жилищни сгради / Нежилищни сгради | Bâtiments destinés à l'habitation / Bâtiments non destinés à l'habitation | Building use, construction era, or exterior wall material category in English | — | 0 | `Residential only — ordinary ...`, `Residential only — other dwe...`, `Residential only — household...` |
| `value` | integer | `scale` | `printed_primary` | Брой на сградитѣ / всичко | Nombre des bâtiments / total | Count of buildings, dwellings, or rooms | — | 0 | `211255`, `2327`, `18720` |
| `unit` | string | `nominal` | `structural_key` | — | — | Measurement unit (buildings, dwellings, or rooms) | — | 0 | `buildings`, `dwellings`, `rooms` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010007969` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page reference | — | 0 | `pp. 8-9`, `p. 63`, `p. 147` |

### 18. `datasets/02_censuses_and_surveys/tables/justice_01_convicted_comparative_1910_1929.csv` (`636` rows × `12` columns)
- **Standalone Codebook:** [`justice_01_convicted_comparative_1910_1929_codebook.md`](codebooks/02_censuses_and_surveys/justice_01_convicted_comparative_1910_1929_codebook.md) | **BG Title:** 6. Безусловно осждени и условно осждени лица по окржзи, гдето сж извършени престжпленията — I. Абсолютни числа — | **FR Title:** 6. Individus condamnés avec ou sans sursis, par départements où les crimes et délits ont été commis — Chiffres absolus

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | 0 | `A_offenses_by_crime_category`, `B_convicted_by_education`, `C_convicted_by_religion` |
| `year` | integer | `scale` | `structural_key` | 1910, 1911, 1920 ... 1929 | 1910, 1911, 1920 ... 1929 | Judicial year in which cases were concluded | — | 0 | `1910`, `1911`, `1920` |
| `legal_basis` | string | `nominal` | `structural_key` | А. По наказателния законъ / В. По специалнитѣ закони — | D'après le Code pénal / D'après les lois spéciales | Legal basis (Penal Code, Special Laws, or Total) | Contraventions ('нарушения / infractions') and military/special courts are excluded from the compiled statistics (NSI010000985, p. VI). | 0 | `Penal Code`, `Special Laws`, `Total (Penal Code + Special ...` |
| `unit` | string | `nominal` | `structural_key` | — | — | Statistical unit (offenses/facts vs convicted persons) | Two fundamental units: (1) 'деяние / fait' — each punishable fact brought before the courts and recognized by final judgment as a crime or delict ('престжпление / crime ou délit'); (2) 'обвиняемо лице — осждено лице / personne inculpée ou condamnée' — counted once per separate case, so counts of persons differ from counts of judgments when one person is tried in multiple cases (NSI010000985, pp. VI-VII). | 0 | `offenses`, `convicted_persons` |
| `category_bg` | string | `nominal` | `structural_key` | Престъпления противъ държавата, обществения редъ и религията / Престжпления противъ личностьта / Престжпления противъ имота / Престжпления по служба | Crimes et délits contre l'Etat, l'ordre public et la religion / Crimes et délits contre les personnes / Crimes et délits contre les biens / Crimes et délits commis dans l'exercice d'une fonction | Crime category, education, religion, or penalty category in Bulgarian | — | 0 | `Престъпления против държават...`, `Престъпления против личностт...`, `Престъпления против имота` |
| `category_en` | string | `nominal` | `structural_key` | Престъпления противъ държавата, обществения редъ и религията / Престжпления противъ личностьта / Престжпления противъ имота / Престжпления по служба | Crimes et délits contre l'Etat, l'ordre public et la religion / Crimes et délits contre les personnes / Crimes et délits contre les biens / Crimes et délits commis dans l'exercice d'une fonction | Crime category, education, religion, or penalty category in English | — | 0 | `Crimes against the state, pu...`, `Crimes against persons`, `Crimes against property` |
| `males` | integer | `scale` | `printed_primary` | — | — | Offenses or convicted persons, males | — | 96 | `3361`, `4385`, `1034` |
| `females` | integer | `scale` | `printed_primary` | — | — | Offenses or convicted persons, females | — | 96 | `737`, `132`, `36` |
| `total` | integer | `scale` | `printed_agg_rate` | Всичко | Total | Total offenses or convicted persons | — | 0 | `481`, `3776`, `4436` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010000985` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 4-5`, `pp. 18-19`, `pp. 40-41` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator errata and diplomatic note | — | 623 | `Diplomatic [QUIRK]: printed ...`, `Corrected per official NSI01...` |

### 19. `datasets/02_censuses_and_surveys/tables/labor_01_industrial_workers_wages_1904_1909.csv` (`74` rows × `42` columns)
- **Standalone Codebook:** [`labor_01_industrial_workers_wages_1904_1909_codebook.md`](codebooks/02_censuses_and_surveys/labor_01_industrial_workers_wages_1904_1909_codebook.md) | **BG Title:** 1. Заведения, работилници, жилища, персоналъ и заплата. (Общъ прѣгледъ) / 11. Работници по грамотность и степень на образование. | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | 0 | `A_industry_workers_wages_lit...`, `B_working_day_hours_distribu...`, `C_daily_wage_bracket_distrib...` |
| `year` | integer | `scale` | `structural_key` | — | — | Industrial survey year | — | 0 | `1909` |
| `ownership_sector` | string | `nominal` | `structural_key` | а) Частни прѣдприятия | — | Ownership sector (Private vs State enterprises) | — | 0 | `Private`, `State` |
| `category_code` | string | `nominal` | `structural_key` | Индустрии (I, II, III...) | — | Industry group Roman numeral code | — | 0 | `I`, `II`, `III` |
| `category_bg` | string | `nominal` | `structural_key` | Индустрии | — | Industry or bracket category in Bulgarian | — | 0 | `Мини и кариери`, `Метални индустрии`, `Керамика` |
| `category_en` | string | `nominal` | `structural_key` | Индустрии | — | Industry or bracket category in English | — | 0 | `Mines and quarries`, `Metal industries`, `Ceramics, brick, cement and ...` |
| `establishments` | integer | `scale` | `printed_primary` | Заведения | — | Establishments | — | 62 | `4`, `16`, `10` |
| `workshops` | integer | `scale` | `printed_primary` | Работилници | — | Workshops | — | 62 | `22`, `97`, `87` |
| `worker_housing_units` | integer | `scale` | `printed_primary` | Жилища за работнически персоналъ | — | Dwellings for worker personnel | — | 62 | `34`, `2`, `105` |
| `workers_male` | integer | `scale` | `printed_primary` | Работнишки персоналъ -> всичко -> м. | — | Worker personnel, total, males | — | 8 | `653`, `887`, `1105` |
| `workers_female` | integer | `scale` | `printed_primary` | Работнишки персоналъ -> всичко -> ж. | — | Worker personnel, total, females | — | 8 | `0`, `4`, `148` |
| `workers_total` | integer | `scale` | `curator_derived` | Работнишки персоналъ -> всичко (м. + ж.; no both-sexes column printed on p. 3 or p. 21) | — | Worker personnel, total (both sexes, male + female) [D1: workers_male + workers_female] | — | 0 | `653`, `891`, `1253` |
| `workers_u15_male` | integer | `scale` | `printed_primary` | — | — | Workers under 15 years of age, males | — | 20 | `3`, `0`, `1` |
| `workers_u15_female` | integer | `scale` | `printed_primary` | — | — | Workers under 15 years of age, females | — | 20 | `19`, `0`, `4` |
| `workers_15p_male` | integer | `scale` | `printed_primary` | — | — | Workers 15 years of age and older, males | — | 20 | `268`, `730`, `19` |
| `workers_15p_female` | integer | `scale` | `printed_primary` | — | — | Workers 15 years of age and older, females | — | 20 | `24`, `0`, `19` |
| `literate_male` | integer | `scale` | `printed_agg_rate` | Грамотни -> Всичко -> м. | — | Literate workers, total, males | — | 62 | `424`, `845`, `673` |
| `literate_female` | integer | `scale` | `printed_agg_rate` | Грамотни -> Всичко -> ж. | — | Literate workers, total, females | — | 62 | `0`, `3`, `78` |
| `illiterate_male` | integer | `scale` | `printed_primary` | Неграмотни -> м. | — | Illiterate workers, males | — | 62 | `229`, `42`, `413` |
| `illiterate_female` | integer | `scale` | `printed_primary` | Неграмотни -> ж. | — | Illiterate workers, females | — | 62 | `0`, `1`, `66` |
| `lit_unspec_male` | integer | `scale` | `printed_primary` | Съ непоказана грамотность -> м. | — | Workers with unspecified literacy, males | — | 62 | `0`, `19`, `31` |
| `lit_unspec_female` | integer | `scale` | `printed_primary` | Съ непоказана грамотность -> ж. | — | Workers with unspecified literacy, females | — | 62 | `0`, `4`, `124` |
| `admin_tech_unpaid_owners_partners` | integer | `scale` | `printed_primary` | Административ. и технич. персоналъ -> безъ заплата стопани и съдружници | — | Administrative and technical personnel: unpaid owners and partners | — | 62 | `2`, `16`, `10` |
| `admin_tech_paid` | integer | `scale` | `printed_primary` | Административ. и технич. персоналъ -> съ заплата | — | Administrative and technical personnel: salaried/paid | — | 62 | `34`, `84`, `51` |
| `daily_wage_bill_male_leva` | numeric | `scale` | `printed_primary` | Заплата -> на работнишкия персоналъ — дневна -> Обща сума -> за мѫжетѣ [лева] | — | Daily wage bill of worker personnel, for males (leva) | — | 62 | `1768.39`, `2121.01`, `2156.32` |
| `daily_wage_bill_female_leva` | numeric | `scale` | `printed_primary` | Заплата -> на работнишкия персоналъ — дневна -> Обща сума -> за женитѣ [лева] | — | Daily wage bill of worker personnel, for females (leva) | — | 62 | `0.00`, `5.30`, `172.16` |
| `mean_daily_wage_male_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на работнишкия персоналъ — дневна -> Срѣдня заплата -> на 1 мѫжъ [лева] | — | Average daily wage of worker personnel, per 1 male (leva) | — | 62 | `2.72`, `2.49`, `1.96` |
| `mean_daily_wage_female_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на работнишкия персоналъ — дневна -> Срѣдня заплата -> на 1 жена [лева] | — | Average daily wage of worker personnel, per 1 female (leva) | — | 66 | `1.33`, `1.17`, `1.05` |
| `mean_daily_wage_all_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на работнишкия персоналъ — дневна -> Срѣдня заплата -> изобщо [лева] | — | Average daily wage of worker personnel, overall (leva) | — | 62 | `2.72`, `2.49`, `1.87` |
| `annual_admin_tech_salary_bill_leva` | integer | `scale` | `printed_primary` | Заплата -> на админ. и технич. персон. — годишна -> Обща сума [лева] | — | Annual salary bill of administrative and technical personnel, total sum (leva) | — | 62 | `101880`, `173740`, `99390` |
| `mean_annual_admin_tech_salary_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на админ. и технич. персон. — годишна -> Срѣдня заплата на 1 лице [лева] | — | Average annual salary of administrative and technical personnel, per 1 person (leva) | — | 62 | `2996.00`, `2068.33`, `1948.82` |
| `strikes_total` | integer | `scale` | `printed_agg_rate` | — | — | Total number of strikes | — | 66 | `1`, `2`, `3` |
| `strike_days` | numeric | `scale` | `printed_primary` | — | — | Duration of strikes in days | — | 66 | `4.0`, `9.0`, `117.0` |
| `strikers_total` | integer | `scale` | `printed_agg_rate` | — | — | Total number of striking workers | — | 66 | `250`, `14`, `200` |
| `strikes_won_full` | integer | `scale` | `printed_primary` | — | — | Strikes won in full | — | 66 | `0`, `2`, `3` |
| `strikes_won_partial` | integer | `scale` | `printed_primary` | — | — | Strikes won partially | — | 66 | `1`, `0`, `2` |
| `strikes_failed` | integer | `scale` | `printed_primary` | — | — | Strikes failed/lost | — | 66 | `0`, `2`, `1` |
| `lost_worker_days` | integer | `scale` | `printed_primary` | — | — | Worker-days lost due to strikes | — | 66 | `1200`, `68`, `18630` |
| `lost_wages_leva` | integer | `scale` | `printed_primary` | — | — | Lost worker wages due to strikes (leva) | — | 66 | `5000`, `165`, `32048` |
| `firm_loss_leva` | integer | `scale` | `printed_primary` | — | — | Firm losses due to strikes (leva) | — | 68 | `31459`, `1750`, `265` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010014049` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | 0 | `pp. 2-3, 20-21`, `pp. 22-23`, `pp. 24-25` |

### 20. `datasets/02_censuses_and_surveys/tables/military_02_conscript_cohorts_detail_1897_1911.csv` (`1362` rows × `9` columns)
- **Standalone Codebook:** [`military_02_conscript_cohorts_detail_1897_1911_codebook.md`](codebooks/02_censuses_and_surveys/military_02_conscript_cohorts_detail_1897_1911_codebook.md) | **BG Title:** XIV. Отложенитѣ младежи. / Способнитѣ за военна служба безъ право на облекчение младежи ... за разнитѣ родове орѫжия (таблица X.): | **FR Title:** XIV. Les ajournés. / Les jeunes gens propres au service militaire sans droit de soulagement sont répartis (tabl. X) ... dans les différents corps d'armée

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | 1897 г. | 1897 | Conscription year | — | 0 | `1897`, `1898`, `1899` |
| `panel_section` | string | `nominal` | `structural_key` | — | — | Table panel section identifier | — | 0 | `height_distribution_fit`, `military_branch_assignment`, `temporary_deferral_causes` |
| `category_bg` | string | `nominal` | `structural_key` | Пѣхота, Кавалерия... / Младость (недостигнали призивната възрасть), Тѣлесна слабость... | Infanterie, Cavalerie... / Jeunesse (n'ayant pas atteint l'âge d'appel), Faiblesse de corps... | Height, military branch, or deferral cause category in Bulgarian | Footnote/commentary (p. XVII): 'Първата група младежи' ('Младость') reflects an irregularity in the 1897 recruitment lists under Art. 18/21 where under-age youths were inscribed, later abolished by the 1898 Law (NSI010000167, p. XVII). | 0 | `154`, `155`, `156` |
| `category_en` | string | `nominal` | `structural_key` | Пѣхота, Кавалерия... / Младость... | Infanterie, Cavalerie... / Jeunesse... | Height, military branch, or deferral cause category in English | — | 0 | `154 cm`, `155 cm`, `156 cm` |
| `height_cm` | integer | `scale` | `structural_key` | — | — | Conscript stature in centimeters | — | 895 | `154`, `155`, `156` |
| `conscripts_count` | integer | `scale` | `printed_primary` | — (counts printed directly in summary tables on pp. XV, XVII) | — | Number of conscripts | — | 0 | `247`, `293`, `365` |
| `pct_of_panel` | numeric | `scale` | `printed_agg_rate` | или на % | soit ... p. % / ou ... p. % | Percentage share within the panel (%) | — | 0 | `1.08`, `1.28`, `1.60` |
| `source_volume` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier and page | — | 0 | `NSI010000167_pXV`, `NSI010000167_pXVII`, `NSI010000167_pXVI` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | 0 | `XXI conscription cohort fit ...`, `Fit conscripts without right...`, `Temporarily deferred conscri...` |

### 21. `datasets/03_regions/tables/census_01_okruzi_1888_1900_comparative.csv` (`36` rows × `33` columns)
- **Standalone Codebook:** [`census_01_okruzi_1888_1900_comparative_codebook.md`](codebooks/03_regions/census_01_okruzi_1888_1900_comparative_codebook.md) | **BG Title:** Таблица I — Б. Домакинства и население по полъ. | **FR Title:** Tableau I — B. Ménages et population par sexe.

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | годинитѣ на прѣброяванията (1887, 1892, 1900) | années des recensements (1887, 1892, 1900) | Population census year | — | 0 | `1887`, `1892`, `1900` |
| `okrug_bg` | string | `nominal` | `structural_key` | III. Окрѫгъ Видинъ / VII. Окрѫгъ Плѣвенъ | I. Département de Bourgas / XI. Département de Tirnovo | Department (okrug) name in Bulgarian | — | 0 | `Бургас`, `Варна`, `Видин` |
| `okrug_en` | string | `nominal` | `structural_key` | Окрѫгъ | Département | Department (okrug) name in English | — | 0 | `Burgas`, `Varna`, `Vidin` |
| `area_km2` | numeric | `scale` | `printed_primary` | Гѫстота на населението -> Пространство въ □ километра | Densité de la population -> Etendue en kilomètres □ | Area in square kilometers (km2) | — | 0 | `11856.2`, `9031.0`, `4405.0` |
| `pop_urban_male` | integer | `scale` | `printed_primary` | Население -> Брой на жителитѣ -> мѫже (Градско) | Population -> Nombre des habitants -> hommes (Urbaine) | Urban population: number of inhabitants, males | — | 0 | `34613`, `40337`, `44095` |
| `pop_urban_female` | integer | `scale` | `printed_primary` | Население -> Брой на жителитѣ -> жени (Градско) | Population -> Nombre des habitants -> femmes (Urbaine) | Urban population: number of inhabitants, females | — | 0 | `34504`, `37719`, `41129` |
| `pop_urban_total` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> всичко (Градско) | Population -> Nombre des habitants -> total (Urbaine) | Urban population: number of inhabitants, total | — | 0 | `69117`, `78056`, `85224` |
| `pop_rural_male` | integer | `scale` | `curator_derived` | Въ селата съ повече отъ 2000 жители + Въ селата съ по-малко отъ 2000 жители -> мѫже | Dans les villages ayant plus de 2000 habitants + moins de 2000 habitants -> hommes | Rural population: number of inhabitants in villages (>2000 + <2000), males [D1: pop_villages_over2000_male + pop_villages_under2000_male] | — | 0 | `99446`, `102896`, `116327` |
| `pop_rural_female` | integer | `scale` | `curator_derived` | Въ селата съ повече отъ 2000 жители + Въ селата съ по-малко отъ 2000 жители -> жени | Dans les villages ayant plus de 2000 habitants + moins de 2000 habitants -> femmes | Rural population: number of inhabitants in villages (>2000 + <2000), females [D1: pop_villages_over2000_female + pop_villages_under2000_female] | — | 0 | `96007`, `98392`, `110912` |
| `pop_rural_total` | integer | `scale` | `curator_derived` | Въ селата съ повече отъ 2000 жители + Въ селата съ по-малко отъ 2000 жители -> всичко | Dans les villages ayant plus de 2000 habitants + moins de 2000 habitants -> total | Rural population: number of inhabitants in villages (>2000 + <2000), total [D1: pop_villages_over2000_total + pop_villages_under2000_total] | — | 0 | `195453`, `201288`, `227239` |
| `pop_male` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> мѫже | Population -> Nombre des habitants -> hommes | Total department population: number of inhabitants, males | — | 0 | `134059`, `143233`, `160422` |
| `pop_female` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> жени | Population -> Nombre des habitants -> femmes | Total department population: number of inhabitants, females | — | 0 | `130511`, `136111`, `152041` |
| `pop_total` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> всичко | Population -> Nombre des habitants -> total | Total department population: number of inhabitants, total | — | 0 | `264570`, `279344`, `312463` |
| `pop_density_per_km2` | numeric | `scale` | `printed_agg_rate` | Гѫстота на населението -> На 1 □ килом. се падатъ жители | Densité de la population -> A 1 kilom. carré viennent habitants | Population density: inhabitants per 1 square kilometer | — | 0 | `22.31`, `23.56`, `26.35` |
| `orthodox_male` | integer | `scale` | `printed_primary` | — | — | Eastern Orthodox population, males | — | 0 | `104886`, `118142`, `134656` |
| `orthodox_female` | integer | `scale` | `printed_primary` | — | — | Eastern Orthodox population, females | — | 0 | `102924`, `112430`, `128014` |
| `muslim_male` | integer | `scale` | `printed_primary` | — | — | Muslim population, males | — | 0 | `27519`, `23010`, `22802` |
| `muslim_female` | integer | `scale` | `printed_primary` | — | — | Muslim population, females | — | 0 | `26027`, `21644`, `21601` |
| `jewish_male` | integer | `scale` | `printed_primary` | — | — | Jewish population, males | — | 0 | `1012`, `1338`, `1524` |
| `jewish_female` | integer | `scale` | `printed_primary` | — | — | Jewish population, females | — | 0 | `1033`, `1418`, `1609` |
| `catholic_male` | integer | `scale` | `printed_primary` | — | — | Catholic population, males | — | 0 | `213`, `202`, `294` |
| `catholic_female` | integer | `scale` | `printed_primary` | — | — | Catholic population, females | — | 0 | `184`, `173`, `255` |
| `protestant_male` | integer | `scale` | `printed_primary` | — | — | Protestant population, males | — | 0 | `80`, `60`, `143` |
| `protestant_female` | integer | `scale` | `printed_primary` | — | — | Protestant population, females | — | 0 | `71`, `55`, `114` |
| `other_religion_male` | integer | `scale` | `printed_primary` | — | — | Other religion population, males | — | 0 | `349`, `481`, `1003` |
| `other_religion_female` | integer | `scale` | `printed_primary` | — | — | Other religion population, females | — | 0 | `272`, `391`, `448` |
| `literate_male` | integer | `scale` | `printed_primary` | — | — | Literate population, males | — | 0 | `26015`, `36814`, `59229` |
| `literate_female` | integer | `scale` | `printed_primary` | — | — | Literate population, females | — | 0 | `7625`, `11557`, `20380` |
| `illiterate_male` | integer | `scale` | `printed_primary` | — | — | Illiterate population, males | — | 0 | `108044`, `106419`, `101193` |
| `illiterate_female` | integer | `scale` | `printed_primary` | — | — | Illiterate population, females | — | 0 | `122886`, `124554`, `131661` |
| `literacy_rate_all_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Literate share of total population (%) | — | 0 | `12.71`, `17.32`, `25.48` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | 0 | `NSI010000284` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page ranges | — | 0 | `pp. 5-15, 304-314, 488-498` |

### 22. `datasets/03_regions/tables/demography_01_eastern_rumelia_okruzi_1880_1885.csv` (`57` rows × `34` columns)
- **Standalone Codebook:** [`demography_01_eastern_rumelia_okruzi_1880_1885_codebook.md`](codebooks/03_regions/demography_01_eastern_rumelia_okruzi_1880_1885_codebook.md) | **BG Title:** I ТАБЛИЦА. Недвижими имущества (сгради) и население по родъ и народность | **FR Title:** I TABLEAU. Immeubles (maisons, magasins etc.) et population, par sexe et par nationalité.

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | [не е отпечатано като колона; година на преброяването от заглавния том] | [non imprimé en colonne; année du recensement] | Census year | — | 0 | `1880`, `1885` |
| `department_en` | string | `nominal` | `structural_key` | Всичко за Пловдивский Окрѫгъ / Отъ цѣлото население на Областьта | Total pour le district de Plovdiv / Du total de la population de la Province | Department / okrug (English name) | — | 0 | `Plovdiv`, `Stara Zagora`, `Haskovo` |
| `okolia_bg` | string | `nominal` | `structural_key` | Название на окрѫзитѣ и околиитѣ | Désignation des districts et arrondissements | Name of okrugs and okolias (Bulgarian) | — | 0 | `гр. Пловдив`, `Пловдивска околия`, `Овчехълмска околия` |
| `okolia_en` | string | `nominal` | `structural_key` | Название на окрѫзитѣ и околиитѣ | Désignation des districts et arrondissements | Name of okrugs and okolias (English) | — | 0 | `Plovdiv City`, `Plovdiv Okolia`, `Ovchehalm Okolia` |
| `houses` | integer | `scale` | `printed_primary` | Недвижими имущества (сгради) — Кѫщи | Immeubles (maisons, magasins) etc — maisons | Immovable property (buildings): houses | — | 0 | `3749`, `2510`, `4097` |
| `shops_warehouses` | integer | `scale` | `printed_primary` | Недвижими имущества (сгради) — Дюгени и маази | Immeubles (maisons, magasins) etc — magasin. | Immovable property (buildings): shops and warehouses/stores | — | 29 | `2095`, `730`, `817` |
| `households_or_families` | integer | `scale` | `printed_primary` | Домакинства | Ménages | Households (1885 scan) / families | — | 1 | `5077`, `2936`, `5258` |
| `pop_male` | integer | `scale` | `printed_primary` | РОДЪ — Мѫжки | SEXE — Sexe Masculin | Population, male sex | — | 0 | `11989`, `7241`, `11544` |
| `pop_female` | integer | `scale` | `printed_primary` | РОДЪ — Женски | SEXE — Sexe Féminin | Population, female sex | — | 0 | `12064`, `7012`, `11297` |
| `pop_total` | integer | `scale` | `printed_agg_rate` | РОДЪ — Всичко | SEXE — Total | Population, total | — | 0 | `24053`, `14253`, `22841` |
| `bulgarians_male` | integer | `scale` | `printed_primary` | Народность — Българи — Мѫжки | Nationalité — Bulgares — Sexe Masculin | Nationality: Bulgarians, male | — | 0 | `5450`, `5518`, `10316` |
| `bulgarians_female` | integer | `scale` | `printed_primary` | Народность — Българи — Женски | Nationalité — Bulgares — Sexe Féminin | Nationality: Bulgarians, female | — | 0 | `5459`, `5393`, `10229` |
| `turks_male` | integer | `scale` | `printed_primary` | Народность — Турци — Мѫжки | Nationalité — Turcs — Sexe Masculin | Nationality: Turks, male | — | 0 | `2782`, `1229`, `852` |
| `turks_female` | integer | `scale` | `printed_primary` | Народность — Турци — Женски | Nationalité — Turcs — Sexe Féminin | Nationality: Turks, female | — | 0 | `2776`, `1175`, `714` |
| `greeks_male` | integer | `scale` | `printed_primary` | Народность — Гърци. — Мѫжки | Nationalité — Grécs — masculin | Nationality: Greeks, male | — | 0 | `2330`, `90`, `0` |
| `greeks_female` | integer | `scale` | `printed_primary` | Народность — Гърци. — Женски | Nationalité — Grécs — Feminin | Nationality: Greeks, female | — | 0 | `2451`, `80`, `0` |
| `romani_male` | integer | `scale` | `printed_primary` | Народность — Цигани — Мѫжки | Nationalité — Bohémiens — masculin | Nationality: Gypsies / Bohemians (printed 'Цигани / Bohémiens'), male | — | 0 | `445`, `309`, `261` |
| `romani_female` | integer | `scale` | `printed_primary` | Народность — Цигани — Женски | Nationalité — Bohémiens — Feminin | Nationality: Gypsies / Bohemians (printed 'Цигани / Bohémiens'), female | — | 0 | `420`, `290`, `240` |
| `jews_male` | integer | `scale` | `printed_primary` | Народность — Евреи — Мѫжки | Nationalité — Israélités — masculin | Nationality: Jews (French: Israelites), male | — | 0 | `577`, `0`, `27` |
| `jews_female` | integer | `scale` | `printed_primary` | Народность — Евреи — Женски | Nationalité — Israélités — Feminin | Nationality: Jews (French: Israelites), female | — | 0 | `557`, `0`, `24` |
| `armenians_male` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Armenians, male | — | 0 | `405`, `0`, `132` |
| `armenians_female` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Armenians, female | — | 0 | `401`, `0`, `144` |
| `italians_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Italians, total | — | 29 | `158`, `0`, `1` |
| `russians_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Russians, total | — | 29 | `66`, `2`, `0` |
| `french_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: French, total | — | 29 | `81`, `0`, `12` |
| `germans_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Germans, total | — | 29 | `117`, `0`, `4` |
| `other_nationalities_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Other nationalities, total | — | 29 | `313`, `21`, `23` |
| `bulgarian_refugees_families` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Bulgarian refugees, families | — | 28 | `0`, `50`, `66` |
| `bulgarian_refugees_male` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Bulgarian refugees, male | — | 28 | `0`, `95`, `115` |
| `bulgarian_refugees_female` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Bulgarian refugees, female | — | 28 | `0`, `74`, `114` |
| `greek_refugees_male` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Greek refugees, male | — | 28 | `0`, `27`, `93` |
| `greek_refugees_female` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Greek refugees, female | — | 28 | `0`, `33`, `50` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | NSI digital archive identifier | — | 0 | `NSI010000002`, `NSI010000033` |
| `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | Source page numbers | — | 0 | `p. 88`, `pp. 4-9` |

### 23. `datasets/03_regions/tables/economy_01_farms_machinery_16_okruzi_1926.csv` (`48` rows × `45` columns)
- **Standalone Codebook:** [`economy_01_farms_machinery_16_okruzi_1926_codebook.md`](codebooks/03_regions/economy_01_farms_machinery_16_okruzi_1926_codebook.md) | **BG Title:** Таблица 5. — Използуванъ въ частнитѣ и дружествени земедѣлски стопанства работенъ добитъкъ и разпредѣление на стопанствата споредъ количеството на сѫщия добитъкъ [crops PDF p.166-167; PDF p.38-39 show questionnaire XXXVI-XXXVII] | **FR Title:** [crops show French stub: Etendue des exploitations d'après la superficie exploitée]

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | [not on inspected crops; questionnaire mentions есеньта 1925 и пролѣтьта 1926 година] | [not on inspected crops] | Census year | — | 0 | `1926` |
| `okrug_id` | integer | `scale` | `structural_key` | [not on inspected crops] | [not on inspected crops] | Okrug identifier | — | 0 | `01`, `02`, `03` |
| `okrug_bg` | string | `nominal` | `structural_key` | [not on inspected crops; sample on p.120: IV. Окрѫгъ Вратца] | [sample on p.121: Département de Vratza] | Okrug name (Bulgarian) | — | 0 | `Бургазъ`, `Варна`, `Видинъ` |
| `okrug_en` | string | `nominal` | `structural_key` | [not on inspected crops; sample on p.120: IV. Окрѫгъ Вратца] | [sample on p.121: Département de Vratza] | Okrug name (English) | — | 0 | `Burgas`, `Varna`, `Vidin` |
| `settlement_type` | string | `nominal` | `structural_key` | Въ градоветѣ — / Въ селата — | Dans les villes | Settlement type (in towns / in villages / total) | — | 0 | `Urban`, `Rural`, `Total` |
| `farms_total` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; actual source table on printed pp. 18-19] | [not on inspected crops] | Total agricultural holdings | — | 0 | `13103`, `52334`, `65437` |
| `exploited_area_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; Table 5 stub shows: стопанисваната площь / декари] | [Table 5 stub: superficie exploitée] | Exploited area, decares | — | 0 | `382318.8`, `4374894.3`, `4757213.1` |
| `farms_own_only` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with own land only | — | 0 | `11546`, `40486`, `52032` |
| `own_only_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Area of holdings with own land only, decares | — | 0 | `253236.9`, `3429529.4`, `3682766.3` |
| `farms_own_ge50pct` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with 50% or more own land | — | 0 | `574`, `7289`, `7863` |
| `own_ge50pct_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own area of holdings with 50% or more own land, decares | — | 0 | `33507.8`, `567260.9`, `600768.7` |
| `farms_own_lt50pct` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with less than 50% own land | — | 0 | `379`, `2213`, `2592` |
| `own_lt50pct_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own area of holdings with less than 50% own land, decares | — | 0 | `12098.1`, `39946.3`, `52044.4` |
| `farms_rented_only` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with rented land only | — | 0 | `604`, `2346`, `2950` |
| `rented_only_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Area of holdings with rented land only, decares | — | 0 | `16055.1`, `93948.4`, `110003.5` |
| `rented_by_ge50pct_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Rented area of holdings with 50% or more own land, decares | — | 0 | `12119.1`, `131295.4`, `143414.5` |
| `rented_by_lt50pct_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Rented area of holdings with less than 50% own land, decares | — | 0 | `55301.8`, `112913.9`, `168215.7` |
| `rented_land_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Total rented land, decares | — | 0 | `83476.0`, `338157.7`, `421633.7` |
| `own_land_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Total own land, decares | — | 0 | `298842.8`, `4036736.6`, `4335579.4` |
| `own_acquired_inheritance_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own land acquired by inheritance, decares | — | 0 | `137498.1`, `3187598.0`, `3325096.1` |
| `own_acquired_purchase_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own land acquired by purchase, decares | — | 0 | `123627.4`, `680355.0`, `803982.4` |
| `own_acquired_other_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own land acquired by other means, decares | — | 0 | `37717.3`, `168783.6`, `206500.9` |
| `cultivated_area_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; printed pp. 146-147] | [not on inspected crops] | Cultivated area, decares | — | 32 | `4444956.5`, `1595978.8`, `2398853.8` |
| `mach_wooden_ards` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Wooden ards (ralo), number | — | 32 | `48860`, `18464`, `3843` |
| `mach_wooden_plows_trupitsi` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Wooden plows (trupitsi), number | — | 32 | `5166`, `3872`, `4383` |
| `mach_iron_plows` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Iron plows, number | — | 32 | `19669`, `12650`, `23672` |
| `mach_tractors` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147; questionnaire XXXVII lists 'Трактори'] | [not on inspected crops] | Tractors, number | — | 32 | `178`, `42`, `115` |
| `mach_cultivators` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Cultivators, number | — | 32 | `150`, `56`, `4627` |
| `mach_harrows` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Harrows, number | — | 32 | `1087`, `1813`, `6087` |
| `mach_rollers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Rollers, number | — | 32 | `122`, `381`, `142` |
| `mach_seeders` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Seeders, number | — | 32 | `34`, `44`, `246` |
| `mach_mowers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Mowers, number | — | 32 | `128`, `14`, `189` |
| `mach_hay_rakes` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Hay rakes, number | — | 32 | `55`, `11`, `21` |
| `mach_harvesters` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Harvesters, number | — | 32 | `881`, `383`, `1773` |
| `mach_threshers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Threshers, number | — | 32 | `381`, `172`, `447` |
| `mach_threshing_sledges_dikani` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Threshing sledges (dikani), number | — | 32 | `51793`, `10771`, `11` |
| `mach_winnowers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Winnowers, number | — | 32 | `9809`, `1947`, `657` |
| `mach_trieurs` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Trieurs (grain cleaners), number | — | 32 | `789`, `310`, `961` |
| `mach_corn_shellers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Corn shellers, number | — | 32 | `1158`, `645`, `5201` |
| `mach_cream_separators` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Cream separators, number | — | 32 | `125`, `33`, `356` |
| `mach_sprayers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Sprayers, number | — | 32 | `5405`, `1716`, `8448` |
| `mach_other` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Other agricultural machinery, number | — | 32 | `87`, `14`, `54` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | NSI digital archive identifier | — | 0 | `NSI010001058` |
| `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | Source page numbers | — | 0 | `p. 18`, `pp. 18, 146-147`, `p. 19` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | [non imprimé — note du conservateur] | Curator source note | — | 47 | `[QUIRK] Tabl. 6 Sofia Okrug ...` |

### 24. `datasets/03_regions/tables/education_01_ottoman_macedonia_thrace_1893_1896.csv` (`30` rows × `40` columns)
- **Standalone Codebook:** [`education_01_ottoman_macedonia_thrace_1893_1896_codebook.md`](codebooks/03_regions/education_01_ottoman_macedonia_thrace_1893_1896_codebook.md) | **BG Title:** Име на градоветѣ и селата / Училища / ЧИСЛОТО НА УЧЕНИЦИТѢ / Рѫководили обучението | **FR Title:** Nomination des villes et villages / Écoles / Nombre des élèves / Ont ranpli [rempli] la fonction

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `school_year` | string | `nominal` | `structural_key` | [не е отпечатано като колона; учебна година от заглавието] | [non imprimé en colonne; année scolaire] | School year | — | 0 | `1893-1894`, `1894-1895`, `1895-1896` |
| `vilayet_bg` | string | `nominal` | `structural_key` | Име на градоветѣ и селата [по вилаети; напр. Одрински вилаетъ] | Nomination des villes et villages | Vilayet name (Bulgarian) | — | 0 | `Солунски вилаетъ`, `Битолски вилаетъ`, `Скопски вилаетъ` |
| `vilayet_en` | string | `nominal` | `structural_key` | Име на градоветѣ и селата [по вилаети] | Nomination des villes et villages | Vilayet name (English) | — | 0 | `Salonica Vilayet`, `Bitola (Monastir) Vilayet`, `Skopje (Uskub) Vilayet` |
| `school_level` | string | `nominal` | `structural_key` | [не е отпечатано като колона; отделни таблици за първоначални и класни/средни училища] | [non imprimé en colonne] | School level (primary / secondary) | — | 0 | `primary`, `secondary` |
| `schools_boys` | integer | `scale` | `printed_primary` | Училища — Мѫжки | Écoles — De garçons | Schools, boys' | — | 0 | `105`, `85`, `73` |
| `schools_girls` | integer | `scale` | `printed_primary` | Училища — Дѣвически | Écoles — De filles | Schools, girls' | — | 0 | `10`, `23`, `9` |
| `schools_mixed` | integer | `scale` | `printed_primary` | Училища — Смѣсени | Écoles — Mixtes | Schools, mixed | — | 0 | `96`, `90`, `23` |
| `schools_total` | integer | `scale` | `printed_agg_rate` | Училища — ВСИЧКО | Écoles — Total | Schools, total | — | 0 | `211`, `198`, `105` |
| `enrolled_kindergarten_m` | integer | `scale` | `printed_primary` | ЧИСЛОТО НА УЧЕНИЦИТѢ — ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — ЗАБАВАЧИ — Момчета | Nombre des élèves — Inscrits au commencement de l'année — Enfants des écoles maternelles — Garçons | Pupils enrolled at beginning of year: nursery/maternal school children, boys | — | 15 | `2827`, `2671`, `1059` |
| `enrolled_kindergarten_f` | integer | `scale` | `printed_primary` | ЧИСЛОТО НА УЧЕНИЦИТѢ — ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — ЗАБАВАЧИ — Момичета | Nombre des élèves — Inscrits au commencement de l'année — Enfants des écoles maternelles — Filles | Pupils enrolled at beginning of year: nursery/maternal school children, girls | — | 15 | `1119`, `1270`, `489` |
| `enrolled_grade1_m` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — I — Момчета | Inscrits au commencement de l'année — Classe — I — Garçons | Pupils enrolled at beginning of year: division/class I, boys | — | 3 | `2694`, `2367`, `1545` |
| `enrolled_grade1_f` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — I — Момичета | Inscrits au commencement de l'année — Classe — I — Filles | Pupils enrolled at beginning of year: division/class I, girls | — | 3 | `548`, `731`, `316` |
| `enrolled_grade2_m` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — II — Момчета | Inscrits au commencement de l'année — Classe — II — Garçons | Pupils enrolled at beginning of year: division/class II, boys | — | 3 | `1900`, `1527`, `855` |
| `enrolled_grade2_f` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — II — Момичета | Inscrits au commencement de l'année — Classe — II — Filles | Pupils enrolled at beginning of year: division/class II, girls | — | 3 | `298`, `445`, `170` |
| `enrolled_grade3_m` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — III — Момчета | Inscrits au commencement de l'année — Classe — III — Garçons | Pupils enrolled at beginning of year: division/class III, boys | — | 3 | `1372`, `1036`, `523` |
| `enrolled_grade3_f` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — III — Момичета | Inscrits au commencement de l'année — Classe — III — Filles | Pupils enrolled at beginning of year: division/class III, girls | — | 3 | `184`, `244`, `98` |
| `enrolled_grade4_m` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — IV — Момчета | Inscrits au commencement de l'année — Classe — IV — Garçons | Pupils enrolled at beginning of year: division/class IV, boys | — | 3 | `804`, `535`, `298` |
| `enrolled_grade4_f` | integer | `scale` | `printed_primary` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Отдѣления — IV — Момичета | Inscrits au commencement de l'année — Classe — IV — Filles | Pupils enrolled at beginning of year: division/class IV, girls | — | 3 | `112`, `156`, `76` |
| `enrolled_total_m` | integer | `scale` | `printed_agg_rate` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Всичко — Момчета | Inscrits au commencement de l'année — Total — Garçons | Pupils enrolled at beginning of year: total boys | — | 0 | `9597`, `8136`, `4280` |
| `enrolled_total_f` | integer | `scale` | `printed_agg_rate` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Всичко — Момичета | Inscrits au commencement de l'année — Total — Filles | Pupils enrolled at beginning of year: total girls | — | 0 | `2261`, `2846`, `1149` |
| `enrolled_total` | integer | `scale` | `printed_agg_rate` | ПОСТѪПИЛИ ВЪ НАЧАЛОТО НА ГОДИНАТА — Всичко — Всичко | Inscrits au commencement de l'année — Total — Total | Pupils enrolled at beginning of year: grand total | — | 0 | `11858`, `10982`, `5429` |
| `examined_kindergarten_m` | integer | `scale` | `printed_primary` | УЧЕНИЦИТѢ — ДЪРЖАЛИ ИСПИТЪ — ЗАБАВАЧИ — Момчета | élèves — Ont subi leurs examens — Enfants des écoles maternelles — Garçons | Pupils who took examinations: nursery/maternal school children, boys | — | 15 | `1630`, `1465`, `626` |
| `examined_kindergarten_f` | integer | `scale` | `printed_primary` | УЧЕНИЦИТѢ — ДЪРЖАЛИ ИСПИТЪ — ЗАБАВАЧИ — Момичета | élèves — Ont subi leurs examens — Enfants des écoles maternelles — Filles | Pupils who took examinations: nursery/maternal school children, girls | — | 15 | `618`, `698`, `322` |
| `examined_grade1_m` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — I — Момчета | Ont subi leurs examens — Classes — I — Garçons | Pupils who took examinations: division/class I, boys | — | 3 | `1487`, `1645`, `1078` |
| `examined_grade1_f` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — I — Момичета | Ont subi leurs examens — Classes — I — Filles | Pupils who took examinations: division/class I, girls | — | 3 | `320`, `556`, `239` |
| `examined_grade2_m` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — II — Момчета | Ont subi leurs examens — Classes — II — Garçons | Pupils who took examinations: division/class II, boys | — | 3 | `1204`, `1103`, `668` |
| `examined_grade2_f` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — II — Момичета | Ont subi leurs examens — Classes — II — Filles | Pupils who took examinations: division/class II, girls | — | 3 | `237`, `352`, `145` |
| `examined_grade3_m` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — III — Момчета | Ont subi leurs examens — Classes — III — Garçons | Pupils who took examinations: division/class III, boys | — | 3 | `921`, `704`, `432` |
| `examined_grade3_f` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — III — Момичета | Ont subi leurs examens — Classes — III — Filles | Pupils who took examinations: division/class III, girls | — | 3 | `136`, `196`, `85` |
| `examined_grade4_m` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — IV — Момчета | Ont subi leurs examens — Classes — IV — Garçons | Pupils who took examinations: division/class IV, boys | — | 3 | `506`, `348`, `244` |
| `examined_grade4_f` | integer | `scale` | `printed_primary` | ДЪРЖАЛИ ИСПИТЪ — Отдѣления — IV — Момичета | Ont subi leurs examens — Classes — IV — Filles | Pupils who took examinations: division/class IV, girls | — | 3 | `94`, `118`, `69` |
| `examined_total_m` | integer | `scale` | `printed_agg_rate` | ДЪРЖАЛИ ИСПИТЪ — Всичко — Момчета | Ont subi leurs examens — Total — Garçons | Pupils who took examinations: total boys | — | 0 | `5748`, `5265`, `3048` |
| `examined_total_f` | integer | `scale` | `printed_agg_rate` | ДЪРЖАЛИ ИСПИТЪ — Всичко — Момичета | Ont subi leurs examens — Total — Filles | Pupils who took examinations: total girls | — | 0 | `1405`, `1920`, `860` |
| `examined_total` | integer | `scale` | `printed_agg_rate` | ДЪРЖАЛИ ИСПИТЪ — Всичко — Всичко | Ont subi leurs examens — Total — Total | Pupils who took examinations: grand total | — | 0 | `7153`, `7185`, `3908` |
| `teachers_m` | integer | `scale` | `printed_primary` | Рѫководили обучението — Учители | Ont ranpli la fonction — Instituteurs | Conducted instruction: male teachers | — | 0 | `270`, `219`, `134` |
| `teachers_f` | integer | `scale` | `printed_primary` | Рѫководили обучението — Учителки | Ont ranpli la fonction — Institutrices | Conducted instruction: female teachers | — | 0 | `42`, `50`, `30` |
| `teachers_total` | integer | `scale` | `printed_agg_rate` | Рѫководили обучението — Всичко | Ont ranpli la fonction — Total | Conducted instruction: total teachers | — | 0 | `312`, `269`, `164` |
| `source_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | NSI digital archive identifier | — | 0 | `NSI010000130`, `NSI010000139`, `NSI010000145` |
| `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | Source page numbers | — | 0 | `pp. 50-51`, `pp. 66-67`, `pp. 60-61` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | [non imprimé — note du conservateur] | Curator source note | — | 0 | `Recap by Vilayet (По вилаети...`, `Totals include Salonica Boys...`, `Constantinople Ecclesiastica...` |

### 25. `datasets/03_regions/tables/households_01_budgets_16_okruzi_1925.csv` (`1232` rows × `14` columns)
- **Standalone Codebook:** [`households_01_budgets_16_okruzi_1925_codebook.md`](codebooks/03_regions/households_01_budgets_16_okruzi_1925_codebook.md) | **BG Title:** ДОМАКИНСКИ БЮДЖЕТИ — АНКЕТА ВЪРХУ СЕМЕЙНИТѢ ПРИХОДИ И РАЗХОДИ НА ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА ПРЕЗЪ МАРТЪ 1925 ГОД. КНИГА II ЗА ЦАРСТВОТО [cover-page fallback] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | [cover page: ПРЕЗЪ МАРТЪ 1925 ГОД.] | — | Survey year (1925) | Survey of family incomes and expenditures of civil-servant, artisan, and worker households in March 1925 (BD_BD_61_1925_1928_Kn.II.pdf, PDF p.1). | 0 | `1925` |
| `month` | string | `nominal` | `structural_key` | [cover page: ПРЕЗЪ МАРТЪ 1925 ГОД.] | — | Survey month (March) | — | 0 | `March` |
| `region_level` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Geographic aggregation level | — | 0 | `Okrug_or_Territory`, `Kingdom_Total` |
| `region_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Region name (Bulgarian) | — | 0 | `Гр. София`, `Окръг Бургас`, `Окръг Варна` |
| `region_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Region name (English) | — | 0 | `Sofia City`, `Burgas`, `Varna` |
| `category_group` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Expenditure category group | — | 0 | `Food_Drink_Tobacco`, `Clothing_Housing_Other` |
| `item_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Expenditure item (Bulgarian) | — | 0 | `Хляб`, `Брашно`, `Макарони, фиде и др.` |
| `item_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Expenditure item (English) | — | 0 | `Bread`, `Flour`, `Macaroni, vermicelli, etc.` |
| `monthly_leva_per_household` | integer | `scale` | `printed_agg_rate` | [not on cover-page fallback crop] | — | Monthly expenditure per household, leva | — | 0 | `778`, `27`, `18` |
| `region_total_hh_leva` | integer | `scale` | `printed_agg_rate` | [not on cover-page fallback crop] | — | Regional total expenditure per household, leva | — | 0 | `5194`, `4421`, `4141` |
| `region_total_per_cu_leva` | numeric | `scale` | `printed_agg_rate` | [not on cover-page fallback crop] | — | Regional total expenditure per consumption unit, leva | — | 0 | `1548.32`, `1337.17`, `1284.01` |
| `region_food_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on cover-page fallback crop] | — | Regional food expenditure share, percent | — | 0 | `49.34`, `47.66`, `48.51` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | 0 | `NSI010014065` |
| `source_page` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page number | — | 0 | `p. 254`, `p. 255`, `p. 256` |

### 26. `datasets/03_regions/tables/politics_01_elections_okrug_votes_1914_1923.csv` (`547` rows × `17` columns)
- **Standalone Codebook:** [`politics_01_elections_okrug_votes_1914_1923_codebook.md`](codebooks/03_regions/politics_01_elections_okrug_votes_1914_1923_codebook.md) | **BG Title:** СТАТИСТИКА НА ИЗБОРИТѢ ЗА НАРОДНИ ПРЕДСТАВИТЕЛИ ЗА XVII-о, XVIII-о И XIX-о [XX-о, XXI-о] ОБИКНОВЕНИ НАРОДНИ СЪБРАНИЯ [cover-page fallbacks] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `assembly` | string | `nominal` | `structural_key` | [cover pages: XVII-о, XVIII-о И XIX-о; XX-о; XXI-о ОБИКНОВЕНИ НАРОДНИ СЪБРАНИЯ] | — | Ordinary National Assembly number | — | 0 | `XVII`, `XVIII`, `XIX` |
| `election_date` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Election date | — | 0 | `1914-02-23`, `1919-08-17`, `1920-03-28` |
| `okrug_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Okrug name (Bulgarian) | — | 0 | `Бургазъ`, `Варна`, `Видинъ` |
| `okrug_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Okrug name (English) | — | 0 | `Burgas`, `Varna`, `Vidin` |
| `party_code` | string | `nominal` | `structural_key` | [not in printed source — curator classification] | — | Harmonized party code | — | 0 | `LIB_COAL`, `NAT`, `PROGLIB` |
| `party_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Party name (Bulgarian) | — | 0 | `Коалирани либерали`, `Народна`, `Прогресивно-либерална` |
| `party_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Party name (English) | — | 0 | `Coalition Liberals (Radoslav...`, `People's Party (Narodna)`, `Progressive Liberal Party` |
| `party_family` | string | `nominal` | `curator_derived` | [not in printed source — curator classification] | — | Party ideological family [D4: Curator analytical party-family typology mapped deterministically from printed Bulgarian party list names (Agrarian, Socialist/Communist, Democratic/Liberal, Radical, Conservative/Nationalist, Minorities/Other).] | — | 0 | `Liberal`, `Conservative/Centre-Right`, `Centre-Right` |
| `votes` | integer | `scale` | `printed_primary` | [not on cover-page fallback crops] | — | Votes received | — | 0 | `19413`, `4168`, `1466` |
| `okrug_total_valid_votes` | integer | `scale` | `printed_agg_rate` | [not on cover-page fallback crops] | — | Total valid votes in okrug | — | 0 | `53079`, `27727`, `37364` |
| `vote_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on cover-page fallback crops] | — | Vote share, percent | — | 0 | `36.57`, `7.85`, `2.76` |
| `seats_primary_quotient` | integer | `scale` | `printed_primary` | [not on cover-page fallback crops] | — | Seats allocated by primary quotient | — | 0 | `6`, `1`, `0` |
| `seats_supplementary` | integer | `scale` | `printed_primary` | [not on cover-page fallback crops] | — | Supplementary seats allocated | — | 0 | `2`, `0`, `1` |
| `seats_total` | integer | `scale` | `printed_agg_rate` | [not on cover-page fallback crops] | — | Total seats won | — | 0 | `8`, `1`, `0` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | 0 | `NSI010000744`, `NSI010000702`, `NSI010000745` |
| `source_page` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page number | — | 0 | `p. 17`, `p. 18`, `p. 19` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 536 | `All 4 BZNS seats in Sofia we...`, `Political Union 'Kambana'`, `Republican Party` |

### 27. `datasets/03_regions/tables/region_crosswalk_1880_1934.csv` (`26` rows × `9` columns)
- **Standalone Codebook:** [`region_crosswalk_1880_1934_codebook.md`](codebooks/03_regions/region_crosswalk_1880_1934_codebook.md) | **BG Title:** [curator concordance table; 0 scan crops] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `okrug_1888_1900_bg` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Okrug 1888–1900 (Bulgarian) | — | 3 | `Бургас`, `Сливен`, `Варна` |
| `okrug_1888_1900_en` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Okrug 1888–1900 (English) | — | 3 | `Burgas`, `Sliven`, `Varna` |
| `eastern_rumelia_dept_1880_1885` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Eastern Rumelia department 1880–1885 | — | 20 | `Burgas Department`, `Sliven Department`, `Plovdiv Department` |
| `okrug_1901_1912_en` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Okrug 1901–1912 (English) | — | 3 | `Burgas`, `Varna`, `Vidin` |
| `okrug_1920_1934_bg` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Okrug 1920–1934 (Bulgarian) | — | 0 | `Бургаски`, `Варненски`, `Видински` |
| `okrug_1920_1934_en` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Okrug 1920–1934 (English) | — | 0 | `Burgas`, `Varna`, `Vidin` |
| `oblast_1934_bg` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Oblast 1934 (Bulgarian) | — | 0 | `Бургас`, `Шумен`, `Враца` |
| `oblast_1934_en` | string | `nominal` | `structural_key` | [not in printed source — curator crosswalk] | — | Oblast 1934 (English) | — | 0 | `Burgas`, `Shumen`, `Vratsa` |
| `territory_regime_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Territorial and regime change note | — | 0 | `Eastern Rumelia (unified 188...`, `Principality of Bulgaria; lo...`, `Principality of Bulgaria; mi...` |
