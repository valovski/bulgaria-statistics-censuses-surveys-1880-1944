# Per-Table Codebook: `health_01_urban_causes_of_death_1927_1944.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/health_01_urban_causes_of_death_1927_1944.csv`](../../01_national_time_series/tables/health_01_urban_causes_of_death_1927_1944.csv) (`18` rows × `48` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** —
- **Printed Title (FR):** Décès suivant les causes, la religion et l'état civil (running header: Mouvement de la population en 1927 / Causes de décès dans les villes)
- **Source Volume / Pages:** NSI010000896_p125; NSI010000897_p127; NSI010000898_p127; NSI010000931_p127 (+ 12 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | Mouvement de la population en 1927 | Year of observation | — | — | 0 | `1927`, `1928`, `1929` |
| 2 | `icd_revision` | string | `nominal` | `structural_key` | — | № selon la nomenclature internationale abrégée 1920 | International abridged nomenclature revision | — | — | 0 | `ICD-3 (1920)`, `ICD-4 (1929)`, `ICD-5 (1938)` |
| 3 | `cities_covered` | integer | `scale` | `printed_primary` | — | Causes de décès dans les villes | Number of cities/towns covered | — | — | 0 | `80`, `97`, `104` |
| 4 | `deaths_total` | integer | `scale` | `curator_derived` | Всичко умрѣли | Total des décédés | Total deceased (both sexes, all causes) | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `19094`, `18373`, `18865` |
| 5 | `deaths_male` | integer | `scale` | `printed_agg_rate` | Всичко умрѣли -> м. | Total des décédés -> h. | Total deceased, males (all causes) | — | — | 0 | `9938`, `9733`, `9909` |
| 6 | `deaths_female` | integer | `scale` | `printed_agg_rate` | Всичко умрѣли -> ж. | Total des décédés -> f. | Total deceased, females (all causes) | — | — | 0 | `9156`, `8640`, `8956` |
| 7 | `deaths_typhoid_paratyphoid` | integer | `scale` | `curator_derived` | — | Causes de décès -> 1. Fièvre typhoïde (Typhus abdominal) ou paratyphoïde | Deceased from typhoid fever (abdominal typhus) or paratyphoid | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `117`, `83`, `116` |
| 8 | `deaths_typhus_exanthematic` | integer | `scale` | `curator_derived` | — | Causes de décès -> 2. Typhus exanthématique | Deceased from exanthematic typhus | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `16`, `11`, `6` |
| 9 | `deaths_malaria` | integer | `scale` | `curator_derived` | — | Causes de décès -> 3. Fièvre ou cachexie paludéennes | Deceased from malarial fever or cachexia | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `100`, `159`, `200` |
| 10 | `deaths_measles` | integer | `scale` | `curator_derived` | — | Causes de décès -> 5. Rougeole | Deceased from measles | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `47`, `86`, `15` |
| 11 | `deaths_scarlet_fever` | integer | `scale` | `curator_derived` | — | Causes de décès -> 6. Scarlatine | Deceased from scarlet fever | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `110`, `31`, `15` |
| 12 | `deaths_whooping_cough` | integer | `scale` | `curator_derived` | — | Causes de décès -> 7. Coqueluche | Deceased from whooping cough | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `103`, `164`, `131` |
| 13 | `deaths_diphtheria` | integer | `scale` | `curator_derived` | — | Causes de décès -> 8. Diphtérie et croup | Deceased from diphtheria and croup | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `101`, `51`, `84` |
| 14 | `deaths_influenza` | integer | `scale` | `curator_derived` | — | Causes de décès -> 9. Grippe | Deceased from influenza | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1268`, `462`, `210` |
| 15 | `deaths_other_infectious_parasitic` | integer | `scale` | `curator_derived` | — | Causes de décès -> 12. Autres maladies épidémiques | Deceased from other epidemic diseases (1927 ICD-3 line 12) | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `108`, `100`, `86` |
| 16 | `deaths_tb_respiratory` | integer | `scale` | `curator_derived` | — | Causes de décès -> 13. Tuberculose de l'appareil respiratoire | Deceased from tuberculosis of the respiratory system | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `2737`, `2674`, `2589` |
| 17 | `deaths_tb_meninges_and_other` | integer | `scale` | `curator_derived` | — | Causes de décès -> 14. Tuberculose des méning. et du système nerveux central + 15. Autres tuberculoses | Deceased from tuberculosis of meninges/CNS and other tuberculosis | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `730`, `742`, `670` |
| 18 | `deaths_cancer_malignant` | integer | `scale` | `curator_derived` | — | Causes de décès -> 16. Cancer et autres tumeurs malignes | Deceased from cancer and other malignant tumors | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `710`, `665`, `755` |
| 19 | `deaths_apoplexy_cerebral_softening` | integer | `scale` | `curator_derived` | — | Causes de décès -> 18. Apoplexie et ramollissement du cerveau | Deceased from apoplexy and softening of the brain | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `883`, `999`, `1047` |
| 20 | `deaths_heart_diseases` | integer | `scale` | `curator_derived` | — | Causes de décès -> 19. Maladies du coeur | Deceased from diseases of the heart | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1564`, `1750`, `1933` |
| 21 | `deaths_bronchitis` | integer | `scale` | `curator_derived` | — | Causes de décès -> 20. Bronchite aiguë (y compris les bronch. sans épithète de moins de 5 ans) [+ chronique] | Deceased from bronchitis (acute and chronic) | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `148`, `137`, `174` |
| 22 | `deaths_pneumonia` | integer | `scale` | `curator_derived` | — | — | Deceased from pneumonia | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1066`, `983`, `1049` |
| 23 | `deaths_other_respiratory` | integer | `scale` | `curator_derived` | — | — | Deceased from other diseases of the respiratory system | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1450`, `1665`, `1669` |
| 24 | `deaths_diarrhea_enteritis` | integer | `scale` | `curator_derived` | — | — | Deceased from diarrhea and enteritis | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1682`, `1392`, `1427` |
| 25 | `deaths_appendicitis` | integer | `scale` | `curator_derived` | — | — | Deceased from appendicitis | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `61`, `85`, `97` |
| 26 | `deaths_nephritis` | integer | `scale` | `curator_derived` | — | — | Deceased from nephritis | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `362`, `372`, `416` |
| 27 | `deaths_maternal_puerperal` | integer | `scale` | `curator_derived` | — | — | Deceased from puerperal diseases | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `172`, `167`, `182` |
| 28 | `deaths_congenital_prematurity` | integer | `scale` | `curator_derived` | — | — | Deceased from congenital debility and premature birth | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1064`, `1150`, `1160` |
| 29 | `deaths_senility` | integer | `scale` | `curator_derived` | — | — | Deceased from senility | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1474`, `1390`, `1570` |
| 30 | `deaths_suicides` | integer | `scale` | `curator_derived` | — | — | Deceased from suicide | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `182`, `205`, `183` |
| 31 | `deaths_violent_homicide_accidental` | integer | `scale` | `curator_derived` | — | — | Deceased from violent deaths (homicide and accidental) | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `453`, `532`, `565` |
| 32 | `deaths_other_defined_diseases` | integer | `scale` | `curator_derived` | — | — | Deceased from other defined diseases | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `1845`, `1833`, `2012` |
| 33 | `deaths_ill_defined_unspecified` | integer | `scale` | `curator_derived` | — | — | Deceased from unknown or ill-defined causes | **D1:** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports | — | 0 | `541`, `485`, `537` |
| 34 | `tb_respiratory_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. / 13. Tuberculose de l'appareil respiratoire | Deceased from tuberculosis of the respiratory system, males | — | — | 0 | `1399`, `1391`, `1357` |
| 35 | `tb_respiratory_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. / 13. Tuberculose de l'appareil respiratoire | Deceased from tuberculosis of the respiratory system, females | — | — | 0 | `1338`, `1283`, `1232` |
| 36 | `cancer_malignant_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. / 16. Cancer et autres tumeurs malignes | Deceased from cancer and other malignant tumors, males | — | — | 0 | `354`, `330`, `370` |
| 37 | `cancer_malignant_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. / 16. Cancer et autres tumeurs malignes | Deceased from cancer and other malignant tumors, females | — | — | 0 | `356`, `335`, `385` |
| 38 | `heart_diseases_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. / 19. Maladies du coeur | Deceased from diseases of the heart, males | — | — | 0 | `793`, `920`, `991` |
| 39 | `heart_diseases_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. / 19. Maladies du coeur | Deceased from diseases of the heart, females | — | — | 0 | `771`, `830`, `942` |
| 40 | `suicides_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. | Deceased from suicide, males | — | — | 0 | `129`, `161`, `140` |
| 41 | `suicides_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. | Deceased from suicide, females | — | — | 0 | `53`, `44`, `43` |
| 42 | `violent_homicide_accidental_male` | integer | `scale` | `printed_primary` | Всичко умрѣли -> м. | Total des décédés -> h. | Deceased from violent deaths (homicide and accidental), males | — | — | 0 | `325`, `412`, `429` |
| 43 | `violent_homicide_accidental_female` | integer | `scale` | `printed_primary` | Всичко умрѣли -> ж. | Total des décédés -> f. | Deceased from violent deaths (homicide and accidental), females | — | — | 0 | `128`, `120`, `136` |
| 44 | `memo_syphilis` | integer | `scale` | `curator_derived` | Причини на умиранията: Сифилисъ (1931–1941) / Сифилис (1942–1944)  /  Всичко  /  об. | Causes de décès: Syphilis  /  Total  /  t | Memorandum count: deaths from syphilis | **D1:** Rule 1/2 hybrid sum: 1931-1936 printed Male (col. 51) + Female (col. 52) (NSI010001029-1239 print sex-specific columns only); 1937-1944 directly printed 1:1 in col. 53 | — | 4 | `22`, `38`, `32` |
| 45 | `memo_homicides` | integer | `scale` | `curator_derived` | Причини на умиранията: Убийство (1938) / Убийства (1940–1944)  /  Всичко  /  об. | Causes de décès: Homicide (1938–1941) / Homicides (1942–1944)  /  Total  /  t | Memorandum count: deaths from homicides | **D1:** Rule 1/2 hybrid sum: 1931-1936 printed Male (col. 51) + Female (col. 52) (NSI010001029-1239 print sex-specific columns only); 1937-1944 directly printed 1:1 in col. 53 | — | 4 | `125`, `168`, `162` |
| 46 | `memo_auto_accidents` | integer | `scale` | `printed_primary` | Причини на умиранията: Злополуки отъ автомобили (всички шосейни моторни коли) (1940–1941) / Злополуки от автомобили (всички шосейни моторни коли) (1942–1944)  /  Всичко  /  об. | Causes de décès: Accidents d'automobiles (tous véhicules routiers à moteur)  /  Total  /  t | Memorandum count: deaths from automobile accidents | — | — | 13 | `32`, `80`, `43` |
| 47 | `source_volume` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier and page | — | — | 0 | `NSI010000896_p125`, `NSI010000897_p127`, `NSI010000898_p127` |
| 48 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator methodological note | — | — | 0 | `80 towns; ICD-3 1920 abridge...`, `97 towns; ICD-4 1929 abridge...`, `97 towns; ICD-5 1938 abridge...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`deaths_total` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_typhoid_paratyphoid` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_typhus_exanthematic` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_malaria` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_measles` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_scarlet_fever` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_whooping_cough` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_diphtheria` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_influenza` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_other_infectious_parasitic` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_tb_respiratory` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_tb_meninges_and_other` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_cancer_malignant` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_apoplexy_cerebral_softening` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_heart_diseases` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_bronchitis` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_pneumonia` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_other_respiratory` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_diarrhea_enteritis` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_appendicitis` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_nephritis` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_maternal_puerperal` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_congenital_prematurity` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_senility` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_suicides` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_violent_homicide_accidental` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_other_defined_diseases` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`deaths_ill_defined_unspecified` (`D1`):** Printed Male + printed Female deceased for this ICD cause of death in urban statistical reports
- **`memo_syphilis` (`D1`):** Rule 1/2 hybrid sum: 1931-1936 printed Male (col. 51) + Female (col. 52) (NSI010001029-1239 print sex-specific columns only); 1937-1944 directly printed 1:1 in col. 53
- **`memo_homicides` (`D1`):** Rule 1/2 hybrid sum: 1931-1936 printed Male (col. 51) + Female (col. 52) (NSI010001029-1239 print sex-specific columns only); 1937-1944 directly printed 1:1 in col. 53
