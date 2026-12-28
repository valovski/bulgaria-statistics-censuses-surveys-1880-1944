# Per-Table Diplomatic Codebook: `politics_01_elections_national_parties_1908_1923.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/politics_01_elections_national_parties_1908_1923.csv`](../../01_national_time_series/tables/politics_01_elections_national_parties_1908_1923.csv) (`168` rows × `15` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** — (crop p. XVI shows district turnout table; party summary table not on provided crop)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010000337_pXIV; NSI010000440_pXV; NSI010000440_pXVI; NSI010000439_pXV (+ 6 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `election_year` | integer | `scale` | `structural_key` | — | — | Election year | — | — | 0 | `1908`, `1911`, `1914` |
| 2 | `election_date` | string | `nominal` | `structural_key` | — | — | Election date | — | — | 0 | `1908-05-25`, `1911-06-05`, `1911-09-04` |
| 3 | `assembly` | string | `nominal` | `structural_key` | — | — | National Assembly designation | — | — | 0 | `XIV Ordinary National Assemb...`, `V Grand National Assembly`, `XV Ordinary National Assembl...` |
| 4 | `candidacy_type` | string | `nominal` | `structural_key` | — | — | Candidacy registration type | — | — | 0 | `registered`, `unregistered_30plus` |
| 5 | `party_bg` | string | `nominal` | `structural_key` | — | — | Political party name in Bulgarian | — | — | 0 | `Демократическа`, `Земеделчески съюз`, `Либерална` |
| 6 | `party_en` | string | `nominal` | `structural_key` | — | — | Political party name in English | — | — | 0 | `Democratic Party`, `Bulgarian Agrarian National ...`, `Liberal Party (Radoslavist)` |
| 7 | `candidates_elected` | integer | `scale` | `printed_primary` | Кандидати  /  избрани (1908–1911); Кандидати  /  избрани за нар. представители (1914–1923) | Candidats  /  élus (1908–1911); Candidats  /  élus pour députés (1914–1923) | Number of elected candidates | — | Pre-PR assemblies (1908-1911) report elected individual candidates (избрани); PR assemblies (1914-1923) report primary mandates won by party lists at the first electoral divisor. | 0 | `166`, `23`, `5` |
| 8 | `candidates_supplementary` | integer | `scale` | `printed_primary` | Кандидати  /  избрани за допълнител. нар. представители | Candidats  /  élus pour députés supplémentaires | Number of supplementary candidates | — | — | 104 | `114`, `112`, `29` |
| 9 | `candidates_not_elected` | integer | `scale` | `printed_primary` | Кандидати  /  неизбрани | Candidats  /  échoués (1908); Candidats  /  non élus (1911–1923) | Number of non-elected candidates | — | — | 0 | `41`, `30`, `43` |
| 10 | `candidates_total` | integer | `scale` | `printed_agg_rate` | Кандидати  /  всичко | Candidats  /  total | Total number of candidates | — | — | 0 | `207`, `53`, `48` |
| 11 | `votes_with_mandates` | integer | `scale` | `printed_primary` | Получени гласове  /  отъ избранитѣ кандидати (1908–1911); Получени гласове отъ кандидатнитѣ листи  /  съ печеливши мандати (1914–1923) | Suffrages obtenus  /  par les candidats élus (1908); Suffrages obtenus  /  des candidats élus (1911); Suffrages obtenus par les listes des candidats  /  avec des mandats obtenus (1914–1923) | Votes cast for candidates/lists winning mandates | — | Pre-PR (1908-1911) reports votes for elected individual candidates; PR (1914-1923) reports votes for candidate lists winning mandates. | 0 | `531901`, `70249`, `17927` |
| 12 | `votes_without_mandates` | integer | `scale` | `printed_primary` | Получени гласове  /  отъ неизбранитѣ кандидати (1908–1911); Получени гласове отъ кандидатнитѣ листи  /  съ непечеливши мандати (1914–1923) | Suffrages obtenus  /  par les candidats échoués (1908); Suffrages obtenus  /  des candidats non élus (1911); Suffrages obtenus par les listes des candidats  /  avec des mandats non obtenus (1914–1923) | Votes cast for candidates/lists without mandates | — | Pre-PR (1908-1911) reports votes for non-elected candidates; PR (1914-1923) reports votes for candidate lists winning no mandates. | 0 | `54451`, `34730`, `28504` |
| 13 | `votes_total` | integer | `scale` | `printed_agg_rate` | Получени гласове  /  всичко (1908–1911); Получени гласове отъ кандидатнитѣ листи  /  всичко (1914–1923) | Suffrages obtenus  /  total (1908–1911); Suffrages obtenus par les listes des candidats  /  total (1914–1923) | Total votes cast | — | — | 0 | `586352`, `104979`, `46431` |
| 14 | `source_volume` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier and page | — | — | 0 | `NSI010000337_pXIV`, `NSI010000440_pXV`, `NSI010000440_pXVI` |
| 15 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator electoral-system note | — | — | 0 | `Pre-PR / mixed candidacy sys...`, `Proportional representation ...` |
