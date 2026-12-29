# OWID and Gapminder Visualization Exports — DOI #2 (`1880–1944`, `v0.9.1-alpha`)

> **Derivative visualization export notice:** All files in this directory are secondary, visualization-ready exports derived from the authoritative primary CSV tables in `datasets/`. For exact verbatim archival values, cell-level derivation provenance, and source page citations, always reference the primary CSVs, `datasets/codebook_master.csv`, and `datasets/cell_derivation_manifest.csv`.

All files in this directory are derived deterministically from the verified primary CSVs in `../../datasets/` (`0` imputation, `0` duplicate entity–time rows):

---

## 1. Export Inventory

| File | Target Software / Format | Entities × Time | Notes |
| :--- | :--- | :--- | :--- |
| `indicators_national_owid.csv` | **Our World in Data (OWID Grapher)** (`Entity, Code, Year`) | Bulgaria (`BGR`), `1880–1944` | `31` human-readable indicators with explicit units |
| `gapminder_12_okruzi_census_panel_1887_1900.csv` | **Gapminder Offline** (`region, time`) | `12` Principality Okruzi, `1887–1900` | `8` demographic/literacy indicators |
| `gapminder_16_okruzi_elections_panel_1914_1923.csv` | **Gapminder Offline** (`region, time`) | `16` Kingdom Okruzi, `1914–1923` | `3` electoral-competition indicators (pure numeric, stray text columns removed) |
| `indicators_16_okruzi_interwar_profile_1923_1926.csv` | **Static regional profile** (`region, year`) | `16` Okruzi cross-section (`1923–1926`) | Suitable for static scatter/bubble comparison |
| `indicators_cooperatives_survival_1890_1942.csv` | **Derived analytical cohort table** *(not direct Gapminder/OWID import)* | Foundation cohorts × sector × settlement | Cohort survival analysis (`coops_founded`, `coops_active_1942`, survival rate) |
| `indicators_metadata.csv` | **Indicator dictionary** | `58` rows | Maps original indicator code → readable title, exact formula, unit, and source CSV |

---

## 2. Design Hygiene and Regeneration

- **Denominator and currency-regime safety:** Every indicator uses an exact internal denominator from the same primary table (never splicing gold and paper leva or mixing urban deaths with national population).
- **Deterministic rebuild:** Run `python exports/owid_gapminder/build_indicators.py` from the repository root to regenerate all files in this folder.
