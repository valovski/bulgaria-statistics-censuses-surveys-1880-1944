# OWID & Gapminder Derived Indicators Guide (`exports/owid_gapminder/`)

## Design Philosophy (Why Derived Exports Are Separate from `datasets/`)

Canonical tables in `datasets/` preserve **100% raw primary counts and values** as printed by the NSI (`1880–1944`). However, raw counts (e.g., total iron plows per Okrug, total urban tuberculosis deaths, or nominal Gold Leva exports) are not directly comparable across regions or decades without normalization.

To serve both **archival historians** (who require untouched diplomatic primary tables) and **comparative analysts / educators** (who need plug-and-play rates and ratios for Gapminder Tools Offline, Our World in Data Grapher, Clio Infra, R, or Tableau), this directory provides **reproducible, denominator-safe derived indicators** generated automatically from the canonical CSVs by [`build_indicators.py`](build_indicators.py).

---

## Strict Denominator & Regime Hygiene Rules

1. **Exact Internal Denominators Only:** Every percentage, ratio, and per-1,000 rate is computed strictly from matching numerators and denominators inside the *same* primary NSI table (e.g., urban cause-specific mortality `%` uses total urban deaths as denominator rather than mixing urban deaths with total national population; `tractors_per_1000` uses exact `farms_total` per Okrug).
2. **Inflation-Invariant Economic Indicators:** Nominal leva trade and budget series are never plotted across pre-WWI Gold Lev / interwar Paper Lev / WWII inflation regimes; instead, we export bilateral trade shares (`%` of imports/exports), export/import coverage ratio (`%`), and Engel food budget shares (`%`).
3. **Zero Fabricated Interpolations:** Missing years remain genuinely empty (`""`), never linearly interpolated.
4. **No Duplicate `(entity, year)` Collisions:** Because `1923` held two parliamentary elections (`XX Apr 1923` pre-coup and `XXI Nov 1923` post-coup), the 1D time-series exports use `XX Apr 1923` for `year = 1923`; both 1923 elections remain preserved in full inside `datasets/`.

---

## Files in This Directory

| File | Granularity | Rows | Description |
| :--- | :--- | ---: | :--- |
| [`indicators_national_owid.csv`](indicators_national_owid.csv) | `entity, code, year` (`Bulgaria`, `BGR`) | 44 years × 31 indicators | Native OWID / Gapminder format: trade partner shares & coverage (`1886–1905`), Orthodox divorce shares (`1886–1900`), emigration shares (`1893–1902`), conscript literacy, fitness, **mean height (cm), early-marriage % & agrarian share % across 14 cohorts (`1897–1911`)**, parliamentary election vote shares & Laakso–Taagepera `ENP` (`1908–1923`), urban proportional mortality `%` (`1927–1944`), wartime industrial electrification & mining employment share (`1939–1944`). |
| [`indicators_subnational_gapminder.csv`](indicators_subnational_gapminder.csv) | `region, year, admin_regime` | 112 rows | Bubble-chart ready subnational panel: `1887/1892/1900` 12-Okruzi density, urbanization `%`, literacy `%` (All/M/F), Orthodox & Muslim `%`; `1925` 16-Okruzi Engel food share `%` & spending per CU; `1926` 16-Okruzi avg farm size, rented land `%`, iron-plow share `%`, tractors/threshers/harvesters/dikani per 1,000 farms; `1914–1923` Okrug `ENP`, BZNS `%`, Communist `%`. |
| [`indicators_cooperatives_survival_1890_1942.csv`](indicators_cooperatives_survival_1890_1942.csv) | `foundation_cohort, sector_en, settlement_type` | 132 rows | 52-year institutional survival curves of `7,353` Bulgarian cooperative societies (`1890–1942`) by sector and urban/rural status. |
| [`indicators_metadata.csv`](indicators_metadata.csv) | 1 row = 1 indicator (exact 1:1 join) | 54 definitions | Exact mathematical formula, unit, canonical source CSV, and historical/boundary caveat for every single derived indicator column across all 3 CSVs (zero wildcards). |
| [`build_indicators.py`](build_indicators.py) | Zero-dependency Python 3 | — | Run `python exports/owid_gapminder/build_indicators.py` from repo root to deterministically regenerate all 4 CSVs from `datasets/`. |

---

## Loading into Gapminder Tools Offline

1. Open **Gapminder Tools Offline** → **Charts → New chart → Your own data → CSV file**.
2. Choose **Time goes down** (`indicators_national_owid.csv` or `indicators_subnational_gapminder.csv`).
3. For `indicators_subnational_gapminder.csv`, plot **X = `farms_iron_plow_share_pct`**, **Y = `farms_tractors_per_1000`** (or **X = `urban_share_pct`**, **Y = `literacy_rate_female_pct`**, **Size = `pop_total`**) to visualize Bulgaria's stark regional modernization gradients (`1887–1926`).
