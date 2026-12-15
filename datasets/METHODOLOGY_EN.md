# Methodology & Technical Validation

> **Documentation Status Note:** This methodology specification was drafted with LLM assistance based on the actual extraction pipeline executed in December 2026 and is undergoing final manual line-editing by the curator ahead of Zenodo v1.0.0 freezing and data paper submission.

## 1. Scope, Selection Criteria & Visual Transcription Pipeline (0% Raw OCR for Numbers)

**Scope & AI-Assisted Table Selection Disclosure:** From the `535` digitized pre-1945 thematic monographs, censuses, and surveys in the NSI Digital Library (`1880–1944`), table selection followed an explicit two-stage triage (programmatic catalog inventory + visual inspection of bilingual Bulgarian–French Tables of Contents across candidate series, assisted by an LLM to prioritize high-utility series for historical sociology, demography, political history, and economic history; final inclusion/exclusion decisions validated by the curator). Accordingly, this archive is a **curated core research collection (`27` primary CSVs from `61` primary monographs)** rather than an exhaustive digitization of every local ledger; full inclusion/exclusion rationale is documented in [`PROVENANCE_AND_EXCLUSIONS.md`](PROVENANCE_AND_EXCLUSIONS.md) and [`../catalog.csv`](../catalog.csv).

Historical Bulgarian statistical monographs (`1880–1944`) use archaic pre-1945 Cyrillic orthography (`ѣ`, `ѫ`, trailing `ъ`/`ь`), bilingual Bulgarian–French headers, dense multi-level spans, faint hairline dots/dashes, and variable letterpress ink density. Standard OCR engines introduce high digit-substitution rates (`3`/`8`, `5`/`6`, `0`/`6`) and column-shift errors on such tables.

Accordingly, **zero raw OCR output was used for numeric transcription**:
1. **High-Resolution Page Rendering:** Every selected source table was rendered from the original archival PDFs (`NSI Digital Library`, `statlib.nsi.bg`) into `200–360 DPI` PNG page images using PyMuPDF (`fitz`).
2. **Multimodal Visual Reading:** Tables were transcribed visually directly from the rendered PNGs using Google Gemini multimodal vision (December 2026), cross-checking Bulgarian and French column headers whenever bilingual headings were present.
3. **Orthogonal Deterministic Checksums (`verify_all.py`):** Every transcribed table was passed through row-level, column-level, 3D-margin (`Urban + Rural = Total`, `Male + Female = Total`, `sum(categories) = Grand Total`), and **cross-layer** consistency checks (`3,308` automated checks in [`verify_all.py`](verify_all.py)).
4. **Targeted Ultra-High-DPI Re-Inspection (`400–600 DPI`):** Whenever any deterministic check diverged from a printed total by even `1` unit, a zoomed `400–600 DPI` crop of the exact printed row/cell was generated and visually re-read. This resolved every transcription slip to `0` error and forensically confirmed `17` genuine original NSI printing/addition typos.

## 2. Diplomatic Transcription Standard (`[QUIRK]` Policy)

Following modern historical data curation standards, **confirmed original NSI printing errors are never silently altered**:
- Printed values are preserved verbatim in the primary CSVs, with the exact discrepancy documented in `source_note`, logged explicitly as `[QUIRK]` in [`verify_all.py`](verify_all.py), and cataloged in [`CODEBOOK.md`](CODEBOOK.md).
- Where a printed summary line omitted an entire administrative unit (e.g., `NSI010000145` p. 66 omitting Salonica Sandjak from the printed Salonica Vilayet Primary subtotal) or transposed two printed row labels (e.g., `NSI010000145` p. 84 swapping Skopje and Salonica Secondary recap labels), the primary dataset records the verified unit-table reconstruction while explicitly documenting the exact printed typo in `source_note` and `CODEBOOK.md`.

## 3. Missingness Semantics Across Formats

| Original NSI Print Symbol | Statistical Meaning | Primary CSV | Excel `.xlsx` | SPSS `.sav` | Python / R |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `—` (em-dash / horizontal bar) | **True zero** (`0` occurrences) | `0` | `0` (numeric) | `0` (numeric) | `0` |
| `.`, `...`, blank cell, or uncollected category | **Not available / not tabulated / not applicable** | `""` (empty string) | `None` (true blank cell) | `SYSMIS` (row preserved intact) | `NaN` / `NA` |

No placeholder strings (`"NA"`, `"N/A"`, `"null"`, `"-"`, `"..."`) are permitted anywhere in the 27 primary CSVs (enforced automatically by `verify_all.py`).

## 4. Boundary, Territory & Currency Regime Discipline

