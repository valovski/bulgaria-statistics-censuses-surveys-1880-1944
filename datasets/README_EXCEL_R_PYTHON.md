# CSV, Excel, R, Python & Frictionless Data Guide (`v1.0.0`)

This document transparently specifies every file format, encoding, missing-value representation, Excel worksheet mapping, and programmatic loading workflow in `bulgaria-statistics-monographs-1880-1944`.

---

## 1. Canonical CSV Format (`datasets/*/tables/*.csv`, 27 files)

- **Encoding & Line Endings:** Strict **UTF-8 without BOM**, RFC 4180 comma-separated, Unix LF (`\n`) line endings — verified programmatically by [`verify_all.py`](verify_all.py) across all 27 files.
- **Variable Names:** Lowercase ASCII `snake_case`, 100% identical across CSV, Excel headers, `datapackage.json`, and SPSS `.sav` files (`0` renamed/truncated columns).
- **Missingness & Zero Semantics:**
  - `0` = verified true zero (original NSI printed `—`).
  - `""` (empty cell) = missing, uncollected, or structurally inapplicable (original NSI printed `.`, `...`, or blank).
  - Zero forbidden placeholder strings (`"NA"`, `"N/A"`, `"null"`, `"NaN"`, `"-"`, `"..."`) exist anywhere in the 27 CSVs.

---

## 2. Pre-Formatted Microsoft Excel Workbooks (`.xlsx`, 3 Workbooks)

For Excel users (especially on Windows where double-clicking a no-BOM UTF-8 CSV can misread Bulgarian Cyrillic), open the **three pre-formatted multi-sheet `.xlsx` workbooks** directly:

| Layer | Excel Workbook | Sheets | Contents |
| :--- | :--- | ---: | :--- |
| **Layer 01** | `datasets/01_national_time_series/bulgaria_monographs_national_time_series.xlsx` | `Summary` + 7 tables | National time series (`1886–1944`) |
| **Layer 02** | `datasets/02_structural_crosstabs_surveys/bulgaria_monographs_structural_surveys.xlsx` | `Summary` + 13 tables | Structural micro-censuses, budgets, cooperatives, justice & labor |
| **Layer 03** | `datasets/03_subnational_regions/bulgaria_monographs_subnational_regions.xlsx` | `Summary` + 7 tables | Subnational Okruzi/Okolii/Vilayets + 1880–1934 crosswalk |

**Excel Formatting & Missing-Value Guarantee:**
- **True Blanks (`None`):** Missing values are written as genuine empty Excel cells (`None`), never as `"NA"` text strings and never as `0`. Excel `AVERAGE()`, `COUNT()`, `SUM()`, and PivotTables automatically ignore true blanks.
- **Native Numeric Types:** Integers and floating-point values are stored as native Excel numbers (not text).
- **Sheet Names:** Because Excel enforces a 31-character worksheet name limit, long canonical CSV stems are cleanly truncated to 28 characters on tab names; the `Summary` tab in every workbook (and [`spss_excel_format_manifest.csv`](spss_excel_format_manifest.csv)) maps every Excel sheet name 1-to-1 to its exact canonical CSV filename.
- **Opening Raw CSVs in Excel (if needed):** Use **Data → From Text/CSV → File Origin: `65001: Unicode (UTF-8)` → Delimiter: Comma**.

---

## 3. Python (`load_datasets.py`, Pandas & `pyreadstat`)

```python
from load_datasets import list_tables, load_table, load_owid_national, load_gapminder_subnational

# Load any of the 27 canonical CSVs (missing "" parsed as NaN, zero preserved as 0)
farms = load_table("economy_01_farms_machinery_16_okruzi_1926")
coops = load_table("economy_05_cooperatives_1890_1942")

# Load derived OWID / Gapminder indicators
owid = load_owid_national()
gap = load_gapminder_subnational()
```

To read native SPSS `.sav` files with DDI variable labels in Python:
```python
import pyreadstat
df, meta = pyreadstat.read_sav("datasets/03_subnational_regions/spss/economy_01_farms_machinery_16_okruzi_1926.sav")
print(meta.column_names_to_labels["mach_iron_plows"])
```

---

## 4. R (`load_datasets.R`, Base R / Tidyverse / `haven`)

```r
source("load_datasets.R")
list_tables()

farms <- load_table("economy_01_farms_machinery_16_okruzi_1926")
owid  <- load_owid_national()

# Or read native SPSS .sav with full DDI labels via haven:
library(haven)
farms_sav <- read_sav("datasets/03_subnational_regions/spss/economy_01_farms_machinery_16_okruzi_1926.sav")
```

---

## 5. Frictionless Data Package (`datapackage.json`) & Integrity (`SHA256SUMS.txt`)

- [`../datapackage.json`](../datapackage.json) follows **Frictionless Data Package 1.0**, declaring exact field types (`integer`, `number`, `string`), `missingValues: [""]`, row counts, CC BY 4.0 license, and creator ORCID for all 27 canonical CSVs.
- [`../SHA256SUMS.txt`](../SHA256SUMS.txt) provides cryptographic SHA-256 checksums for every CSV, Excel workbook, SPSS `.sav`, OWID/Gapminder export, `datapackage.json`, `catalog.csv`, and `spss_excel_format_manifest.csv`.
- Run `python datasets/verify_all.py` (zero external dependencies) to re-verify all `3,207` structural and arithmetic checks.
