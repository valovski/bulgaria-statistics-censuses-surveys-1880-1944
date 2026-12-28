# Per-Table Diplomatic Codebook: `households_01_budgets_16_okruzi_1925.csv`

- **Primary CSV:** [`datasets/03_regions/tables/households_01_budgets_16_okruzi_1925.csv`](../../03_regions/tables/households_01_budgets_16_okruzi_1925.csv) (`1232` rows × `14` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** ДОМАКИНСКИ БЮДЖЕТИ — АНКЕТА ВЪРХУ СЕМЕЙНИТѢ ПРИХОДИ И РАЗХОДИ НА ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА ПРЕЗЪ МАРТЪ 1925 ГОД. КНИГА II ЗА ЦАРСТВОТО [cover-page fallback]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010014065
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | [cover page: ПРЕЗЪ МАРТЪ 1925 ГОД.] | — | Survey year (1925) | — | Survey of family incomes and expenditures of civil-servant, artisan, and worker households in March 1925 (BD_BD_61_1925_1928_Kn.II.pdf, PDF p.1). | 0 | `1925` |
| 2 | `month` | string | `nominal` | `structural_key` | [cover page: ПРЕЗЪ МАРТЪ 1925 ГОД.] | — | Survey month (March) | — | — | 0 | `March` |
| 3 | `region_level` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Geographic aggregation level | — | — | 0 | `Okrug_or_Territory`, `Kingdom_Total` |
| 4 | `region_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Region name (Bulgarian) | — | — | 0 | `Гр. София`, `Окръг Бургас`, `Окръг Варна` |
| 5 | `region_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Region name (English) | — | — | 0 | `Sofia City`, `Burgas`, `Varna` |
| 6 | `category_group` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Expenditure category group | — | — | 0 | `Food_Drink_Tobacco`, `Clothing_Housing_Other` |
| 7 | `item_bg` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Expenditure item (Bulgarian) | — | — | 0 | `Хляб`, `Брашно`, `Макарони, фиде и др.` |
| 8 | `item_en` | string | `nominal` | `structural_key` | [not on cover-page fallback crop] | — | Expenditure item (English) | — | — | 0 | `Bread`, `Flour`, `Macaroni, vermicelli, etc.` |
| 9 | `monthly_leva_per_household` | integer | `scale` | `printed_agg_rate` | Разходи на домакинствата изобщо за всички професии, по окрѫзи  /  Срѣдно на домакинство  /  лева | Dépenses des ménages en général pour toutes les professions, par départements  /  Moyenne par ménage  /  lévas | Monthly expenditure per household, leva | — | — | 0 | `778`, `27`, `18` |
| 10 | `region_total_hh_leva` | integer | `scale` | `printed_agg_rate` | Разходи на домакинствата изобщо за всички професии, по окрѫзи  /  Срѣдно на домакинство  /  лева (редъ „Всичко“) | Dépenses des ménages en général pour toutes les professions, par départements  /  Moyenne par ménage  /  lévas (ligne «Total») | Regional total expenditure per household, leva | — | — | 0 | `5194`, `4421`, `4141` |
| 11 | `region_total_per_cu_leva` | numeric | `scale` | `printed_agg_rate` | Разходи на домакинствата изобщо за всички професии, по окрѫзи  /  Срѣдно на консомативна единица  /  лева (редъ „Всичко“) | Dépenses des ménages en général pour toutes les professions, par départements  /  Moyenne par unité de consommation  /  lévas (ligne «Total») | Regional total expenditure per consumption unit, leva | — | — | 0 | `1548.32`, `1337.17`, `1284.01` |
| 12 | `region_food_share_pct` | numeric | `scale` | `printed_agg_rate` | Разходи на домакинствата изобщо за всички професии, по окрѫзи  /  На 100 (редъ „Храна, питиета и тютюнъ“) | Dépenses des ménages en général pour toutes les professions, par départements  /  Pour 100 (ligne «Nourriture, boissons et tabac») | Regional food expenditure share, percent | — | — | 0 | `49.34`, `47.66`, `48.51` |
| 13 | `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | — | 0 | `NSI010014065` |
| 14 | `source_page` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page number | — | — | 0 | `p. 254`, `p. 255`, `p. 256` |
