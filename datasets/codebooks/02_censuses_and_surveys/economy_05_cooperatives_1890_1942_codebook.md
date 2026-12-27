# Per-Table Diplomatic Codebook: `economy_05_cooperatives_1890_1942.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/economy_05_cooperatives_1890_1942.csv`](../../02_censuses_and_surveys/tables/economy_05_cooperatives_1890_1942.csv) (`24` rows × `38` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** — (crops show pp. 18, 19, 22, 27; Table 1 pp. 2-11 not on provided crops)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010001497 pp. pp. 2-11
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | 1941 / 1942 | 1941 / 1942 | Survey reference year (1941 or 1942) | — | — | 0 | `1941`, `1942` |
| 2 | `sector_code` | integer | `nominal` | `structural_key` | — | — | Cooperative sector code | — | — | 0 | `01`, `02`, `03` |
| 3 | `sector_bg` | string | `nominal` | `structural_key` | Видове сдружения | Espèces de coopératives | Cooperative sector/type in Bulgarian | — | — | 0 | `Сдружения в областта на прои...`, `Сдружения в областта на търг...`, `Сдружения в областта на кред...` |
| 4 | `sector_en` | string | `nominal` | `structural_key` | Видове сдружения | Espèces de coopératives | Cooperative sector/type in English | — | — | 0 | `Production cooperatives`, `Commerce and consumer cooper...`, `Credit cooperatives` |
| 5 | `settlement_type` | string | `nominal` | `structural_key` | Местонахождение на сдружението (градове / села) | Siège des coopératives (villes / villages) | Seat of the cooperative (cities/towns vs villages) | — | — | 0 | `Urban`, `Rural` |
| 6 | `coops_active` | integer | `scale` | `printed_primary` | — | — | Active cooperatives | — | — | 0 | `282`, `619`, `277` |
| 7 | `coops_inactive` | integer | `scale` | `printed_primary` | — | — | Inactive cooperatives | — | — | 0 | `91`, `216`, `86` |
| 8 | `coops_merged` | integer | `scale` | `printed_primary` | — | — | Merged cooperatives | — | — | 0 | `27`, `42`, `28` |
| 9 | `coops_permanently_closed` | integer | `scale` | `printed_primary` | — | — | Permanently closed/dissolved cooperatives | — | — | 0 | `631`, `252`, `660` |
| 10 | `coops_total_registered` | integer | `scale` | `printed_agg_rate` | — | — | Total registered cooperatives | — | — | 0 | `1031`, `1129`, `1051` |
| 11 | `coops_transferred_from_other` | integer | `scale` | `printed_primary` | — | — | Cooperatives transferred from other categories | — | — | 0 | `42`, `29`, `46` |
| 12 | `coops_transferred_to_other` | integer | `scale` | `printed_primary` | — | — | Cooperatives transferred to other categories | — | — | 0 | `76`, `21`, `80` |
| 13 | `founded_1890_1900` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1890-1900 | — | — | 0 | `0`, `7`, `1` |
| 14 | `founded_1901_1905` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1901-1905 | — | — | 0 | `7`, `2`, `13` |
| 15 | `founded_1906_1910` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1906-1910 | — | — | 0 | `27`, `15`, `14` |
| 16 | `founded_1911_1915` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1911-1915 | — | — | 0 | `49`, `26`, `50` |
| 17 | `founded_1916_1920` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1916-1920 | — | — | 0 | `161`, `68`, `159` |
| 18 | `founded_1921_1925` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1921-1925 | — | — | 0 | `286`, `196`, `288` |
| 19 | `founded_1926_1930` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1926-1930 | — | — | 0 | `149`, `196`, `151` |
| 20 | `founded_1931_1935` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1931-1935 | — | — | 0 | `197`, `234`, `235` |
| 21 | `founded_1936_1940` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1936-1940 | — | — | 0 | `177`, `353`, `176` |
| 22 | `founded_1941` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1941 | — | — | 0 | `12`, `31`, `14` |
| 23 | `founded_1942` | integer | `scale` | `printed_primary` | — | — | Cooperatives founded in 1942 | — | — | 0 | `0`, `16`, `25` |
| 24 | `founded_total` | integer | `scale` | `printed_agg_rate` | — | — | Total cooperatives founded across all cohorts | — | — | 0 | `1065`, `1121`, `1085` |
| 25 | `active_founded_1890_1900` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1890-1900 | — | — | 0 | `0`, `3`, `9` |
| 26 | `active_founded_1901_1905` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1901-1905 | — | — | 0 | `3`, `0`, `107` |
| 27 | `active_founded_1906_1910` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1906-1910 | — | — | 0 | `1`, `4`, `3` |
| 28 | `active_founded_1911_1915` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1911-1915 | — | — | 0 | `6`, `13`, `5` |
| 29 | `active_founded_1916_1920` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1916-1920 | — | — | 0 | `28`, `20`, `39` |
| 30 | `active_founded_1921_1925` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1921-1925 | — | — | 0 | `62`, `93`, `59` |
| 31 | `active_founded_1926_1930` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1926-1930 | — | — | 0 | `36`, `107`, `101` |
| 32 | `active_founded_1931_1935` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1931-1935 | — | — | 0 | `62`, `158`, `58` |
| 33 | `active_founded_1936_1940` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1936-1940 | — | — | 0 | `80`, `217`, `68` |
| 34 | `active_founded_1941` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1941 | — | — | 0 | `4`, `7`, `12` |
| 35 | `active_founded_1942` | integer | `scale` | `printed_primary` | — | — | Active cooperatives founded in 1942 | — | — | 0 | `0`, `7`, `10` |
| 36 | `active_cohorts_total` | integer | `scale` | `printed_agg_rate` | — | — | Total active cooperatives across all cohorts | — | — | 0 | `282`, `619`, `277` |
| 37 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010001497` |
| 38 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 2-11` |
