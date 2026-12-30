# Data Coverage Matrix — DOI #2: Kingdom of Bulgaria Censuses and Thematic Publications (`1880–1944`, `v0.9.1-alpha`)

Summary of thematic, temporal, and geographic coverage across all **`27` primary CSV tables** in `bulgaria-statistics-censuses-surveys-1880-1944`. For the complete 61-volume NSI source inventory and selection/exclusion registry, see [`PROVENANCE_AND_EXCLUSIONS.md`](PROVENANCE_AND_EXCLUSIONS.md).

| Layer | File | Theme | Years Covered | Geographic Unit | Rows | Cols | Primary NSI Source IDs |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| **L01** | `demography_01_orthodox_divorces_1886_1900.csv` | Demography / Family | 1886–1900 | Principality (Urban/Rural) | 15 | 18 | `NSI010000270` |
| **L01** | `demography_02_emigration_religion_dest_1893_1902.csv` | Migration | 1893–1902 | Principality | 10 | 23 | `NSI010000247` |
| **L01** | `economy_01_trade_partners_1886_1905.csv` | Foreign Trade | 1886–1905 | Principality × 19 Partners | 20 | 45 | `NSI010000269`, `NSI010000411` |
| **L01** | `economy_02_industry_output_1939_1944.csv` | Wartime Industry | 1939–1944 | Kingdom (incl. 1941–44 borders) | 6 | 48 | `NSI010001531` |
| **L01** | `health_01_urban_causes_of_death_1927_1944.csv` | Epidemiology / Health | 1927–1944 | Urban Bulgaria (93–104 cities) | 18 | 48 | 16 volumes (`NSI010000896`–`NSI010001499`) |
| **L01** | `military_01_conscription_cohorts_1897_1911.csv` | Military / Literacy | 1897–1911 | Principality / Kingdom | 15 | 38 | `NSI010000466` |
| **L01** | `politics_01_elections_national_parties_1908_1923.csv` | Parliamentary Elections | 1908–1923 (8 Assemblies) | Kingdom (National) | 168 | 15 | `NSI010000337`, `439`, `440`, `702`, `744`, `745` |
| **L02** | `census_01_1934_religion_language_education.csv` | Census Cross-Tab | 1934 | Kingdom / Urban-Rural / 7 Oblasti | 621 | 14 | `NSI010000901` |
| **L02** | `census_02_active_pop_class_1910_1934.csv` | Social Stratification | 1910, 1920, 1926, 1934 | Kingdom | 181 | 13 | `NSI010000989`, `NSI010001322` |
| **L02** | `census_03_households_religion_marital_1934.csv` | Household Structure | 1934 | Kingdom (Urban/Rural) | 70 | 40 | `NSI010001323` |
| **L02** | `economy_01_industry_encouraged_1904.csv` | Early Industrialization | 1904 | Principality (10 Branches) | 10 | 35 | `NSI010000255` |
| **L02** | `economy_02_establishments_census_1926.csv` | Enterprise Census | 1926 | Kingdom (23 Branches, U/R) | 23 | 32 | `NSI010000921` |
| **L02** | `economy_03_land_ownership_1897_1908.csv` | Land Tenure | 1897, 1908 | Principality / Kingdom | 76 | 11 | `NSI010000441` |
| **L02** | `economy_04_farm_tenure_machinery_1926_1934.csv` | Agriculture and Mechanization | 1926, 1934 | Kingdom (Urban/Rural × Sizes) | 66 | 52 | `NSI010001058`, `NSI010001387` |
| **L02** | `economy_05_cooperatives_1890_1942.csv` | Cooperatives Demography | 1890–1942 (cohorts, 1941–42 status) | Kingdom (6 Sectors × U/R) | 24 | 38 | `NSI010001497` |
| **L02** | `households_01_budgets_3_classes_1925.csv` | Living Standards / Engel | Mar 1925 | 3 Social Classes × 7 Brackets | 1,617 | 12 | `NSI010014065` |
| **L02** | `housing_01_urban_materials_utilities_1934.csv` | Urban Housing and Utilities | 1934 | Kingdom and Urban Bulgaria | 132 | 11 | `NSI010007969` |
| **L02** | `justice_01_convicted_comparative_1910_1929.csv` | Criminal Justice | 1910–1911, 1920–1929 | Kingdom (5 Panels) | 636 | 12 | `NSI010000985` |
| **L02** | `labor_01_industrial_workers_wages_1904_1909.csv` | Labor, Wages and Strikes | 1904, 1909 | Kingdom (12 Sectors + Panels) | 74 | 42 | `NSI010014049` |
| **L02** | `military_02_conscript_cohorts_detail_1897_1911.csv` | Anthropometrics and Health | 1897–1911 | Kingdom | 1,362 | 9 | 14 volumes (`NSI010000167`–`NSI010000466`) |
| **L03** | `region_crosswalk_1880_1934.csv` | Admin Geography | 1880–1934 | 6 ER Depts → 22 → 12 → 16 → 7 | 26 | 9 | Official NSI census series |
| **L03** | `demography_01_eastern_rumelia_okruzi_1880_1885.csv` | Pre-Unification Census | 1880, 1885 | Eastern Rumelia (28–29 Okolii) | 57 | 34 | `NSI010000002`, `NSI010000033` |
| **L03** | `census_01_okruzi_1888_1900_comparative.csv` | Harmonized Regional Census | 1887, 1892, 1900 | 12 Harmonized Okruzi | 36 | 33 | `NSI010000284` |
| **L03** | `education_01_ottoman_macedonia_thrace_1893_1896.csv` | Trans-Border Education | 1893/94–1895/96 | 5 Ottoman Vilayets (Prim/Sec) | 30 | 40 | `NSI010000130`, `139`, `145` |
| **L03** | `households_01_budgets_16_okruzi_1925.csv` | Regional Living Standards | Mar 1925 | 15 Regions + Kingdom Total | 1,232 | 14 | `NSI010014065` |
| **L03** | `economy_01_farms_machinery_16_okruzi_1926.csv` | Regional Agriculture | 1926 | 16 Interwar Okruzi (U/R/Total) | 48 | 45 | `NSI010001058` |
| **L03** | `politics_01_elections_okrug_votes_1914_1923.csv` | Electoral Geography | 1914, 1919, 1920, Apr/Nov 1923 | 14–16 Okruzi × Parties | 547 | 16 | `NSI010000744`, `702`, `745` |

**Total:** `27` primary CSVs · `7,120` data rows · `102,329` cells · `61` distinct NSI source volumes.
