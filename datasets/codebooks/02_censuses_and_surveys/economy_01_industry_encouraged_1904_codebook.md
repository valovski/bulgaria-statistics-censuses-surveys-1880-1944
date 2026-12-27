# Per-Table Diplomatic Codebook: `economy_01_industry_encouraged_1904.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/economy_01_industry_encouraged_1904.csv`](../../02_censuses_and_surveys/tables/economy_01_industry_encouraged_1904.csv) (`10` rows × `35` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** Таблица I. Пласиранъ въ земя, сгради, инсталации и машини капиталъ *).
- **Printed Title (FR):** Tableau 1. Capital placé en terrain, bâtiments, installations et machines *).
- **Source Volume / Pages:** NSI010000255 pp. pp. 2-5, 10-13, 26-29, 42-45
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | — | Survey reference year (1904) | — | — | 0 | `1904` |
| 2 | `industry_code` | string | `nominal` | `structural_key` | Означение на индустриитѣ (I., II., III.) | Désignation des industries (I., II., III.) | Industry group Roman numeral code | — | — | 0 | `I`, `II`, `III` |
| 3 | `industry_bg` | string | `nominal` | `structural_key` | Означение на индустриитѣ | Désignation des industries | Designation of industries in Bulgarian | — | — | 0 | `Минни индустрии`, `Метални индустрии`, `Керамически индустрии` |
| 4 | `industry_en` | string | `nominal` | `structural_key` | Означение на индустриитѣ | Désignation des industries | Designation of industries in English | — | — | 0 | `Mining industries`, `Metal industries`, `Ceramic industries` |
| 5 | `establishments` | integer | `scale` | `printed_primary` | Брой на заведенията | Nombre des établissements | Number of establishments | — | — | 0 | `3`, `8`, `6` |
| 6 | `initial_capital_leva` | numeric | `scale` | `printed_agg_rate` | Първоначаленъ капиталъ -> Всичко [лева, ст.] | Capital initial -> Total [frcs, cts] | Initial capital placed in land, buildings, installations and machines, total (leva/francs) | — | — | 0 | `66750.92`, `191641.84`, `1730237.16` |
| 7 | `placed_capital_1904_leva` | numeric | `scale` | `printed_agg_rate` | Вложенъ до 31. XII. 1904 г. капиталъ -> Всичко [лева, ст.] | Capital placé jusqu'au 31. XII. 1904 -> Total [frcs, cts] | Capital placed up to 31 December 1904 in land, buildings, installations and machines, total (leva/francs) | — | — | 0 | `1463399.68`, `399083.50`, `2490540.39` |
| 8 | `inventory_value_1904_leva` | numeric | `scale` | `printed_agg_rate` | Инвентарна стойность на 31. XII. 1904 г. -> Всичко [лева, ст.] | Valeur d'inventaire au 31. XII. 1904 -> Total [frcs, cts] | Inventory value on 31 December 1904 of land, buildings, installations and machines, total (leva/francs) | — | — | 0 | `774077.52`, `369698.34`, `1926898.87` |
| 9 | `admin_tech_male` | integer | `scale` | `printed_primary` | — | — | Administrative and technical personnel, males | — | — | 0 | `72`, `28`, `37` |
| 10 | `admin_tech_female` | integer | `scale` | `printed_primary` | — | — | Administrative and technical personnel, females | — | — | 0 | `0`, `1`, `3` |
| 11 | `admin_tech_total` | integer | `scale` | `printed_agg_rate` | — | — | Administrative and technical personnel, total | — | — | 0 | `72`, `28`, `37` |
| 12 | `workers_male` | integer | `scale` | `printed_primary` | — | — | Workers, males | — | — | 0 | `1347`, `238`, `170` |
| 13 | `workers_female` | integer | `scale` | `printed_primary` | — | — | Workers, females | — | — | 0 | `0`, `65`, `106` |
| 14 | `workers_total` | integer | `scale` | `printed_agg_rate` | — | — | Workers, total | — | — | 0 | `1347`, `238`, `170` |
| 15 | `personnel_total` | integer | `scale` | `printed_agg_rate` | — | — | Total personnel | — | — | 0 | `1419`, `266`, `207` |
| 16 | `establishments_with_motors` | integer | `scale` | `printed_primary` | — | — | Establishments equipped with motors | — | — | 0 | `2`, `6`, `5` |
| 17 | `motors_steam_stationary_n` | integer | `scale` | `printed_primary` | — | — | Stationary steam motors, number | — | — | 0 | `2`, `4`, `3` |
| 18 | `motors_steam_stationary_hp` | numeric | `scale` | `printed_primary` | — | — | Stationary steam motors, horsepower | — | — | 0 | `70.0`, `22.0`, `142.0` |
| 19 | `motors_locomobiles_n` | integer | `scale` | `printed_primary` | — | — | Locomobile steam engines, number | — | — | 0 | `0`, `1`, `7` |
| 20 | `motors_locomobiles_hp` | numeric | `scale` | `printed_primary` | — | — | Locomobile steam engines, horsepower | — | — | 0 | `0.0`, `3.0`, `64.0` |
| 21 | `motors_turbines_n` | integer | `scale` | `printed_primary` | — | — | Turbine motors, number | — | — | 0 | `0`, `9`, `7` |
| 22 | `motors_turbines_hp` | numeric | `scale` | `printed_primary` | — | — | Turbine motors, horsepower | — | — | 0 | `0.0`, `321.0`, `182.0` |
| 23 | `motors_waterwheels_n` | integer | `scale` | `printed_primary` | — | — | Waterwheel motors, number | — | — | 0 | `0`, `11`, `4` |
| 24 | `motors_waterwheels_hp` | numeric | `scale` | `printed_primary` | — | — | Waterwheel motors, horsepower | — | — | 0 | `0.0`, `29.0`, `65.0` |
| 25 | `motors_oil_benzine_n` | integer | `scale` | `printed_primary` | — | — | Oil and benzine motors, number | — | — | 0 | `0`, `2`, `1` |
| 26 | `motors_oil_benzine_hp` | numeric | `scale` | `printed_primary` | — | — | Oil and benzine motors, horsepower | — | — | 0 | `0.0`, `16.0`, `3.0` |
| 27 | `motors_electric_n` | integer | `scale` | `printed_primary` | — | — | Electric motors, number | — | — | 0 | `1`, `0`, `4` |
| 28 | `motors_electric_hp` | numeric | `scale` | `printed_primary` | — | — | Electric motors, horsepower | — | — | 0 | `1.25`, `2.0`, `0.0` |
| 29 | `motors_other_n` | integer | `scale` | `printed_primary` | — | — | Other motors, number | — | — | 0 | `0`, `1`, `4` |
| 30 | `motors_other_hp` | numeric | `scale` | `printed_primary` | — | — | Other motors, horsepower | — | — | 0 | `0.0`, `12.0`, `7.0` |
| 31 | `motors_total_n` | integer | `scale` | `printed_agg_rate` | — | — | Total motors, number | — | — | 0 | `3`, `8`, `11` |
| 32 | `motors_total_hp` | numeric | `scale` | `printed_agg_rate` | — | — | Total motors, horsepower | — | — | 0 | `71.25`, `43.0`, `218.0` |
| 33 | `annual_production_value_1904_leva` | numeric | `scale` | `printed_primary` | — | — | Annual production value in 1904 (leva) | — | — | 0 | `1367924.29`, `502287.19`, `440390.20` |
| 34 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010000255` |
| 35 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 2-5, 10-13, 26-29, 42-45` |
