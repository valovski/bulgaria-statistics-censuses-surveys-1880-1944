# Per-Table Codebook: `military_02_conscript_cohorts_detail_1897_1911.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/military_02_conscript_cohorts_detail_1897_1911.csv`](../../02_censuses_and_surveys/tables/military_02_conscript_cohorts_detail_1897_1911.csv) (`1362` rows × `9` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** XIV. Отложенитѣ младежи. / Способнитѣ за военна служба безъ право на облекчение младежи ... за разнитѣ родове орѫжия (таблица X.):
- **Printed Title (FR):** XIV. Les ajournés. / Les jeunes gens propres au service militaire sans droit de soulagement sont répartis (tabl. X) ... dans les différents corps d'armée
- **Source Volume / Pages:** NSI010000167_pXV; NSI010000167_pXVII; NSI010000167_pXVI; NSI010000167_pXIII (+ 70 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | 1897 г. | 1897 | Conscription year | — | — | 0 | `1897`, `1898`, `1899` |
| 2 | `panel_section` | string | `nominal` | `structural_key` | — | — | Table panel section identifier | — | — | 0 | `height_distribution_fit`, `military_branch_assignment`, `temporary_deferral_causes` |
| 3 | `category_bg` | string | `nominal` | `structural_key` | Пѣхота, Кавалерия... / Младость (недостигнали призивната възрасть), Тѣлесна слабость... | Infanterie, Cavalerie... / Jeunesse (n'ayant pas atteint l'âge d'appel), Faiblesse de corps... | Height, military branch, or deferral cause category in Bulgarian | — | Footnote/commentary (p. XVII): 'Първата група младежи' ('Младость') reflects an irregularity in the 1897 recruitment lists under § 41 of the 1897 Conscription Law (abolished by Art. 33 of the 1898 Law; overall 19,574 deferrals under Arts. 18 and 21 of the Armed Forces Law and §§ 31 and 41 of the Conscription Law) where under-age youths were inscribed, later abolished by the 1898 Law (NSI010000167, p. XVII). | 0 | `154`, `155`, `156` |
| 4 | `category_en` | string | `nominal` | `structural_key` | Пѣхота, Кавалерия... / Младость... | Infanterie, Cavalerie... / Jeunesse... | Height, military branch, or deferral cause category in English | — | — | 0 | `154 cm`, `155 cm`, `156 cm` |
| 5 | `height_cm` | integer | `scale` | `structural_key` | — | — | Conscript stature in centimeters | — | — | 895 | `154`, `155`, `156` |
| 6 | `conscripts_count` | integer | `scale` | `curator_derived` | Образование  /  Младежи; Занятия  /  Младежи; Сѣмейно положение  /  Младежи; Родове орѫжие  /  Младежи; Височина въ с. м.  /  Брой на младежитѣ / Младежи; Причини  /  Младежи; Обиколка на гърдитѣ въ сантиметри  /  Всичко; Ръстъ въ сантиметри  /  Всичко; Сѣмейно положение на признатитѣ способни за военна служба младежи  /  Всичко | Degré d'instruction  /  Jeunes gens; Professions  /  Jeunes gens; Etat civil  /  Jeunes gens; Armes  /  Jeunes gens; Taille en c. m.  /  Nombre des jeunes gens / Jeunes gens; Causes  /  Jeunes gens; Taille en centimètres  /  Total; Etat civil des jeunes gens déclarés propres au service militaire  /  Total | Number of conscripts | **D1:** Rule 1 hybrid sum: 1898-1900 and 1902 occupation_fit (28 rows) and education_fit (36 rows) summed from printed detailed occupation/school sub-columns into harmonized sectors/tiers; remaining 1,298 rows directly printed 1:1 | — | 0 | `247`, `293`, `365` |
| 7 | `pct_of_panel` | numeric | `scale` | `curator_derived` | или на % | soit ... p. % / ou ... p. % | Percentage share within the panel (%) | **D2:** Rule 4 hybrid ratio: 100 * conscripts_count / sum(conscripts_count within year and panel_section) rounded to 3 decimals for 1898-1900 and 1902 (438 rows; sources print counts only); 1897 and 1903-1911 (924 rows) directly printed 1:1 | — | 0 | `1.08`, `1.28`, `1.60` |
| 8 | `source_volume` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier and page | — | — | 0 | `NSI010000167_pXV`, `NSI010000167_pXVII`, `NSI010000167_pXVI` |
| 9 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | — | 0 | `XXI conscription cohort fit ...`, `Fit conscripts without right...`, `Temporarily deferred conscri...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`conscripts_count` (`D1`):** Rule 1 hybrid sum: 1898-1900 and 1902 occupation_fit (28 rows) and education_fit (36 rows) summed from printed detailed occupation/school sub-columns into harmonized sectors/tiers; remaining 1,298 rows directly printed 1:1
- **`pct_of_panel` (`D2`):** Rule 4 hybrid ratio: 100 * conscripts_count / sum(conscripts_count within year and panel_section) rounded to 3 decimals for 1898-1900 and 1902 (438 rows; sources print counts only); 1897 and 1903-1911 (924 rows) directly printed 1:1
