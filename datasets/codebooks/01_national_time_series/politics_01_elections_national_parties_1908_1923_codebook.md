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
| 7 | `candidates_elected` | integer | `scale` | `printed_primary` | — | — | Number of elected candidates | — | — | 0 | `166`, `23`, `5` |
| 8 | `candidates_supplementary` | integer | `scale` | `printed_primary` | — | — | Number of supplementary candidates | — | — | 104 | `114`, `112`, `29` |
| 9 | `candidates_not_elected` | integer | `scale` | `printed_primary` | — | — | Number of non-elected candidates | — | — | 0 | `41`, `30`, `43` |
| 10 | `candidates_total` | integer | `scale` | `printed_agg_rate` | — | — | Total number of candidates | — | — | 0 | `207`, `53`, `48` |
| 11 | `votes_with_mandates` | integer | `scale` | `printed_primary` | — | — | Votes cast for candidates/lists winning mandates | — | — | 0 | `531901`, `70249`, `17927` |
| 12 | `votes_without_mandates` | integer | `scale` | `printed_primary` | — | — | Votes cast for candidates/lists without mandates | — | — | 0 | `54451`, `34730`, `28504` |
| 13 | `votes_total` | integer | `scale` | `printed_agg_rate` | — | — | Total votes cast | — | — | 0 | `586352`, `104979`, `46431` |
| 14 | `source_volume` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier and page | — | — | 0 | `NSI010000337_pXIV`, `NSI010000440_pXV`, `NSI010000440_pXVI` |
| 15 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator electoral-system note | — | — | 0 | `Pre-PR / mixed candidacy sys...`, `Proportional representation ...` |
