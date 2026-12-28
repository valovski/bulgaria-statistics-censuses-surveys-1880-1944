# Per-Table Diplomatic Codebook: `economy_03_land_ownership_1897_1908.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/economy_03_land_ownership_1897_1908.csv`](../../02_censuses_and_surveys/tables/economy_03_land_ownership_1897_1908.csv) (`76` rows × `11` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 1. Експлоатируема земя прѣзъ 1897 и 1908 год., по категории земи. / 3. Експлоатируема земя прѣзъ 1897 и 1908 год. по категории притежания —
- **Printed Title (FR):** 1. Terres exploitées pendant les années 1897 et 1908, par catégories de terres.
- **Source Volume / Pages:** NSI010000441 pp. p. 4; NSI010000441 pp. p. 3
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | — | 0 | `A_private_holdings_by_size`, `B_kingdom_surface_by_ownersh...`, `C_exploited_land_by_use` |
| 2 | `year` | integer | `scale` | `structural_key` | 1897 / 1908 | 1897 / 1908 | Land ownership survey year | — | — | 0 | `1897`, `1908` |
| 3 | `category_bg` | string | `nominal` | `structural_key` | Категории земи / Категории притежания | Catégorie de terres | Land, ownership, or holding-size category in Bulgarian | — | Footnote 1 (p. 3): 'Ниви / Champs' includes vegetable gardens ('Тукъ влизатъ и градинитѣ съ зеленчукъ — Y compris aussi les jardins potagers.'); Footnote 2 (p. 3): 'Други / Autres' includes marshes, islands, swamps, saltworks, nurseries and other lands ('Тукъ влизатъ: сълзинитѣ, островитѣ, блатата, солницитѣ, разсадницитѣ и други земи — Y compris les marécages, les îles, les marais, les salines, les pépinières et autres terres.') (NSI010000441, p. 3). | 0 | `5 и по-малко декари`, `От 5 до 10 декари`, `От 10 до 20 декари` |
| 4 | `category_en` | string | `nominal` | `structural_key` | Категории земи / Категории притежания | Catégorie de terres | Land, ownership, or holding-size category in English | — | — | 0 | `Up to 5 decares`, `5 to 10 decares`, `10 to 20 decares` |
| 5 | `holdings_total` | integer | `scale` | `printed_agg_rate` | Общъ брой на притежанията | Nombre général des possessions | Total number of holdings | — | — | 40 | `166765`, `180304`, `90508` |
| 6 | `holdings_local` | integer | `scale` | `printed_primary` | Отъ тѣхъ  /  мѣстни *) | Dont  /  locales *) | Holdings owned by local inhabitants | — | Footnote *) on p. 4: «Possessions locales dont les propriétaires habitent la même commune.» | 40 | `65870`, `73609`, `37256` |
| 7 | `holdings_non_local` | integer | `scale` | `printed_primary` | Отъ тѣхъ  /  паракендетни **) | Dont  /  non locales **) | Holdings owned by non-local inhabitants | — | Footnote **) on p. 4: «Possessions non locales dont les propriétaires habitent une autre commune.» | 40 | `100895`, `106695`, `53252` |
| 8 | `parcels` | integer | `scale` | `printed_primary` | Парчета | Parcelles | Number of parcels | — | — | 24 | `248129`, `265626`, `247229` |
| 9 | `area_decares` | numeric | `scale` | `printed_primary` | Декари / декари | Décares / décares | Land area in decares | — | — | 0 | `416514.5`, `462317.4`, `672997.5` |
| 10 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010000441` |
| 11 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page reference | — | — | 0 | `p. 4`, `p. 3` |
