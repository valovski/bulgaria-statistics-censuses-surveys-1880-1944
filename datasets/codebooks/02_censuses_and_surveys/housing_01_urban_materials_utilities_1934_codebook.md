# Per-Table Diplomatic Codebook: `housing_01_urban_materials_utilities_1934.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/housing_01_urban_materials_utilities_1934.csv`](../../02_censuses_and_surveys/tables/housing_01_urban_materials_utilities_1934.csv) (`132` rows × `11` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 1. Брой на сградитѣ по начинъ на използуването — по околии —
- **Printed Title (FR):** Nombre des bâtiments d'après le mode d'utilisation — par arrondissements / Nombre des bâtiments par étages, d'après les années de construction et le mode d'utilisation / Nombre des bâtiments par étages, matériaux des murs extérieurs et mode d'utilisation
- **Source Volume / Pages:** NSI010007969 pp. pp. 8-9; NSI010007969 pp. p. 63; NSI010007969 pp. p. 147; NSI010007969 pp. p. 175 (+ 1 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Преброяване на сградитѣ — 1934 | Recensement des bâtiments — 1934 | Buildings census year (1934) | — | — | 0 | `1934` |
| 2 | `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | — | 0 | `A_kingdom_buildings_by_use`, `B_urban_construction_era`, `C_urban_wall_materials` |
| 3 | `scope` | string | `nominal` | `structural_key` | въ града / въ селата / Общо | dans la ville / dans les villages / Total | Settlement scope (urban vs rural) | — | — | 0 | `Urban`, `Rural` |
| 4 | `stories_group` | string | `nominal` | `structural_key` | — | Bâtiments d'après le nombre des étages (D'un étage / De deux étages / De trois étages et plus / Total) | Buildings by number of stories | — | — | 0 | `All stories`, `1 story`, `2 stories` |
| 5 | `attribute_domain` | string | `nominal` | `structural_key` | — | — | Building attribute domain | — | — | 0 | `Building_Use`, `Construction_Era`, `Wall_Material` |
| 6 | `category_bg` | string | `nominal` | `structural_key` | Жилищни сгради -> само за живѣене (обикновени кѫщи / други сгради за живеене / обслужващи домакинството) / Нежилищни сгради / отъ камъкъ, отъ тухли... | Bâtiments destinés à l'habitation -> seulement pour habitation (maisons ordinaires / autres bâtiments d'habitation / utilisés par le ménage) / Bâtiments non destinés à l'habitation / matériaux des murs extérieurs | Building use, construction era, or exterior wall material category in Bulgarian | — | — | 0 | `Жилищни — обикновени къщи`, `Жилищни — други сгради за жи...`, `Жилищни — обслужващи домакин...` |
| 7 | `category_en` | string | `nominal` | `structural_key` | Жилищни сгради / Нежилищни сгради | Bâtiments destinés à l'habitation / Bâtiments non destinés à l'habitation | Building use, construction era, or exterior wall material category in English | — | — | 0 | `Residential only — ordinary ...`, `Residential only — other dwe...`, `Residential only — household...` |
| 8 | `value` | integer | `scale` | `printed_primary` | Брой на сградитѣ / всичко | Nombre des bâtiments / total | Count of buildings, dwellings, or rooms | — | — | 0 | `211255`, `2327`, `18720` |
| 9 | `unit` | string | `nominal` | `structural_key` | — | — | Measurement unit (buildings, dwellings, or rooms) | — | — | 0 | `buildings`, `dwellings`, `rooms` |
| 10 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010007969` |
| 11 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page reference | — | — | 0 | `pp. 8-9`, `p. 63`, `p. 147` |
