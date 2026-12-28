# Per-Table Diplomatic Codebook: `households_01_budgets_3_classes_1925.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/households_01_budgets_3_classes_1925.csv`](../../02_censuses_and_surveys/tables/households_01_budgets_3_classes_1925.csv) (`1617` rows × `12` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** ДОМАКИНСКИ БЮДЖЕТИ — АНКЕТА ВЪРХУ СЕМЕЙНИТѢ ПРИХОДИ И РАЗХОДИ НА ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА ПРЕЗЪ МАРТЪ 1925 ГОД. (cover page fallback; data pages not on crop)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010014065
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | ПРЕЗЪ МАРТЪ 1925 ГОД. | — | Survey year (1925) | — | — | 0 | `1925` |
| 2 | `month` | string | `nominal` | `structural_key` | ПРЕЗЪ МАРТЪ 1925 ГОД. | — | Survey month (March) | — | — | 0 | `March` |
| 3 | `social_class_bg` | string | `nominal` | `structural_key` | ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА | — | Household social class in Bulgarian | — | — | 0 | `Чиновници`, `Занаятчии`, `Работници` |
| 4 | `social_class_en` | string | `nominal` | `structural_key` | ЧИНОВНИЧЕСКИ, ЗАНАЯТЧИЙСКИ И РАБОТНИЧЕСКИ ДОМАКИНСТВА | — | Household social class in English | — | — | 0 | `Civil Servants`, `Artisans`, `Workers` |
| 5 | `expenditure_bracket_bg` | string | `nominal` | `structural_key` | — | — | Monthly expenditure bracket in Bulgarian (leva) | — | — | 0 | `По-малко от 3,000 лв.`, `3,000-4,000 лв.`, `4,000-5,000 лв.` |
| 6 | `expenditure_bracket_en` | string | `nominal` | `structural_key` | — | — | Monthly expenditure bracket in English (leva) | — | — | 0 | `Under 3,000 leva`, `3,000-4,000 leva`, `4,000-5,000 leva` |
| 7 | `category_group` | string | `nominal` | `structural_key` | — | — | Expenditure category group | — | — | 0 | `Food_Drink_Tobacco`, `Clothing_Housing_Other` |
| 8 | `item_bg` | string | `nominal` | `structural_key` | — | — | Expenditure item in Bulgarian | — | — | 0 | `Хляб`, `Брашно`, `Макарони, фиде и др.` |
| 9 | `item_en` | string | `nominal` | `structural_key` | — | — | Expenditure item in English | — | — | 0 | `Bread`, `Flour`, `Macaroni, vermicelli, etc.` |
| 10 | `monthly_leva_per_household` | integer | `scale` | `printed_agg_rate` | а) Срѣдно на домакинство  /  Домакинства, чийто месеченъ разходъ, сведенъ къмъ тоя на типово домак., достига до лева:  /  лева; а) Срѣдно на домакинство  /  Изобщо  /  лева | a) Moyenne par ménage  /  Ménages dont les dépenses mensuelles ramenées à celles d'un ménage type, se chiffrent à lévas  /  lévas; a) Moyenne par ménage  /  Tous les ménages  /  lévas | Monthly expenditure per household in leva | — | — | 0 | `982`, `3`, `2` |
| 11 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010014065` |
| 12 | `source_page` | string | `nominal` | `structural_key` | — | — | Source page reference | — | — | 0 | `p. 156`, `p. 190`, `p. 230` |
