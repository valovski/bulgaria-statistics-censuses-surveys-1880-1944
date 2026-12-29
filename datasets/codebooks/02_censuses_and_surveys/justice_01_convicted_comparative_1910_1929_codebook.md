# Per-Table Codebook: `justice_01_convicted_comparative_1910_1929.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/justice_01_convicted_comparative_1910_1929.csv`](../../02_censuses_and_surveys/tables/justice_01_convicted_comparative_1910_1929.csv) (`636` rows × `12` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 6. Безусловно осждени и условно осждени лица по окржзи, гдето сж извършени престжпленията — I. Абсолютни числа —
- **Printed Title (FR):** 6. Individus condamnés avec ou sans sursis, par départements où les crimes et délits ont été commis — Chiffres absolus
- **Source Volume / Pages:** NSI010000985 pp. pp. 4-5; NSI010000985 pp. pp. 18-19; NSI010000985 pp. pp. 40-41; NSI010000985 pp. p. 48 (+ 1 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | — | 0 | `A_offenses_by_crime_category`, `B_convicted_by_education`, `C_convicted_by_religion` |
| 2 | `year` | integer | `scale` | `structural_key` | 1910, 1911, 1920 ... 1929 | 1910, 1911, 1920 ... 1929 | Judicial year in which cases were concluded | — | — | 0 | `1910`, `1911`, `1920` |
| 3 | `legal_basis` | string | `nominal` | `structural_key` | А. По наказателния законъ / В. По специалнитѣ закони — | D'après le Code pénal / D'après les lois spéciales | Legal basis (Penal Code, Special Laws, or Total) | — | NSI010000985 pp. VI–VII: Contraventions ('нарушения / infractions') and special courts are excluded EXCEPT military field courts ('военно-полевитѣ сѫдилища / cours martiales'), which ARE included for penal-code and certain special-law crimes; 1912 (first 8 months only) and 1913–1919 (war years) are excluded from the comparative series. | 0 | `Penal Code`, `Special Laws`, `Total (Penal Code + Special ...` |
| 4 | `unit` | string | `nominal` | `structural_key` | — | — | Statistical unit (offenses/facts vs convicted persons) | — | Two fundamental units: (1) 'деяние / fait' — each punishable fact brought before the courts and recognized by final judgment as a crime or delict ('престѫпление / crime ou délit'); (2) 'обвиняемо лице — осѫдено лице / personne inculpée ou condamnée' — counted once per separate case, so counts of persons differ from counts of judgments when one person is tried in multiple cases (NSI010000985, pp. VI-VII). | 0 | `offenses`, `convicted_persons` |
| 5 | `category_bg` | string | `nominal` | `structural_key` | Престъпления противъ държавата, обществения редъ и религията / Престжпления противъ личностьта / Престжпления противъ имота / Престжпления по служба | Crimes et délits contre l'Etat, l'ordre public et la religion / Crimes et délits contre les personnes / Crimes et délits contre les biens / Crimes et délits commis dans l'exercice d'une fonction | Crime category, education, religion, or penalty category in Bulgarian | — | — | 0 | `Престъпления против държават...`, `Престъпления против личностт...`, `Престъпления против имота` |
| 6 | `category_en` | string | `nominal` | `structural_key` | Престъпления противъ държавата, обществения редъ и религията / Престжпления противъ личностьта / Престжпления противъ имота / Престжпления по служба | Crimes et délits contre l'Etat, l'ordre public et la religion / Crimes et délits contre les personnes / Crimes et délits contre les biens / Crimes et délits commis dans l'exercice d'une fonction | Crime category, education, religion, or penalty category in English | — | — | 0 | `Crimes against the state, pu...`, `Crimes against persons`, `Crimes against property` |
| 7 | `males` | integer | `scale` | `printed_primary` | Безусловно осѫдени и условно осѫдени лица  /  м. | Individus condamnés avec ou sans sursis  /  h. | Offenses or convicted persons, males | — | — | 96 | `3361`, `4385`, `1034` |
| 8 | `females` | integer | `scale` | `printed_primary` | Безусловно осѫдени и условно осѫдени лица  /  ж. | Individus condamnés avec ou sans sursis  /  f. | Offenses or convicted persons, females | — | — | 96 | `737`, `132`, `36` |
| 9 | `total` | integer | `scale` | `curator_derived` | Всичко | Total | Total offenses or convicted persons | **D1:** Rule 2 hybrid sum: males + females on 540 rows of Panels B-E (NSI010000985 pp. 18-19, 40-41, 48, 54 print м/ж only); Panel A (96 rows, pp. 4-5) directly printed 1:1 | — | 0 | `481`, `3776`, `4436` |
| 10 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010000985` |
| 11 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 4-5`, `pp. 18-19`, `pp. 40-41` |
| 12 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator errata and diplomatic note | — | — | 623 | `Diplomatic [QUIRK]: printed ...`, `Corrected per official NSI01...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`total` (`D1`):** Rule 2 hybrid sum: males + females on 540 rows of Panels B-E (NSI010000985 pp. 18-19, 40-41, 48, 54 print м/ж only); Panel A (96 rows, pp. 4-5) directly printed 1:1
