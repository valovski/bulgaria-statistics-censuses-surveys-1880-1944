# Audit Trail & Source Verification Guide

## Zero Third-Party Image Redistribution Policy
In strict compliance with open-data licensing hygiene, **no scanned page images (PNG/JPEG) or PDF copies from the National Statistical Institute of Bulgaria (NSI) Digital Library are committed or redistributed in this folder**.

## Three-Layer Public Verification Protocol
1. **Deterministic Arithmetic & Cross-Layer Verification (`../verify_all.py`):**
   - Executes **`3,308` deterministic checks** across all `27` primary CSVs (`0` errors, `17` documented original NSI printing quirks preserved verbatim).
2. **Cross-Artifact Integrity Gate (`../audit_integrity.py`):**
   - Executes **`1,945` automated checks** enforcing CSV hygiene, UNGEGN (2012) transliteration consistency, 1:1 `CODEBOOK.md` coverage, zero dead pairs across all regional/cohort OWID/Gapminder exports, R loader path integrity, zero third-party scan leaks, and full `SHA256SUMS.txt` cryptographic verification (`0` errors).
   - Both `verify_all.py` and `audit_integrity.py` run automatically on every commit via GitHub Actions CI (`.github/workflows/verify.yml`).
3. **Reproducible Seeded Stratified Blind Visual Audit (`sample_blind_audit.py`):**
   - **Reproducible sampling script:** Run `python datasets/audit/sample_blind_audit.py --out audit_sample_seed2026_n300.csv` to deterministically reproduce the exact `n = 300` sampled cell coordinates (`seed = 2026`).
   - **Sampling frame & exclusions:** Excludes `region_crosswalk_1880_1934.csv` and `catalog.csv`; excludes aggregate/total rows (`Total`, `Kingdom Total`, `Общо`, `Ensemble`) whenever non-total rows exist; excludes derived/percentage/rate/flag/sum columns so every sampled cell is an independent, non-summing primary transcribed value (falling back to printed rates/percentages only where a table has no other numeric columns).
   - **Stratification:** Guarantees a minimum floor (`2` cells) across all `26` eligible primary CSVs (`62` Layer 01 · `152` Layer 02 · `86` Layer 03), with remaining quota allocated proportionally to $\sqrt{N_i}$ (largest-remainder tie-breaking) and shuffled via Python stdlib `random.Random(2026)`.
   - **Archival zero-cell rule:** In printed NSI statistical publications, a printed dash (`—` or `-`) in a numeric count cell denotes a true zero (`0`); matching `0` against a printed dash in that exact row and column counts as a verbatim match.
   - **Statistical precision:** Cell-level verbatim accuracy is reported with exact conservative **95% Clopper–Pearson binomial confidence intervals** (valid at `0` errors without normal-approximation distortion).
   - Prior to freezing `v1.0.0` on Zenodo, the completed pure-text audit log (`audit_sample_seed2026_n300.csv`, zero scan images) and exact Clopper–Pearson 95% CI benchmark will be committed to this directory.

## How to Independently Audit Any Cell
1. Look up the NSI identifier (`NSI01000xxxx`) in [`../../catalog.csv`](../../catalog.csv).
2. Open the direct NSI Digital Library link (`https://statlib.nsi.bg/bg/lister.php?iid=NSI01000xxxx`).
3. Navigate to the printed page number cited in the row's `source_pages` / `source_ref` column.
