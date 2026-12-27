# Per-Table Diplomatic Codebook: `demography_02_emigration_religion_dest_1893_1902.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/demography_02_emigration_religion_dest_1893_1902.csv`](../../01_national_time_series/tables/demography_02_emigration_religion_dest_1893_1902.csv) (`10` rows × `23` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** Изселявания прѣзъ 1893—1902 година, по държави.
- **Printed Title (FR):** Émigration permanente en 1893—1902, par principaux pays de destination.
- **Source Volume / Pages:** NSI010000247_pIV-V_pdf004-005
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Години | Années | Calendar year | — | — | 0 | `1893`, `1894`, `1895` |
| 2 | `families_n` | integer | `scale` | `printed_primary` | Брой на семействата [Всичко] | Nombre des familles [Total] | Number of emigrating families, annual total | — | — | 0 | `2509`, `1925`, `1195` |
| 3 | `emigrants_male` | integer | `scale` | `printed_primary` | Брой на лицата -> Мѫжки [Всичко] | Nombre des personnes -> Mascul. [Total] | Number of emigrants, males, annual total | — | — | 0 | `5861`, `4487`, `2586` |
| 4 | `emigrants_female` | integer | `scale` | `printed_primary` | Брой на лицата -> Женски [Всичко] | Nombre des personnes -> Fémin. [Total] | Number of emigrants, females, annual total | — | — | 0 | `5758`, `4445`, `2658` |
| 5 | `emigrants_total` | integer | `scale` | `printed_primary` | Брой на лицата -> Всичко [Всичко] | Nombre des personnes -> Total [Total] | Number of emigrants, total persons, annual total | — | — | 0 | `11619`, `8932`, `5244` |
| 6 | `rel_orthodox` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Правос. -> Брой на лицата Всичко | Religion -> Gr.-Orth. -> Nombre des personnes Total | Permanent emigrants by religion, Greek-Orthodox, total persons | — | — | 0 | `191`, `145`, `185` |
| 7 | `rel_muslim` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Мохам. -> Брой на лицата Всичко | Religion -> Mahom. -> Nombre des personnes Total | Permanent emigrants by religion, Mohammedan (Muslim), total persons | — | — | 0 | `11412`, `8747`, `5006` |
| 8 | `rel_jewish` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Израил. -> Брой на лицата Всичко | Religion -> Israélit. -> Nombre des personnes Total | Permanent emigrants by religion, Israelite (Jewish), total persons | — | — | 0 | `1`, `30`, `24` |
| 9 | `rel_armenian_gregorian` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Ар.-Григ. -> Брой на лицата Всичко | Religion -> Ar.-Grég. -> Nombre des personnes Total | Permanent emigrants by religion, Armenian-Gregorian, total persons | — | — | 0 | `0`, `2`, `9` |
| 10 | `rel_catholic` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Катол. -> Брой на лицата Всичко | Religion -> Catholiq. -> Nombre des personnes Total | Permanent emigrants by religion, Catholic, total persons | — | — | 0 | `6`, `8`, `29` |
| 11 | `rel_protestant` | integer | `scale` | `printed_primary` | Вѣроизповѣдание -> Протест. -> Брой на лицата Всичко | Religion -> Protest. -> Nombre des personnes Total | Permanent emigrants by religion, Protestant, total persons | — | — | 0 | `9`, `0`, `3` |
| 12 | `dest_turkey_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Турция -> Мѫжки | Émigrés pour la: -> Turquie -> Mascul. | Permanent emigrants destined for Turkey, males | — | — | 0 | `5771`, `4422`, `2492` |
| 13 | `dest_turkey_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Турция -> Женски | Émigrés pour la: -> Turquie -> Fémin. | Permanent emigrants destined for Turkey, females | — | — | 0 | `5689`, `4415`, `2603` |
| 14 | `dest_serbia_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Сърбия -> Мѫжки | Émigrés pour la: -> Serbie -> Mascul. | Permanent emigrants destined for Serbia, males | — | — | 0 | `59`, `18`, `46` |
| 15 | `dest_serbia_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Сърбия -> Женски | Émigrés pour la: -> Serbie -> Fémin. | Permanent emigrants destined for Serbia, females | — | — | 0 | `47`, `17`, `23` |
| 16 | `dest_romania_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Ромѫния -> Мѫжки | Émigrés pour la: -> Roumanie -> Mascul. | Permanent emigrants destined for Romania, males | — | — | 0 | `23`, `18`, `65` |
| 17 | `dest_romania_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Ромѫния -> Женски | Émigrés pour la: -> Roumanie -> Fémin. | Permanent emigrants destined for Romania, females | — | — | 0 | `16`, `13`, `24` |
| 18 | `dest_austria_hungary_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Ав.-Унгария -> Мѫжки | Émigrés pour la: -> Autriche -> Mascul. | Permanent emigrants destined for Austria-Hungary, males | — | — | 0 | `6`, `13`, `17` |
| 19 | `dest_austria_hungary_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Ав.-Унгария -> Женски | Émigrés pour la: -> Autriche -> Fémin. | Permanent emigrants destined for Austria-Hungary, females | — | — | 0 | `4`, `0`, `3` |
| 20 | `dest_other_male` | integer | `scale` | `printed_primary` | Изселили се за: -> Други държави -> Мѫжки | Émigrés pour la: -> Autres pays -> Mascul. | Permanent emigrants destined for other countries, males | — | — | 0 | `2`, `18`, `12` |
| 21 | `dest_other_female` | integer | `scale` | `printed_primary` | Изселили се за: -> Други държави -> Женски | Émigrés pour la: -> Autres pays -> Fémin. | Permanent emigrants destined for other countries, females | — | — | 0 | `2`, `0`, `5` |
| 22 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator editorial and source footnote text | — | — | 9 | `Original 1905 print quirk on...` |
| 23 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source volume and page reference string | — | — | 0 | `NSI010000247_pIV-V_pdf004-00...` |
