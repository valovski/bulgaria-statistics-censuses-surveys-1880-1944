# OWID & Gapminder Visualization Exports (DOI #2, 1880–1944)

All files in this directory are derived deterministically from the primary tables in `../../datasets/` (`0` imputation, `0` duplicate entity–time rows):

| File | Target Software / Format | Entities × Time | Notes |
| :--- | :--- | :--- | :--- |
| `indicators_national_owid.csv` | **Our World in Data (OWID Grapher)** (`Entity, Code, Year`) | Bulgaria (`BGR`), `1880–1944` | `31` human-readable indicators with explicit units |
| `gapminder_12_okruzi_census_panel_1887_1900.csv` | **Gapminder Offline** (`region, time`) | `12` Principality Okruzi, `1887–1900` | `8` demographic/literacy indicators |
| `gapminder_16_okruzi_elections_panel_1914_1923.csv` | **Gapminder Offline** (`region, time`) | `16` Kingdom Okruzi, `1914–1923` | `3` electoral-competition indicators (pure numeric, stray text columns removed) |
| `indicators_16_okruzi_interwar_profile_1923_1926.csv` | **Static regional profile** (`region, year`) | `16` Okruzi cross-section (`1923–1926`) | Suitable for static scatter/bubble comparison |
| `indicators_cooperatives_survival_1890_1942.csv` | **Derived analytical cohort table** *(not direct Gapminder/OWID import)* | Foundation cohorts × sector × settlement | Cohort survival analysis (`coops_founded`, `coops_active_1942`, survival rate) |
| `indicators_metadata.csv` | **Indicator dictionary** | `58` rows | Maps original indicator code → readable title, exact formula, unit, and source CSV |
