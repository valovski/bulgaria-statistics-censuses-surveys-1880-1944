# Per-Table Diplomatic Codebook: `economy_04_farm_tenure_machinery_1926_1934.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/economy_04_farm_tenure_machinery_1926_1934.csv`](../../02_censuses_and_surveys/tables/economy_04_farm_tenure_machinery_1926_1934.csv) (`66` rows × `52` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** — (crops show front-matter pp. XX, XXI, XXX, XXXI; data pp. 2-4, 8-9, 12-13 not on provided crops)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010001058 pp. pp. 3, 12-13; NSI010001387 pp. pp. 2-4, 8-9
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | ПРЕБРОЯВАНЕ НА 31. XII. 1934 | — | Agricultural census year | — | — | 0 | `1926`, `1934` |
| 2 | `settlement_type` | string | `nominal` | `structural_key` | — | — | Settlement type (urban vs rural) | — | — | 0 | `Urban`, `Rural` |
| 3 | `size_bracket_bg` | string | `nominal` | `structural_key` | — | — | Farm size bracket in Bulgarian (decares) | — | — | 0 | `До 10 декари`, `10 - 20 декари`, `20 - 30 декари` |
| 4 | `size_bracket_en` | string | `nominal` | `structural_key` | — | — | Farm size bracket in English (decares) | — | — | 0 | `Up to 10 decares`, `10 to 20 decares`, `20 to 30 decares` |
| 5 | `farms_total` | integer | `scale` | `printed_agg_rate` | — | — | Total number of agricultural holdings | — | — | 0 | `40076`, `14281`, `7892` |
| 6 | `parcels_total` | integer | `scale` | `printed_agg_rate` | парчета | — | Total number of parcels | — | — | 34 | `85171`, `70561`, `53316` |
| 7 | `exploited_area_decares` | numeric | `scale` | `printed_agg_rate` | стопанисвана земя (decares) | terres exploitées | Exploited area in decares | — | — | 0 | `165273.1`, `198227.5`, `189439.9` |
| 8 | `cultivated_area_decares` | numeric | `scale` | `printed_agg_rate` | — | — | Cultivated area in decares | — | — | 0 | `149651.0`, `179373.5`, `172229.4` |
| 9 | `arable_decares` | numeric | `scale` | `printed_primary` | Ниви (вкл. люцерна и пр.) | — | Arable land in decares | — | — | 34 | `64537.8`, `126286.3`, `129358.5` |
| 10 | `vegetable_gardens_decares` | numeric | `scale` | `printed_primary` | Градини зеленчукови | jardins potagers | Vegetable gardens in decares | — | — | 34 | `4101.6`, `6353.1`, `4657.3` |
| 11 | `vineyards_decares` | numeric | `scale` | `printed_primary` | Лозя | — | Vineyards in decares | — | — | 34 | `75877.1`, `40719.6`, `22114.6` |
| 12 | `orchards_decares` | numeric | `scale` | `printed_primary` | — | — | Orchards in decares | — | — | 34 | `4923.4`, `5036.1`, `3532.2` |
| 13 | `mulberry_decares` | numeric | `scale` | `printed_primary` | — | jardins de mûriers | Mulberry gardens in decares | — | — | 34 | `1770.0`, `1907.9`, `1413.3` |
| 14 | `rose_gardens_decares` | numeric | `scale` | `printed_primary` | — | roseraies | Rose gardens in decares | — | — | 34 | `1017.9`, `1203.6`, `835.2` |
| 15 | `meadows_decares` | numeric | `scale` | `printed_primary` | Ливади | — | Meadows in decares | — | — | 34 | `7835.8`, `19152.8`, `20718.4` |
| 16 | `uncultivated_area_decares` | numeric | `scale` | `printed_agg_rate` | — | — | Uncultivated area in decares | — | — | 34 | `11814.4`, `17960.6`, `16211.7` |
| 17 | `pastures_decares` | numeric | `scale` | `printed_primary` | — | — | Pastures in decares | — | — | 34 | `881.7`, `2122.7`, `1678.7` |
| 18 | `forests_decares` | numeric | `scale` | `printed_primary` | — | — | Forests in decares | — | — | 34 | `4138.2`, `9944.3`, `10695.8` |
| 19 | `wasteland_decares` | numeric | `scale` | `printed_primary` | — | — | Wasteland and uncultivated land in decares | — | — | 34 | `6662.3`, `5770.4`, `3671.9` |
| 20 | `other_uncultivated_decares` | numeric | `scale` | `printed_primary` | — | — | Other uncultivated land in decares | — | — | 34 | `132.2`, `123.2`, `165.3` |
| 21 | `farms_own_only` | integer | `scale` | `printed_primary` | — | — | Holdings with own land only | — | — | 0 | `35266`, `11546`, `6064` |
| 22 | `farms_own_ge50pct` | integer | `scale` | `printed_primary` | — | — | Holdings with own land 50% or more | — | — | 0 | `736`, `1031`, `861` |
| 23 | `farms_own_lt50pct` | integer | `scale` | `printed_primary` | — | — | Holdings with own land less than 50% | — | — | 0 | `548`, `596`, `440` |
| 24 | `farms_rented_only` | integer | `scale` | `printed_primary` | — | — | Holdings with rented land only | — | — | 0 | `3526`, `1108`, `527` |
| 25 | `own_land_decares` | numeric | `scale` | `printed_primary` | — | — | Own land area in decares | — | — | 0 | `145601.3`, `173533.8`, `163693.8` |
| 26 | `rented_land_decares` | numeric | `scale` | `printed_primary` | — | — | Rented land area in decares | — | — | 0 | `19671.8`, `24693.7`, `25746.1` |
| 27 | `own_acquired_inheritance_decares` | numeric | `scale` | `printed_primary` | — | — | Own land acquired by inheritance in decares | — | — | 32 | `85142.9`, `110180.9`, `108762.4` |
| 28 | `own_acquired_purchase_decares` | numeric | `scale` | `printed_primary` | — | — | Own land acquired by purchase in decares | — | — | 32 | `54054.0`, `55158.0`, `46203.0` |
| 29 | `own_acquired_other_decares` | numeric | `scale` | `printed_primary` | — | — | Own land acquired by other means in decares | — | — | 32 | `6404.4`, `8194.9`, `8728.4` |
| 30 | `farms_leasing_out` | integer | `scale` | `printed_primary` | — | — | Holdings leasing out land | — | — | 34 | `7146`, `2870`, `1367` |
| 31 | `leased_out_decares` | numeric | `scale` | `printed_primary` | — | — | Land leased out in decares | — | — | 34 | `147827.2`, `60619.0`, `36268.2` |
| 32 | `mach_wooden_ards` | integer | `scale` | `printed_primary` | — | — | Wooden ards (ralo), count | — | — | 32 | `1182`, `2538`, `2629` |
| 33 | `mach_wooden_plows_trupitsi` | integer | `scale` | `printed_primary` | — | — | Wooden plows (trupitsi), count | — | — | 32 | `132`, `343`, `412` |
| 34 | `mach_iron_plows` | integer | `scale` | `printed_primary` | — | — | Iron plows, count | — | — | 32 | `522`, `1405`, `1784` |
| 35 | `mach_tractors` | integer | `scale` | `printed_primary` | — | — | Tractors, count | — | — | 32 | `3`, `0`, `1` |
| 36 | `mach_cultivators` | integer | `scale` | `printed_primary` | — | — | Cultivators, count | — | — | 32 | `16`, `22`, `40` |
| 37 | `mach_harrows` | integer | `scale` | `printed_primary` | — | — | Harrows, count | — | — | 32 | `29`, `93`, `142` |
| 38 | `mach_rollers` | integer | `scale` | `printed_primary` | — | — | Rollers, count | — | — | 32 | `5`, `3`, `7` |
| 39 | `mach_seeders` | integer | `scale` | `printed_primary` | — | — | Seed drills, count | — | — | 32 | `1`, `0`, `3` |
| 40 | `mach_mowers` | integer | `scale` | `printed_primary` | — | — | Mowers, count | — | — | 32 | `1`, `2`, `0` |
| 41 | `mach_hay_rakes` | integer | `scale` | `printed_primary` | — | — | Hay rakes, count | — | — | 32 | `0`, `4`, `2` |
| 42 | `mach_harvesters` | integer | `scale` | `printed_primary` | — | — | Harvesters/reapers, count | — | — | 32 | `3`, `8`, `9` |
| 43 | `mach_threshers` | integer | `scale` | `printed_primary` | — | — | Threshing machines, count | — | — | 32 | `18`, `9`, `17` |
| 44 | `mach_threshing_sledges_dikani` | integer | `scale` | `printed_primary` | — | — | Threshing sledges (dikani), count | — | — | 32 | `132`, `576`, `896` |
| 45 | `mach_winnowers` | integer | `scale` | `printed_primary` | — | — | Winnowers, count | — | — | 32 | `24`, `85`, `133` |
| 46 | `mach_trieurs` | integer | `scale` | `printed_primary` | — | — | Grain sorters (trieurs), count | — | — | 32 | `30`, `21`, `16` |
| 47 | `mach_corn_shellers` | integer | `scale` | `printed_primary` | — | — | Corn shellers, count | — | — | 32 | `44`, `51`, `58` |
| 48 | `mach_cream_separators` | integer | `scale` | `printed_primary` | — | — | Cream separators, count | — | — | 32 | `60`, `68`, `45` |
| 49 | `mach_sprayers` | integer | `scale` | `printed_primary` | — | — | Vineyard sprayers, count | — | — | 32 | `4079`, `2516`, `1547` |
| 50 | `mach_other` | integer | `scale` | `printed_primary` | — | — | Other agricultural machinery and implements, count | — | — | 32 | `19`, `13`, `12` |
| 51 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010001058`, `NSI010001387` |
| 52 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 3, 12-13`, `pp. 2-4, 8-9` |
