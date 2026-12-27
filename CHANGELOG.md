# Changelog & Researcher Diary — Censuses, Special Surveys & Thematic Statistical Publications (1880–1944)

All notable methodological revisions, archival discoveries, verification milestones, and schema updates for **DOI #2 (`10.5281/zenodo.25501203`)** are documented chronologically here, strictly separated from the conceptual methodology in [datasets/METHODOLOGY_EN.md](datasets/METHODOLOGY_EN.md) and [МЕТОДОЛОГИЯ.md](datasets/METHODOLOGY_BG.md).

---

## [v0.9.1-alpha] — 2026-12-27
- **Zero-leak blind-audit sampler (`datasets/audit/sample_blind_audit.py`):** Hardened column exclusions to strictly sample **Type 1 (`printed_primary`)** cells (with Type 2 fallback *only* for rate-only tables), eliminating all Type 3 curator-derived (`*_calc`, `trade_balance`) and Type 4 structural/dimension keys as well as prefix-named printed rates (`pct_*`, `rate_*`, `avg_*`, `mean_*`). Fixed all-row numeric scan and added `stratum_N` and `stratum_n` columns for Horvitz–Thompson design weighting alongside exact 95% Clopper–Pearson CIs.
- **Sample-size calibration (`n = 150` in DOI #2 · `450` pooled across 3-DOI archive):** Bankier (1988) $\sqrt{N_h}$ stratified probability allocation (`seed = 2026`) covering `26/26` eligible primary CSVs (`22,259` eligible primary cells; `0` missing/unmapped/OOB page pointers; `0` stray missingness markers).
- **4-type provenance taxonomy & documentation split:** Added explicit `Origin` tags across all `775` variable rows in `CODEBOOK.md` (enforced by `audit_integrity.py`), extracted `datasets/ARCHIVAL_FOOTNOTES.md` out of `METHODOLOGY_EN.md` (and fixed duplicate `## 7.` → `## 10.`), separated standalone `CHANGELOG.md`, added Cross-DOI Temporal Indexing & Join Rules to `CROSS_DOI_GUIDE.md`, and updated `datasets/audit/README.md` (`n = 150 / DOI`, `450` pooled).
- **SPSS, OWID/Gapminder & label fixes:** Restored/widened UTF-8 string widths across all `27` `.sav` files (`0` truncation); fixed ASCII `1.50+ lv (<=15)` → `1,50+ лв. (до 15 г.)` in `labor_01` `category_bg` (synced CSV/.sav/.xlsx); upgraded `indicators_national_owid.csv` to strict OWID Grapher `Entity,Code,Year` + `31` human-readable titles with units; removed stray `assembly` string column from `gapminder_16_okruzi_elections_panel_1914_1923.csv` and standardized `year` → `time` + readable titles across Gapminder regional CSVs and `README_GAPMINDER.md`.
  7. **Language architecture & ASCII code hygiene:** Standardized `social_position_code` in `census_02_active_pop_class_1910_1934.csv` (67 rows in Panel C, synced to `.sav` and `.xlsx`) from Cyrillic abbreviations (`с`, `п`, `сл`, `р`, ...) to consistent ASCII codes (`ind`, `aid`, `sal`, `wrk`, `ind_dep`, `aid_dep`, `sal_dep`, `wrk_dep`, `unspec_act`, `unspec_inact`) matching Panels A/B and `CODEBOOK.md`; moved `МЕТОДОЛОГИЯ.md` → ASCII `datasets/METHODOLOGY_BG.md` alongside `METHODOLOGY_EN.md`, added root `README_BG.md` for Bulgarian discoverability/SEO, and injected a permanent ASCII-only `*_code`/`flag_*` check into `datasets/audit_integrity.py`.
- **Verification:** `verify_all.py` (`3,308` checks, `0` errors) · `audit_integrity.py` (`2,700+` checks incl. 100% `Origin` coverage, `0` errors) · LF `SHA256SUMS.txt` refreshed.

---

## [v0.9.0-alpha] — 2026-12-21 / 2026-12-22
- Published alpha pre-release (`10.5281/zenodo.25501204`, Concept DOI `10.5281/zenodo.25501203`) and wired into the `bulgaria-statistics` Zenodo Community (`https://zenodo.org/communities/bulgaria-statistics`).
- Cross-linked all three companion Concept DOIs across `README.md`, `CITATION.cff`, `.zenodo.json`, and `CROSS_DOI_GUIDE.md`; enforced LF line endings via `.gitattributes`; passed `3,308` deterministic + `1,949` cross-artifact integrity checks (`0` errors).
