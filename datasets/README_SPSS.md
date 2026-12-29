# IBM SPSS Statistics — User Guide and Variable Specification — DOI #2 (`v0.9.1-alpha`, 27 `.sav` Files)

All **27 `.sav` files** across `01_national_time_series/spss/`, `02_censuses_and_surveys/spss/`, and `03_regions/spss/` are native UTF-8 IBM SPSS datasets built and read-back verified via `pyreadstat`.

## 1. Exact Variable Naming, DDI Labels, Types and `SYSMIS` Guarantees

- **1:1 Variable-Name Parity (Zero Truncation):** Every single column across all 27 `.sav` files preserves its **exact primary CSV variable name** (`0` columns renamed or truncated for SPSS 64-byte limits).
- **Rich DDI Variable Labels and Measurement Levels:** Every variable carries a descriptive English DDI label with explicit measurement units (`Gold Leva`, `decares; 1 da = 0.1 ha`, `persons`, `%`, `units`, `cm`, `sq. km`, etc.) and native SPSS measurement level (`SCALE` for numeric counts/rates/amounts; `NOMINAL` for codes/categories/text).
- **Strict Missingness Semantics (`SYSMIS`, All Rows Preserved Intact):**
  - Original NSI print **`—` (em-dash)** = true numeric **`0`**.
  - Original NSI print **`.` / `...` / blank / uncollected category** = SPSS System-Missing (**`SYSMIS`**, displayed as `.` in Data View) for numeric columns and empty string `""` for string columns. **Rows with missing values are NEVER dropped**, and missing cells are NEVER zero-filled.
- **Machine-Readable Crosswalk:** See [`spss_excel_format_manifest.csv`](spss_excel_format_manifest.csv) for exact CSV ↔ Excel ↔ SPSS paths, row/column counts, numeric vs. string column counts, weighting rules, and mandatory panel-filter rules for all 27 files.

---

## 2. CRITICAL: Unweighted vs. Weighted Files and Multi-Panel Filter Rules

Because this collection preserves official multi-panel historical tables without loss of detail, **always check the weighting and filter rule below before running `SUM`, `FREQUENCIES`, `CROSSTABS`, or `CHI-SQUARE`** to prevent double-counting.

### Group 1 — Unweighted Time Series and Regional Panels (Do NOT use `WEIGHT BY`)

**Layer 01 (`01_national_time_series/spss/`, 7 files):**
1. `demography_01_orthodox_divorces_1886_1900.sav` (`15 × 18`) — 1 row = 1 year.
2. `demography_02_emigration_religion_dest_1893_1902.sav` (`10 × 23`) — 1 row = 1 year.
3. `economy_01_trade_partners_1886_1905.sav` (`20 × 45`) — 1 row = 1 year (Gold Leva).
4. `economy_02_industry_output_1939_1944.sav` (`6 × 48`) — 1 row = 1 year (thousand Leva).
5. `health_01_urban_causes_of_death_1927_1944.sav` (`18 × 48`) — 1 row = 1 year (urban deaths; ICD-3/4/5 harmonized).
6. `military_01_conscription_cohorts_1897_1911.sav` (`15 × 38`) — 1 row = 1 conscript cohort year.
7. `politics_01_elections_national_parties_1908_1923.sav` (`168 × 15`) — Filter `candidacy_type = 'regular'` for official party lists (excludes non-registered minor lists).

**Layer 03 (`03_regions/spss/`, 7 files):**
1. `census_01_okruzi_1888_1900_comparative.sav` (`36 × 33`) — Filter 1 `year` (`1887`, `1892`, or `1900`); 12 boundary-harmonized Okruzi sum to exact Kingdom totals.
2. `demography_01_eastern_rumelia_okruzi_1880_1885.sav` (`57 × 34`) — Filter 1 `year` (`1880` = 29 okolii; `1885` = 28 okolii).
3. `economy_01_farms_machinery_16_okruzi_1926.sav` (`48 × 45`) — **MANDATORY FILTER:** Contains `Urban`, `Rural`, AND `Total` rows for each of the 16 Okruzi! Filter `settlement_type = 'Total'` for Okrug-level totals and machinery (machinery columns are `SYSMIS` on Urban/Rural rows), OR `settlement_type <> 'Total'` for Urban/Rural tenure comparisons.
4. `education_01_ottoman_macedonia_thrace_1893_1896.sav` (`30 × 40`) — Filter 1 `school_year` and 1 `school_level` (`primary` vs `secondary`). Kindergarten columns are `SYSMIS` on secondary rows.
5. `households_01_budgets_16_okruzi_1925.sav` (`1,232 × 14`) — Stores average monthly expenditure per household (Leva). **Filter `region_level = 'Okrug'`** (excluding `Kingdom Total`) and filter 1 `item_en` or `category_group`.
6. `politics_01_elections_okrug_votes_1914_1923.sav` (`547 × 17`) — Filter 1 `assembly` (`XVII`, `XVIII`, `XIX`, `XX`, or `XXI`).
7. `region_crosswalk_1880_1934.sav` (`26 × 9`) — Administrative boundary lookup table.

