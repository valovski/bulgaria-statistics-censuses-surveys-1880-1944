# Per-Table Codebook: `economy_02_establishments_census_1926.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/economy_02_establishments_census_1926.csv`](../../02_censuses_and_surveys/tables/economy_02_establishments_census_1926.csv) (`23` rows × `32` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** Резултати от преброяване на индустриалните и търговските заведения в Царство България на 31 декември 1926 г. (Кн. 1–3, стр. 34–49)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010000921 pp. pp. 34-49
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | — | Establishments census year (1926) | — | — | 0 | `1926` |
| 2 | `division_code` | string | `nominal` | `structural_key` | — | — | Economic division letter code | — | — | 0 | `A`, `B`, `C` |
| 3 | `division_en` | string | `nominal` | `structural_key` | — | — | Economic division name in English | — | — | 0 | `Non-agricultural horticultur...`, `Mining, quarrying and saltwo...`, `Industry and handicrafts` |
| 4 | `class_code` | string | `nominal` | `structural_key` | — | — | Industry class code | — | — | 0 | `Div_A`, `Div_B`, `I` |
| 5 | `branch_bg` | string | `nominal` | `structural_key` | — | Branches économiques (chapitres, classes et espèces selon la nomenclature) | Economic branch in Bulgarian | — | — | 0 | `Неземеделско градинарство и ...`, `Добиване минерални вещества ...`, `Текстилна индустрия` |
| 6 | `branch_en` | string | `nominal` | `structural_key` | — | Branches économiques (chapitres, classes et espèces selon la nomenclature) | Economic branch in English | — | — | 0 | `Non-agricultural horticultur...`, `Mining, quarrying and saltwo...`, `Textile industry` |
| 7 | `establishments_total` | integer | `scale` | `printed_agg_rate` | заведения | établissements | Total establishments | — | — | 0 | `4346`, `499`, `9768` |
| 8 | `employed_male` | integer | `scale` | `printed_primary` | Всичко заети лица¹)  /  мѫже | Total des personnes occupées¹)  /  hommes | Occupied persons, males | — | — | 0 | `6663`, `7202`, `10412` |
| 9 | `employed_female` | integer | `scale` | `printed_primary` | Всичко заети лица¹)  /  жени | Total des personnes occupées¹)  /  femmes | Occupied persons, females | — | — | 0 | `1342`, `66`, `12772` |
| 10 | `employed_total` | integer | `scale` | `printed_agg_rate` | заети лица | pers. occupées | Total occupied persons | — | — | 0 | `8005`, `7268`, `23184` |
| 11 | `owners_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Стопани  /  мѫже | Dont:  /  Chefs d'établissements  /  hom. | Owners, males | — | — | 0 | `3474`, `253`, `3551` |
| 12 | `owners_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Стопани  /  жени | Dont:  /  Chefs d'établissements  /  fem. | Owners, females | — | — | 0 | `81`, `14`, `3767` |
| 13 | `coop_members_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Членове на производителни кооперации  /  мѫже | Dont:  /  Membres de coopératives de production  /  hom. | Cooperative members, males | — | — | 0 | `253`, `6`, `30` |
| 14 | `coop_members_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Членове на производителни кооперации  /  жени | Dont:  /  Membres de coopératives de production  /  fem. | Cooperative members, females | — | — | 0 | `0`, `4`, `1` |
| 15 | `directors_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Управители, директори и др. висши административни служащи  /  мѫже | Dont:  /  Gérants, directeurs et autres employés administratifs supérieurs  /  hom. | Directors, males | — | — | 0 | `44`, `54`, `172` |
| 16 | `directors_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Управители, директори и др. висши административни служащи  /  жени | Dont:  /  Gérants, directeurs et autres employés administratifs supérieurs  /  fem. | Directors, females | — | — | 0 | `1`, `0`, `14` |
| 17 | `clerical_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Търговски и канцеларски персоналъ (прок., начал. отдѣли, чиновници и др.)  /  мѫже | Dont:  /  Person. de bureau et commercial (procurist, chefs de section, employés, etc.)  /  hom. | Clerical employees, males | — | — | 0 | `36`, `212`, `329` |
| 18 | `clerical_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Търговски и канцеларски персоналъ (прок., начал. отдѣли, чиновници и др.)  /  жени | Dont:  /  Person. de bureau et commercial (procurist, chefs de section, employés, etc.)  /  fem. | Clerical employees, females | — | — | 0 | `1`, `3`, `50` |
| 19 | `technical_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Технич. рѫков. персон. (инж., конд., машин., майст., спец. и др.)  /  мѫже | Dont:  /  Person. techn. dirig. (ingén., cond., maîtres, spécialistes et autres  /  hom. | Technical employees, males | — | — | 0 | `16`, `305`, `384` |
| 20 | `technical_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Технич. рѫков. персон. (инж., конд., машин., майст., спец. и др.)  /  жени | Dont:  /  Person. techn. dirig. (ingén., cond., maîtres, spécialistes et autres  /  fem. | Technical employees, females | — | — | 0 | `0`, `27`, `1` |
| 21 | `workers_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Работници  /  мѫже | Dont:  /  Ouvriers  /  hom. | Workers, males | — | — | 0 | `1805`, `6329`, `5289` |
| 22 | `workers_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Работници  /  жени | Dont:  /  Ouvriers  /  fem. | Workers, females | — | — | 0 | `110`, `41`, `7975` |
| 23 | `family_members_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Членове отъ семейството на стопанина  /  мѫже | Dont:  /  Membres de famille du chef d'établissement  /  hom. | Assisting family members, males | — | — | 0 | `1035`, `43`, `657` |
| 24 | `family_members_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ:  /  Членове отъ семейството на стопанина  /  жени | Dont:  /  Membres de famille du chef d'établissement  /  fem. | Assisting family members, females | — | — | 0 | `1149`, `8`, `935` |
| 25 | `rural_establishments` | integer | `scale` | `printed_primary` | Отъ тѣхъ въ селата на Царството -> заведения | Dont dans les villages du Royaume -> établissements | Establishments in villages of the Kingdom | — | — | 0 | `2800`, `239`, `5740` |
| 26 | `rural_employed_male` | integer | `scale` | `printed_primary` | Отъ тѣхъ въ селата на Царството  /  Заети лица  /  мѫже | Dont dans les villages du Royaume  /  Personnes occupées  /  hom. | Occupied persons in villages, males | — | — | 0 | `3506`, `6782`, `3460` |
| 27 | `rural_employed_female` | integer | `scale` | `printed_primary` | Отъ тѣхъ въ селата на Царството  /  Заети лица  /  жени | Dont dans les villages du Royaume  /  Personnes occupées  /  fem. | Occupied persons in villages, females | — | — | 0 | `897`, `56`, `3427` |
| 28 | `rural_employed_total` | integer | `scale` | `printed_agg_rate` | Отъ тѣхъ въ селата на Царството -> заети лица | Dont dans les villages du Royaume -> pers. occupées | Total occupied persons in villages of the Kingdom | — | — | 0 | `4403`, `6838`, `6887` |
| 29 | `urban_establishments` | integer | `scale` | `curator_derived` | — | — | Establishments in cities/towns (Kingdom total minus villages) | **D1:** kingdom_establishments - rural_establishments (exact complete archival margin reconstruction) | — | 0 | `1546`, `260`, `4028` |
| 30 | `urban_employed_total` | integer | `scale` | `curator_derived` | — | — | Total occupied persons in cities/towns (Kingdom total minus villages) | **D1:** kingdom_employed_total - rural_employed_total (exact complete archival margin reconstruction) | — | 0 | `3602`, `430`, `16297` |
| 31 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010000921` |
| 32 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 34-49` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`urban_establishments` (`D1`):** kingdom_establishments - rural_establishments (exact complete archival margin reconstruction)
- **`urban_employed_total` (`D1`):** kingdom_employed_total - rural_employed_total (exact complete archival margin reconstruction)


## Category Value Dictionary (Verbatim Archival BG / FR -> EN)

Every English-only category slug in this table maps 1:1 to its visually verified printed archival label in [`category_value_dictionary.csv`](../../category_value_dictionary.csv):

| Column | Dimension | CSV Value | Verbatim Printed BG | Verbatim Printed FR | Literal EN Translation | Source Page | Archival Note |
|---|---|---|---|---|---|---|---|
| `division_en` | — | `Communications and transport` | ОТДѢЛЪ Г. — Съобщения и пренасяне | CHAPITRE D. — Communications et transport | Division D. — Communications and transport | NSI010000921 pp. 44-45 (PDF pp. 106-107) | — |
| `division_en` | — | `Entertainment and private education` | ОТДѢЛЪ Е. — Развлечение и обучение | CHAPITRE F. — Distraction et éducation | Division F. — Entertainment and education | NSI010000921 pp. 48-49 (PDF pp. 110-111) | Printed division heading says 'Развлечение и обучение' / 'Distraction et éducation' ('Entertainment and education'); 'private' is not in the division header (only in sub-items 298-299 'Частни училища...'). |
| `division_en` | — | `Industry and handicrafts` | ОТДѢЛЪ В. — Индустрия | CHAPITRE C. — Industrie | Division C. — Industry | NSI010000921 pp. 34-35 (PDF pp. 96-97) | Printed division heading literally says only 'Индустрия' / 'Industrie' ('Industry'); 'and handicrafts' is an added curator gloss not printed in the division header. |
| `division_en` | — | `Mining, quarrying and saltworks` | ОТДѢЛЪ Б. — Добиване минерални вещества (вкл. солници) | CHAPITRE B. — Extraction de matières minérales (y compris les salines) | Division B. — Extraction of mineral substances (incl. saltworks) | NSI010000921 pp. 34-35 (PDF pp. 96-97) | Printed heading literally says 'Extraction of mineral substances (incl. saltworks)'; 'Mining, quarrying' paraphrases sub-items 6-11 (coal/metal mines and stone/sand/clay/kaolin quarries). |
| `division_en` | — | `Non-agricultural horticulture, livestock, forestry & fishing` | ОТДѢЛЪ А. — Неземедѣлско градинарство и животновъдство, дърварство, вѫглищарство и ловъ | CHAPITRE A. — Horticulture non agricole et élevage de bestiaux, métier du bûcheron, du charbonnier et chasse | Division A. — Non-agricultural horticulture and livestock breeding, woodcutting, charcoal-burning and hunting | NSI010000921 pp. 34-35 (PDF pp. 96-97) | Printed heading literally says 'woodcutting, charcoal-burning and hunting' ('дърварство, вѫглищарство и ловъ'); 'forestry & fishing' is a curator paraphrase (sea fishing appears only in sub-item 4 'Риболовство морско и ловъ'). |
| `division_en` | — | `Public health and medical care` | ОТДѢЛЪ Ж. — Здравезапазване и лѣчение | CHAPITRE G. — Hygiène et traitement médical | Division G. — Health preservation and medical treatment | NSI010000921 pp. 48-49 (PDF pp. 110-111) | Printed heading says 'Здравезапазване и лѣчение' / 'Hygiène et traitement médical' ('Health preservation / hygiene and medical treatment'); 'Public' is not in the printed heading (division also includes private pharmacies, fire brigades, and street cleaning). |
| `division_en` | — | `Trade, finance and hospitality` | ОТДѢЛЪ Д. — Търговия | CHAPITRE E. — Commerce | Division E. — Trade | NSI010000921 pp. 44-45 (PDF pp. 106-107) | Printed division heading literally says only 'Търговия' / 'Commerce' ('Trade'); 'finance and hospitality' is a curator expansion summarizing sub-classes XVII (credit/banks) and XVIII (hotels, cafes, restaurants). |