# Per-Table Diplomatic Codebook: `politics_01_elections_okrug_votes_1914_1923.csv`

- **Primary CSV:** [`datasets/03_regions/tables/politics_01_elections_okrug_votes_1914_1923.csv`](../../03_regions/tables/politics_01_elections_okrug_votes_1914_1923.csv) (`547` rows × `17` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** СТАТИСТИКА НА ИЗБОРИТѢ ЗА НАРОДНИ ПРЕДСТАВИТЕЛИ ЗА XVII-о, XVIII-о И XIX-о [XX-о, XXI-о] ОБИКНОВЕНИ НАРОДНИ СЪБРАНИЯ [cover-page fallbacks]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010000744; NSI010000702; NSI010000745
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `assembly` | string | `nominal` | `structural_key` | [cover pages: XVII-о, XVIII-о И XIX-о; XX-о; XXI-о ОБИКНОВЕНИ НАРОДНИ СЪБРАНИЯ] | — | Ordinary National Assembly number | — | — | 0 | `XVII`, `XVIII`, `XIX` |
| 2 | `election_date` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Election date | — | — | 0 | `1914-02-23`, `1919-08-17`, `1920-03-28` |
| 3 | `okrug_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Okrug name (Bulgarian) | — | — | 0 | `Бургазъ`, `Варна`, `Видинъ` |
| 4 | `okrug_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Okrug name (English) | — | — | 0 | `Burgas`, `Varna`, `Vidin` |
| 5 | `party_code` | string | `nominal` | `structural_key` | [not in printed source — curator classification] | — | Harmonized party code | — | — | 0 | `LIB_COAL`, `NAT`, `PROGLIB` |
| 6 | `party_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Party name (Bulgarian) | — | — | 0 | `Коалирани либерали`, `Народна`, `Прогресивно-либерална` |
| 7 | `party_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crops] | — | Party name (English) | — | — | 0 | `Coalition Liberals (Radoslav...`, `People's Party (Narodna)`, `Progressive Liberal Party` |
| 8 | `party_family` | string | `nominal` | `curator_derived` | [not in printed source — curator classification] | — | Party ideological family | **D4:** Curator analytical party-family typology mapped deterministically from printed Bulgarian party list names (Agrarian, Socialist/Communist, Democratic/Liberal, Radical, Conservative/Nationalist, Minorities/Other). | — | 0 | `Liberal`, `Conservative/Centre-Right`, `Centre-Right` |
| 9 | `votes` | integer | `scale` | `printed_primary` | Таблица 3. — Получени гласове и мандати, по политически групировки и окрѫзи  /  Получени гласове | Tableau 3. — Suffrages et mandats obtenus, par groupements politiques et par départements  /  Suffrages obtenus | Votes received | — | — | 0 | `19413`, `4168`, `1466` |
| 10 | `okrug_total_valid_votes` | integer | `scale` | `printed_agg_rate` | Получени гласове (редъ „Изобщо“) | Suffrages obtenus (ligne «En général») | Total valid votes in okrug | — | — | 0 | `53079`, `27727`, `37364` |
| 11 | `vote_share_pct` | numeric | `scale` | `curator_derived` | — | — | Vote share, percent | **D2:** votes / okrug_total_valid_votes * 100 (Table 3 on NSI010000744 p. 17 prints absolute votes and mandates only; no % column printed) | — | 0 | `36.57`, `7.85`, `2.76` |
| 12 | `seats_primary_quotient` | integer | `scale` | `printed_primary` | Получени мандати  /  при първоначалния изборенъ дѣлитель | Mandats obtenus  /  au divident électoral primitif | Seats allocated by primary quotient | — | — | 0 | `6`, `1`, `0` |
| 13 | `seats_supplementary` | integer | `scale` | `printed_primary` | Получени мандати  /  при допълнително срѣднитѣ числа | Mandats obtenus  /  supplémentaire à un mandat | Supplementary seats allocated | — | — | 0 | `2`, `0`, `1` |
| 14 | `seats_total` | integer | `scale` | `printed_agg_rate` | Получени мандати  /  Всичко | Mandats obtenus  /  Total | Total seats won | — | — | 0 | `8`, `1`, `0` |
| 15 | `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | — | 0 | `NSI010000744`, `NSI010000702`, `NSI010000745` |
| 16 | `source_page` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page number | — | — | 0 | `p. 17`, `p. 18`, `p. 19` |
| 17 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | — | 536 | `All 4 BZNS seats in Sofia we...`, `Political Union 'Kambana'`, `Republican Party` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`party_family` (`D4`):** Curator analytical party-family typology mapped deterministically from printed Bulgarian party list names (Agrarian, Socialist/Communist, Democratic/Liberal, Radical, Conservative/Nationalist, Minorities/Other).
- **`vote_share_pct` (`D2`):** votes / okrug_total_valid_votes * 100 (Table 3 on NSI010000744 p. 17 prints absolute votes and mandates only; no % column printed)
