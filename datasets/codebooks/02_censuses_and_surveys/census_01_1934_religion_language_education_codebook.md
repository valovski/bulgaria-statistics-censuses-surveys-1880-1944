# Per-Table Codebook: `census_01_1934_religion_language_education.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/census_01_1934_religion_language_education.csv`](../../02_censuses_and_surveys/tables/census_01_1934_religion_language_education.csv) (`621` rows × `14` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 6. Налично население въ Царството по вѣроизповѣдание и говоримъ езикъ — / 12. Налично население въ Царството и областитѣ, по говоримъ езикъ и грамотность
- **Printed Title (FR):** Population présente dans le Royaume par religion et par langue parlée / Population présente dans le Royaume et les régions administratives, d'après la langue parlée et le degré d'instruction
- **Source Volume / Pages:** NSI010000901 pp. pp. 22-23; NSI010000901 pp. pp. 46-47
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Преброяване на населението — 1934 | Recensement de la population — 1934 | Population census year | — | — | 0 | `1934` |
| 2 | `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | — | 0 | `A_religion_x_language_nation...`, `B_literacy_x_language_settle...`, `C_literacy_x_language_oblast` |
| 3 | `scope` | string | `nominal` | `structural_key` | Цѣлото население — / Градско население — / Селско население — / Область Бургасъ — | Population totale / Population urbaine / Population rurale / Région de Bourgas | Territorial or settlement scope (Kingdom, Urban, Rural, Oblast) | — | — | 0 | `Kingdom Total`, `Urban`, `Rural` |
| 4 | `age_group` | string | `nominal` | `structural_key` | Цѣлото население / Население на възрасть 10 и повече години | Population totale / Population à l'âge de 10 ans et au-dessus | Age scope (total population vs age 10 years and above) | — | — | 0 | `All ages`, `Age 10+` |
| 5 | `language_bg` | string | `nominal` | `structural_key` | Говоримъ езикъ | Langue parlée | Spoken language in Bulgarian | — | — | 0 | `Български`, `Полски`, `Руски` |
| 6 | `language_en` | string | `nominal` | `structural_key` | Говоримъ езикъ | Langue parlée | Spoken language in English | — | — | 0 | `Bulgarian`, `Polish`, `Russian` |
| 7 | `attribute_domain` | string | `nominal` | `structural_key` | — | — | Cross-tabulated attribute domain (Religion or Literacy) | — | — | 0 | `Religion`, `Literacy` |
| 8 | `attribute_bg` | string | `nominal` | `structural_key` | вѣроизповѣдание / Грамотность | religion / Degré d'instruction | Religion or literacy category in Bulgarian | — | — | 0 | `Източноправославно`, `Католическо`, `Протестантско` |
| 9 | `attribute_en` | string | `nominal` | `structural_key` | вѣроизповѣдание / Грамотность | religion / Degré d'instruction | Religion or literacy category in English | — | — | 0 | `Eastern Orthodox`, `Catholic`, `Protestant` |
| 10 | `males` | integer | `scale` | `printed_primary` | мѫже / м | hom. / h | Present population, males | — | — | 0 | `2543938`, `20116`, `2445` |
| 11 | `females` | integer | `scale` | `printed_primary` | жени / ж | fem. / f | Present population, females | — | — | 0 | `2528670`, `20563`, `2538` |
| 12 | `total` | integer | `scale` | `curator_derived` | общо | total | Present population, total (both sexes) | **D1:** Rule 2 hybrid sum: males + females on 432 rows of Panels B and C (NSI010000901 pp. 46-47 Table 12 prints м/ж only per language); Panel A (189 rows, pp. 22-23) directly printed 1:1 | — | 0 | `5072608`, `40679`, `4983` |
| 13 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010000901` |
| 14 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 22-23`, `pp. 46-47` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`total` (`D1`):** Rule 2 hybrid sum: males + females on 432 rows of Panels B and C (NSI010000901 pp. 46-47 Table 12 prints м/ж only per language); Panel A (189 rows, pp. 22-23) directly printed 1:1
