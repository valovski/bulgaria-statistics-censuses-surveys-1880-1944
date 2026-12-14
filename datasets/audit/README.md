# Audit Trail & Source Verification Guide

## Zero Third-Party Image Redistribution Policy

In strict compliance with open-data licensing hygiene, **no scanned page images (PNG/JPEG) or PDF copies from the National Statistical Institute of Bulgaria (NSI) Digital Library are committed or redistributed in this folder**.

## How to Independently Audit Any Cell

Every canonical row in `datasets/` includes explicit provenance columns (`source_nsi_id` / `source_ref` / `source_volume` and `source_pages` / `source_page`). To audit any value against the original printed NSI monograph:

1. Look up the NSI identifier (`NSI01000xxxx`) in [`../../catalog.csv`](../../catalog.csv).
2. Open the direct NSI Digital Library link (`https://statlib.nsi.bg/bg/lister.php?iid=NSI01000xxxx`).
3. Navigate to the printed page number cited in the row's `source_pages` column.
4. Run `python datasets/verify_all.py` locally to reproduce all `3,308` deterministic arithmetic, structural, missingness, and cross-layer checks (`0` errors, `17` documented original printing quirks).

## Planned Stratified Blind Audit Log

Following completion of the curator's stratified random blind audit (`n = 300` cells across Layers 01–03, fixed PRNG seed `2026`), the pure text/CSV audit log (`blind_audit_summary.csv`, containing only cell coordinates, transcribed values, verbatim-match flags, and Wilson 95% confidence intervals — zero scan images) will be added to this directory prior to the formal Zenodo data-paper release.