Researchers using these monographs across `1880–1944` must account for five major structural breaks:
1. **1885 Unification:** Pre-1885 Eastern Rumelia (`demography_01_eastern_rumelia_okruzi_1880_1885.csv`) was an autonomous Ottoman province distinct from the Principality of Bulgaria.
2. **1901 Administrative Reform:** `22` early Okruzi were consolidated into `12` Okruzi (`96,345.5 km²`). `census_01_okruzi_1888_1900_comparative.csv` uses NSI Director P. Germanov's (1907) official retroactive harmonization of `1887`, `1892`, and `1900` onto identical 1901 Okrug borders.
3. **1913–1919 Territorial Shifts:** Balkan Wars (addition of Pirin Macedonia, Western Thrace, Rhodopes; loss of Southern Dobruja to Romania in 1913) and Treaty of Neuilly (1919 loss of Western Thrace, Strumitza, Western Outlands). Electoral districts (`Gumuldjina`, `Odrin`, `Strumitza` in `1914/1919` vs `Mastanli`, `Pashmakli`, `Petrich` in `1920–1923`) reflect exact contemporaneous jurisdictions.
4. **1934 Administrative Reform & 1940 Treaty of Craiova:** `16` interwar Okruzi were consolidated into `7` Oblasti in May 1934 (mapped in `region_crosswalk_1880_1934.csv`); Southern Dobruja was restored in September 1940 (affecting `1941–1944` wartime industry, urban deaths, and cooperatives).
5. **Currency Regimes:** Pre-WWI monetary tables (`1886–1905` trade, `1904` industry, `1909` wages) are denominated in **Gold Leva** (`1 gold lev = 1 French franc`); interwar and WWII tables (`1925` budgets, `1939–1944` industry) are denominated in **Paper / Stabilized Leva** (subject to post-WWI and WWII inflation).

## 5. Derived OWID / Gapminder Exports (`exports/owid_gapminder/`)

Primary tables in `datasets/` remain 100% raw primary counts. Derived ratios, shares, Effective Number of Parties (`ENP`), per-1,000-farm mechanization indices, and cooperative survival curves are isolated in `exports/owid_gapminder/` and built transparently by `build_indicators.py`. Every derived indicator uses an **exact internal denominator** from the same primary source (e.g., proportional urban mortality `%` rather than dividing urban deaths by national population; bilateral trade `%` shares rather than unadjusted nominal currency across regimes).

## 6. Cross-DOI Reconciliation with Companion Statistical Yearbooks Archive (`1880–1942`)

This monograph archive (DOI #2) is the direct companion to the 23-volume *Statistical Yearbooks* archive ([`valovski/bulgaria-statistics-1880-1942`](https://github.com/valovski/bulgaria-statistics-1880-1942), DOI `10.5281/zenodo.24783494`). Cross-repository reconciliation on overlapping historical domains confirms exact fidelity and explicitly distinguishes primary monograph revisions from retrospective Yearbook vintages:

| Overlapping Domain | DOI #2 (Primary Monographs) | DOI #1 (Statistical Yearbooks) | Reconciliation Note |
| :--- | :--- | :--- | :--- |
| **1934 Census Total Population** | `6,077,939` (`3,053,893` M / `3,024,046` F; `census_01_1934_religion_language_education.csv`) | `6,077,939` (`3,053,893` M / `3,024,046` F; `census_03_age_urbanization_1880_1934.csv`) | **Exact match (`±0`)** to the single person. |
| **1934 Households Total** | `1,284,993` (`365,059` Urban + `919,934` Rural; `census_03_households_religion_marital_1934.csv`) | `1,284,943` (`households_01_size_by_class_1934.csv`, `1942_Г34` p. 33) | Exact `-50` difference independently confirms the documented `1942_Г34` p. 33 original print typo (`336` vs. `386`). |
| **1926 Farms (16 Okruzi)** | `750,613` farms, `42,910,815.6` dca (`economy_01_farms_machinery_16_okruzi_1926.csv`, **definitive** 1935 monograph `NSI010001189`) | `734,191` farms, `44,699,870.2` dca (`okruzi_03_socioeconomic_profile_1926_1930.csv`, `1931_Г23` **preliminary** 1926 vintage) | Authentic **definitive monograph vs. preliminary Yearbook vintage revision** (`+16,422` farms in final monograph); use DOI #2 for definitive 1926 agrarian totals. |
| **1891–1905 Foreign Trade** | Exact single gold leva across 19 bilateral partners (`economy_01_trade_partners_1886_1905.csv`; e.g., 1895 imports `69,020,295`) | Rounded to `1,000` gold leva (`economy_06_foreign_trade_1891_1941.csv`; 1895 imports `69,020k`) | **Exact match** to the rounded thousand leva across all overlapping years (`1891–1905`). |
| **1908–1923 Parliamentary Elections** | Party-level national votes & seats (`1908–1923`) + Okrug × party tallies (`1914–1923`) | Aggregate electorate, turnout & seats (`1903–1940`) | **Complementary granularity** (partisan fragmentation / ENP in DOI #2; long-run turnout in DOI #1). |

## 7. Planned Manual Blind Audit (Pre-Data-Paper Release)

Prior to freezing the formal Zenodo release for peer-reviewed data paper submission, the curator will execute a stratified random cell-level blind audit (`n = 300` independent, non-summing cells drawn across all 3 layers against original NSI page renders, `seed = 2026`) to report exact empirical cell-level accuracy, Clopper–Pearson 95% confidence intervals, and error profile in [`audit/README.md`](audit/README.md).

### Transliteration Standard (Bulgarian Cyrillic to Latin)
All English-language geographic, administrative, and institutional transliterations (`*_en` columns, variable names, and documentation) follow the official **Bulgarian Law on Transliteration (2009) — Streamlined System (*Обтекаема система*)**, endorsed internationally by **UNGEGN Resolution X/6 (2012)** and **BGN/PCGN (2013)** (e.g., *Vratsa*, *Tarnovo*, *Shumen*, *Kyustendil*, *Kardzhali*, *Pazardzhik*, *Strumitsa*, *Gyumyurdzhina*, *okrug*, *oblast*, *chitalishta*). Original Bulgarian Cyrillic strings (`*_bg`)—and verbatim archival French spellings (`*_fr`) where printed in the bilingual NSI originals—are preserved alongside the standardized English columns without alteration.