### Group 2 — Censuses and Surveys (`02_censuses_and_surveys/spss/`, 13 files)

**Frequency-Cell Cross-Tabs (REQUIRE `WEIGHT BY` + Mandatory Panel Filter):**
1. `census_01_1934_religion_language_education.sav` (`621 × 14`) — **`WEIGHT BY total.`** **MANDATORY FILTER:** Select ONE `panel` (`Panel_A_Lang_x_Rel` OR `Panel_B_Lang_x_Lit_UrbanRural` OR `Panel_C_Lang_x_Lit_Oblasti`) AND ONE `age_group` (`All ages` vs `Age 10+`) before running `CROSSTABS`.
2. `census_02_active_pop_class_1910_1934.sav` (`181 × 13`) — **`WEIGHT BY total.`** **MANDATORY FILTER:** Select ONE `panel` and ONE `year` (`1910`, `1920`, `1926`, or `1934`).
3. `census_03_households_religion_marital_1934.sav` (`70 × 40`) — **`WEIGHT BY households_total.`** All 70 rows are mutually exclusive atomic cells (`Urban`/`Rural` × 7 religions × 5 marital statuses = `1,284,993` households).
4. `housing_01_urban_materials_utilities_1934.sav` (`132 × 11`) — **`WEIGHT BY value.`** **MANDATORY FILTER:** Select ONE `panel` (Panels A–F) and ONE `scope` (`Kingdom` vs `Urban`).
5. `justice_01_convicted_comparative_1910_1929.sav` (`636 × 12`) — **`WEIGHT BY total.`** **MANDATORY FILTER:** Select ONE `panel` (Offenses / Education / Religion / Nationality / Sentences) and ONE `year`.
6. `military_02_conscript_cohorts_detail_1897_1911.sav` (`1,362 × 9`) — **`WEIGHT BY conscripts_count.`** **MANDATORY FILTER:** Select ONE `panel_section` (height distribution, military branch, deferrals, medical exemptions, education, occupation, or marital status) and ONE `year` (`1897–1900`, `1902–1911`).

**Grouped Distributions and Multi-Panel Surveys (Do NOT weight blindly across panels):**
7. `economy_01_industry_encouraged_1904.sav` (`10 × 35`) — 10 mutually exclusive industry branches summing to Kingdom total (`166` firms).
8. `economy_02_establishments_census_1926.sav` (`23 × 32`) — 23 mutually exclusive atomic branches summing to Kingdom total (`197,784` establishments).
9. `economy_03_land_ownership_1897_1908.sav` (`76 × 11`) — **MANDATORY FILTER:** Select ONE `panel` (holding size classes / ownership categories / land use) and ONE `year` (`1897` vs `1908`).
10. `economy_04_farm_tenure_machinery_1926_1934.sav` (`66 × 52`) — Filter ONE `year` (`1926` vs `1934`); `Urban` + `Rural` sum to Kingdom total. Land-use detail columns are `SYSMIS` in `1926`; machinery columns are `SYSMIS` in `1934`.
11. `economy_05_cooperatives_1890_1942.sav` (`24 × 38`) — Filter ONE `year` (`1941` vs `1942`); 6 sectors × `Urban`/`Rural` sum to exact Kingdom totals (`7,353` founded / `4,097` active in `1942`).
12. `households_01_budgets_3_classes_1925.sav` (`1,617 × 12`) — Survey averages (`monthly_leva_per_household`). Filter 1 `social_class_en` and 1 `category_group`.
13. `labor_01_industrial_workers_wages_1904_1909.sav` (`74 × 42`) — **MANDATORY FILTER:** Select ONE `panel` (Industry summary / Working hours / Daily wages / Strikes) before summarizing.

---

## 3. Ready-to-Run SPSS Syntax Examples

```spss
* Example 1: Chi-Square test of Mother Tongue x Religion (1934 Census, N = 6,077,939).
GET FILE='02_censuses_and_surveys/spss/census_01_1934_religion_language_education.sav'.
TEMPORARY.
SELECT IF (panel = 'Panel_A_Lang_x_Rel').
WEIGHT BY total.
CROSSTABS /TABLES=language_en BY attribute_en /STATISTICS=CHISQ PHI /CELLS=COUNT ROW.
WEIGHT OFF.

* Example 2: Regional agricultural mechanization across 16 interwar Okruzi (1926).
GET FILE='03_regions/spss/economy_01_farms_machinery_16_okruzi_1926.sav'.
TEMPORARY.
SELECT IF (settlement_type = 'Total').
COMPUTE iron_plow_share = 100 * mach_iron_plows / (mach_wooden_ards + mach_wooden_plows_trupitsi + mach_iron_plows).
COMPUTE tractors_per_1000 = 1000 * mach_tractors / farms_total.
DESCRIPTIVES VARIABLES=farms_total exploited_area_decares iron_plow_share tractors_per_1000.
```
