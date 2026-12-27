# Per-Table Diplomatic Codebook: `demography_01_eastern_rumelia_okruzi_1880_1885.csv`

- **Primary CSV:** [`datasets/03_regions/tables/demography_01_eastern_rumelia_okruzi_1880_1885.csv`](../../03_regions/tables/demography_01_eastern_rumelia_okruzi_1880_1885.csv) (`57` rows × `34` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** I ТАБЛИЦА. Недвижими имущества (сгради) и население по родъ и народность
- **Printed Title (FR):** I TABLEAU. Immeubles (maisons, magasins etc.) et population, par sexe et par nationalité.
- **Source Volume / Pages:** NSI010000002 pp. p. 88; NSI010000033 pp. pp. 4-9
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | [не е отпечатано като колона; година на преброяването от заглавния том] | [non imprimé en colonne; année du recensement] | Census year | — | — | 0 | `1880`, `1885` |
| 2 | `department_en` | string | `nominal` | `structural_key` | Всичко за Пловдивский Окрѫгъ / Отъ цѣлото население на Областьта | Total pour le district de Plovdiv / Du total de la population de la Province | Department / okrug (English name) | — | — | 0 | `Plovdiv`, `Stara Zagora`, `Haskovo` |
| 3 | `okolia_bg` | string | `nominal` | `structural_key` | Название на окрѫзитѣ и околиитѣ | Désignation des districts et arrondissements | Name of okrugs and okolias (Bulgarian) | — | — | 0 | `гр. Пловдив`, `Пловдивска околия`, `Овчехълмска околия` |
| 4 | `okolia_en` | string | `nominal` | `structural_key` | Название на окрѫзитѣ и околиитѣ | Désignation des districts et arrondissements | Name of okrugs and okolias (English) | — | — | 0 | `Plovdiv City`, `Plovdiv Okolia`, `Ovchehalm Okolia` |
| 5 | `houses` | integer | `scale` | `printed_primary` | Недвижими имущества (сгради) — Кѫщи | Immeubles (maisons, magasins) etc — maisons | Immovable property (buildings): houses | — | — | 0 | `3749`, `2510`, `4097` |
| 6 | `shops_warehouses` | integer | `scale` | `printed_primary` | Недвижими имущества (сгради) — Дюгени и маази | Immeubles (maisons, magasins) etc — magasin. | Immovable property (buildings): shops and warehouses/stores | — | — | 29 | `2095`, `730`, `817` |
| 7 | `households_or_families` | integer | `scale` | `printed_primary` | Домакинства | Ménages | Households (1885 scan) / families | — | — | 1 | `5077`, `2936`, `5258` |
| 8 | `pop_male` | integer | `scale` | `printed_primary` | РОДЪ — Мѫжки | SEXE — Sexe Masculin | Population, male sex | — | — | 0 | `11989`, `7241`, `11544` |
| 9 | `pop_female` | integer | `scale` | `printed_primary` | РОДЪ — Женски | SEXE — Sexe Féminin | Population, female sex | — | — | 0 | `12064`, `7012`, `11297` |
| 10 | `pop_total` | integer | `scale` | `printed_agg_rate` | РОДЪ — Всичко | SEXE — Total | Population, total | — | — | 0 | `24053`, `14253`, `22841` |
| 11 | `bulgarians_male` | integer | `scale` | `printed_primary` | Народность — Българи — Мѫжки | Nationalité — Bulgares — Sexe Masculin | Nationality: Bulgarians, male | — | — | 0 | `5450`, `5518`, `10316` |
| 12 | `bulgarians_female` | integer | `scale` | `printed_primary` | Народность — Българи — Женски | Nationalité — Bulgares — Sexe Féminin | Nationality: Bulgarians, female | — | — | 0 | `5459`, `5393`, `10229` |
| 13 | `turks_male` | integer | `scale` | `printed_primary` | Народность — Турци — Мѫжки | Nationalité — Turcs — Sexe Masculin | Nationality: Turks, male | — | — | 0 | `2782`, `1229`, `852` |
| 14 | `turks_female` | integer | `scale` | `printed_primary` | Народность — Турци — Женски | Nationalité — Turcs — Sexe Féminin | Nationality: Turks, female | — | — | 0 | `2776`, `1175`, `714` |
| 15 | `greeks_male` | integer | `scale` | `printed_primary` | Народность — Гърци. — Мѫжки | Nationalité — Grécs — masculin | Nationality: Greeks, male | — | — | 0 | `2330`, `90`, `0` |
| 16 | `greeks_female` | integer | `scale` | `printed_primary` | Народность — Гърци. — Женски | Nationalité — Grécs — Feminin | Nationality: Greeks, female | — | — | 0 | `2451`, `80`, `0` |
| 17 | `romani_male` | integer | `scale` | `printed_primary` | Народность — Цигани — Мѫжки | Nationalité — Bohémiens — masculin | Nationality: Gypsies / Bohemians (printed 'Цигани / Bohémiens'), male | — | — | 0 | `445`, `309`, `261` |
| 18 | `romani_female` | integer | `scale` | `printed_primary` | Народность — Цигани — Женски | Nationalité — Bohémiens — Feminin | Nationality: Gypsies / Bohemians (printed 'Цигани / Bohémiens'), female | — | — | 0 | `420`, `290`, `240` |
| 19 | `jews_male` | integer | `scale` | `printed_primary` | Народность — Евреи — Мѫжки | Nationalité — Israélités — masculin | Nationality: Jews (French: Israelites), male | — | — | 0 | `577`, `0`, `27` |
| 20 | `jews_female` | integer | `scale` | `printed_primary` | Народность — Евреи — Женски | Nationalité — Israélités — Feminin | Nationality: Jews (French: Israelites), female | — | — | 0 | `557`, `0`, `24` |
| 21 | `armenians_male` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Armenians, male | — | — | 0 | `405`, `0`, `132` |
| 22 | `armenians_female` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Armenians, female | — | — | 0 | `401`, `0`, `144` |
| 23 | `italians_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Italians, total | — | — | 29 | `158`, `0`, `1` |
| 24 | `russians_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Russians, total | — | — | 29 | `66`, `2`, `0` |
| 25 | `french_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: French, total | — | — | 29 | `81`, `0`, `12` |
| 26 | `germans_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Nationality: Germans, total | — | — | 29 | `117`, `0`, `4` |
| 27 | `other_nationalities_total` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Other nationalities, total | — | — | 29 | `313`, `21`, `23` |
| 28 | `bulgarian_refugees_families` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Bulgarian refugees, families | — | — | 28 | `0`, `50`, `66` |
| 29 | `bulgarian_refugees_male` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Bulgarian refugees, male | — | — | 28 | `0`, `95`, `115` |
| 30 | `bulgarian_refugees_female` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Bulgarian refugees, female | — | — | 28 | `0`, `74`, `114` |
| 31 | `greek_refugees_male` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Greek refugees, male | — | — | 28 | `0`, `27`, `93` |
| 32 | `greek_refugees_female` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation pages 7+] | [not on inspected crops; continuation pages 7+] | Greek refugees, female | — | — | 28 | `0`, `33`, `50` |
| 33 | `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | NSI digital archive identifier | — | — | 0 | `NSI010000002`, `NSI010000033` |
| 34 | `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | Source page numbers | — | — | 0 | `p. 88`, `pp. 4-9` |
