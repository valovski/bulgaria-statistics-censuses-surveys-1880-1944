# Per-Table Diplomatic Codebook: `census_02_active_pop_class_1910_1934.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/census_02_active_pop_class_1910_1934.csv`](../../02_censuses_and_surveys/tables/census_02_active_pop_class_1910_1934.csv) (`181` rows × `13` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** Активното население на Царството, споредъ положен. въ занятието, по главни категории професии / 1. Налично население на Царството по занятие (клонъ на стопанска дейность), положение въ занятието и възрасть
- **Printed Title (FR):** 1. Population présente du Royaume par profession (branche de l'activité économique), d'après la situation dans la profession et l'âge
- **Source Volume / Pages:** NSI010000989 pp. pp. 2-3; NSI010001322 pp. pp. 2-10
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | — | 0 | `A_active_6_sectors_1910_1926`, `B_active_10_divisions_1920_1...`, `C_total_pop_9_domains_1934` |
| 2 | `year` | integer | `scale` | `structural_key` | 1926, 1920, 1910 / Преброяване на населението — 1934 | Recensement de la population — 1934 | Population census year | — | — | 0 | `1910`, `1920`, `1926` |
| 3 | `activity_status` | string | `nominal` | `structural_key` | Активното население / Положение въ занятието | Situation dans la profession | Economic activity status (active vs dependent/inactive) | — | — | 0 | `Active`, `Inactive_Dependent` |
| 4 | `sector_bg` | string | `nominal` | `structural_key` | Главни категории професии / Области и клонове на стопанска дейность | Domaines et branches d'activité économique | Occupation category or economic activity branch in Bulgarian | — | — | 0 | `Земеделие и селско стопанств...`, `Индустрия, занаяти и транспо...`, `Търговия (отдел V и гр. 484)` |
| 5 | `sector_en` | string | `nominal` | `structural_key` | Главни категории професии / Области и клонове на стопанска дейность | Domaines et branches d'activité économique | Occupation category or economic activity branch in English | — | — | 0 | `Agriculture, livestock, fish...`, `Industry, crafts, mining and...`, `Trade (section V and gr. 484...` |
| 6 | `social_position_code` | string | `nominal` | `structural_key` | Положение въ занятието (с, п, сл, р, сч, пч, слч, рч, вс) | Situation dans la profession (p, a, e, o, pi, al, ei, oi, t) | Position in occupation code | — | — | 0 | `ind`, `aid_sal`, `wrk` |
| 7 | `social_position_bg` | string | `nominal` | `structural_key` | Самостоятелни / Помощници и служащи / Работници | Personnes indépendantes / Aidés et employés / Ouvriers | Position in occupation in Bulgarian | — | — | 0 | `Самостоятелни`, `Помощници и служащи`, `Работници` |
| 8 | `social_position_en` | string | `nominal` | `structural_key` | Самостоятелни / Помощници и служащи / Работници | Personnes indépendantes / Aidés et employés / Ouvriers | Position in occupation in English | — | — | 0 | `Independent / self-employed`, `Assisting family members and...`, `Workers` |
| 9 | `males` | integer | `scale` | `printed_primary` | мѫже / м | hommes / h | Population, males | — | — | 0 | `465827`, `357031`, `106092` |
| 10 | `females` | integer | `scale` | `printed_primary` | жени / ж | femmes / f | Population, females | — | — | 0 | `9623`, `827300`, `54928` |
| 11 | `total` | integer | `scale` | `curator_derived` | общо / изобщо (Панели B–C; Панел A = сума мѫже + жени) | total / en génér. (Panneaux B–C; Panneau A = somme hommes + femmes) | Population, total (both sexes) | **D1:** Panel A (1910, 1920, 1926; NSI010000989 Tabl. I, 54 rows): males + females (source prints sex-specific columns only); Panels B & C (1920, 1926 Tabl. II; 1934 NSI010001322): directly printed 1:1 | — | 0 | `475450`, `1184331`, `161020` |
| 12 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010000989`, `NSI010001322` |
| 13 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 2-3`, `pp. 2-10` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`total` (`D1`):** Panel A (1910, 1920, 1926; NSI010000989 Tabl. I, 54 rows): males + females (source prints sex-specific columns only); Panels B & C (1920, 1926 Tabl. II; 1934 NSI010001322): directly printed 1:1
