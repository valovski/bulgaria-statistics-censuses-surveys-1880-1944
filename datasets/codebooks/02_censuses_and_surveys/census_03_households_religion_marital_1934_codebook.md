# Per-Table Diplomatic Codebook: `census_03_households_religion_marital_1934.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/census_03_households_religion_marital_1934.csv`](../../02_censuses_and_surveys/tables/census_03_households_religion_marital_1934.csv) (`70` rows × `40` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 1. Обикновени домакинства споредъ броя на членоветѣ и вѣроизповѣданието и семейното положение на главата на домакинството — общо въ Царството
- **Printed Title (FR):** 1. Ménages ordinaires dans le Royaume d'après le nombre des membres, la religion et l'état civil du chef du ménage — pour l'ensemble du Royaume
- **Source Volume / Pages:** NSI010001323 pp. pp. 2-5
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Преброяване на населението — 1934 | Recensement de la population — 1934 | Population census year | — | — | 0 | `1934` |
| 2 | `settlement_type` | string | `nominal` | `structural_key` | Градове — / Общо — | Villes / Ensemble | Settlement type (cities/towns vs villages) | — | — | 0 | `Urban`, `Rural` |
| 3 | `religion_bg` | string | `nominal` | `structural_key` | Вѣроизповѣдание | Religion | Religion of the head of household in Bulgarian | — | — | 0 | `Източноправославни`, `Мохамедани`, `Израилтяни` |
| 4 | `religion_en` | string | `nominal` | `structural_key` | Вѣроизповѣдание | Religion | Religion of the head of household in English | — | — | 0 | `Eastern Orthodox`, `Muslim`, `Jewish` |
| 5 | `marital_status_bg` | string | `nominal` | `structural_key` | Семейно положение | Etat civil | Marital status of the head of household in Bulgarian | — | — | 0 | `неженени`, `женени`, `овдовели` |
| 6 | `marital_status_en` | string | `nominal` | `structural_key` | Семейно положение | Etat civil | Marital status of the head of household in English | — | — | 0 | `Single`, `Married`, `Widowed` |
| 7 | `households_total` | integer | `scale` | `printed_agg_rate` | Домакинства съ членове — -> Всичко | Ménages ayant des membres -> Total | Total ordinary households | — | — | 0 | `52041`, `218870`, `40129` |
| 8 | `hh_size_1` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 1 | Ménages ayant des membres -> 1 | Ordinary households with 1 member | — | — | 0 | `38773`, `9185`, `10021` |
| 9 | `hh_size_2` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 2 | Ménages ayant des membres -> 2 | Ordinary households with 2 members | — | — | 0 | `7887`, `30351`, `9800` |
| 10 | `hh_size_3` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 3 | Ménages ayant des membres -> 3 | Ordinary households with 3 members | — | — | 0 | `3058`, `48680`, `8467` |
| 11 | `hh_size_4` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 4 | Ménages ayant des membres -> 4 | Ordinary households with 4 members | — | — | 0 | `1347`, `54677`, `5724` |
| 12 | `hh_size_5` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 5 | Ménages ayant des membres -> 5 | Ordinary households with 5 members | — | — | 0 | `545`, `39691`, `3300` |
| 13 | `hh_size_6` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 6 | Ménages ayant des membres -> 6 | Ordinary households with 6 members | — | — | 0 | `246`, `21146`, `1645` |
| 14 | `hh_size_7` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 7 | Ménages ayant des membres -> 7 | Ordinary households with 7 members | — | — | 0 | `98`, `9064`, `700` |
| 15 | `hh_size_8` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 8 | Ménages ayant des membres -> 8 | Ordinary households with 8 members | — | — | 0 | `42`, `3704`, `261` |
| 16 | `hh_size_9` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 9 | Ménages ayant des membres -> 9 | Ordinary households with 9 members | — | — | 0 | `19`, `1406`, `114` |
| 17 | `hh_size_10` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 10 | Ménages ayant des membres -> 10 | Ordinary households with 10 members | — | — | 0 | `14`, `587`, `49` |
| 18 | `hh_size_11` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 11 | Ménages ayant des membres -> 11 | Ordinary households with 11 members | — | — | 0 | `4`, `176`, `22` |
| 19 | `hh_size_12` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 12 | Ménages ayant des membres -> 12 | Ordinary households with 12 members | — | — | 0 | `1`, `88`, `9` |
| 20 | `hh_size_13` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 13 | Ménages ayant des membres -> 13 | Ordinary households with 13 members | — | — | 0 | `2`, `36`, `7` |
| 21 | `hh_size_14` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 14 | Ménages ayant des membres -> 14 | Ordinary households with 14 members | — | — | 0 | `0`, `27`, `2` |
| 22 | `hh_size_15` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 15 | Ménages ayant des membres -> 15 | Ordinary households with 15 members | — | — | 0 | `0`, `20`, `3` |
| 23 | `hh_size_16` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 16 | Ménages ayant des membres -> 16 | Ordinary households with 16 members | — | — | 0 | `0`, `8`, `1` |
| 24 | `hh_size_17` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 17 | Ménages ayant des membres -> 17 | Ordinary households with 17 members | — | — | 0 | `1`, `11`, `0` |
| 25 | `hh_size_18` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 18 | Ménages ayant des membres -> 18 | Ordinary households with 18 members | — | — | 0 | `2`, `7`, `0` |
| 26 | `hh_size_19` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 19 | Ménages ayant des membres -> 19 | Ordinary households with 19 members | — | — | 0 | `0`, `3`, `1` |
| 27 | `hh_size_20` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 20 | Ménages ayant des membres -> 20 | Ordinary households with 20 members | — | — | 0 | `0`, `1`, `131` |
| 28 | `hh_size_21` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 21 | Ménages ayant des membres -> 21 | Ordinary households with 21 members | — | — | 0 | `0`, `62`, `12` |
| 29 | `hh_size_22` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 22 | Ménages ayant des membres -> 22 | Ordinary households with 22 members | — | — | 0 | `0`, `1`, `46` |
| 30 | `hh_size_23` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 23 | Ménages ayant des membres -> 23 | Ordinary households with 23 members | — | — | 0 | `0`, `38`, `7` |
| 31 | `hh_size_24` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 24 | Ménages ayant des membres -> 24 | Ordinary households with 24 members | — | — | 0 | `0`, `1`, `23` |
| 32 | `hh_size_25` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 25 | Ménages ayant des membres -> 25 | Ordinary households with 25 members | — | — | 0 | `0`, `13`, `2` |
| 33 | `hh_size_26` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 26 | Ménages ayant des membres -> 26 | Ordinary households with 26 members | — | — | 0 | `0`, `9`, `1` |
| 34 | `hh_size_27` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 27 | Ménages ayant des membres -> 27 | Ordinary households with 27 members | — | — | 0 | `0`, `1`, `9` |
| 35 | `hh_size_28` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 28 | Ménages ayant des membres -> 28 | Ordinary households with 28 members | — | — | 0 | `0`, `3`, `1` |
| 36 | `hh_size_29` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 29 | Ménages ayant des membres -> 29 | Ordinary households with 29 members | — | — | 0 | `0`, `2` |
| 37 | `hh_size_30` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 30 | Ménages ayant des membres -> 30 | Ordinary households with 30 members | — | — | 0 | `0`, `4`, `2` |
| 38 | `hh_size_31_plus` | integer | `scale` | `printed_primary` | Домакинства съ членове — -> 31 и повече | Ménages ayant des membres -> 31 et plus | Ordinary households with 31 and more members | — | — | 0 | `2`, `0`, `1` |
| 39 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010001323` |
| 40 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 2-5` |
