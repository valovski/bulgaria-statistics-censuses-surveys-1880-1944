# Per-Table Codebook: `labor_01_industrial_workers_wages_1904_1909.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/labor_01_industrial_workers_wages_1904_1909.csv`](../../02_censuses_and_surveys/tables/labor_01_industrial_workers_wages_1904_1909.csv) (`74` rows × `42` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 1. Заведения, работилници, жилища, персоналъ и заплата. (Общъ прѣгледъ) / 11. Работници по грамотность и степень на образование.
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010014049 pp. pp. 2-3, 20-21; NSI010014049 pp. pp. 22-23; NSI010014049 pp. pp. 24-25; NSI010014049 pp. p. 78
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `panel` | string | `nominal` | `structural_key` | — | — | Table panel identifier | — | — | 0 | `A_industry_workers_wages_lit...`, `B_working_day_hours_distribu...`, `C_daily_wage_bracket_distrib...` |
| 2 | `year` | integer | `scale` | `structural_key` | — | — | Industrial survey year | — | — | 0 | `1909` |
| 3 | `ownership_sector` | string | `nominal` | `structural_key` | а) Частни прѣдприятия | — | Ownership sector (Private vs State enterprises) | — | — | 0 | `Private`, `State` |
| 4 | `category_code` | string | `nominal` | `structural_key` | Индустрии (I, II, III...) | — | Industry group Roman numeral code | — | — | 0 | `I`, `II`, `III` |
| 5 | `category_bg` | string | `nominal` | `structural_key` | Индустрии | — | Industry or bracket category in Bulgarian | — | — | 0 | `Мини и кариери`, `Метални индустрии`, `Керамика` |
| 6 | `category_en` | string | `nominal` | `structural_key` | Индустрии | — | Industry or bracket category in English | — | — | 0 | `Mines and quarries`, `Metal industries`, `Ceramics, brick, cement and ...` |
| 7 | `establishments` | integer | `scale` | `printed_primary` | Заведения | — | Establishments | — | — | 62 | `4`, `16`, `10` |
| 8 | `workshops` | integer | `scale` | `printed_primary` | Работилници | — | Workshops | — | — | 62 | `22`, `97`, `87` |
| 9 | `worker_housing_units` | integer | `scale` | `printed_primary` | Жилища за работнически персоналъ | — | Dwellings for worker personnel | — | — | 62 | `34`, `2`, `105` |
| 10 | `workers_male` | integer | `scale` | `curator_derived` | Работници — Мѫже (Панели A, D; Панели B–C = До 15 г. + Отъ 15 г. нагорѣ) | Ouvriers — Hommes (Panneaux A, D; Panneaux B–C = Jusqu'à 15 ans + 15 ans et plus) | Worker personnel, total, males | **D1:** Panels B and C (NSI010014049 pp.22-25, 54 rows): workers_u15_male + workers_15p_male (source prints age-split columns only); Panels A and D (pp.3, 20-21, 78): directly printed 1:1 | — | 8 | `653`, `887`, `1105` |
| 11 | `workers_female` | integer | `scale` | `curator_derived` | Работници — Жени (Панели A, D; Панели B–C = До 15 г. + Отъ 15 г. нагорѣ) | Ouvriers — Femmes (Panneaux A, D; Panneaux B–C = Jusqu'à 15 ans + 15 ans et plus) | Worker personnel, total, females | **D1:** Panels B and C (NSI010014049 pp.22-25, 54 rows): workers_u15_female + workers_15p_female (source prints age-split columns only); Panels A and D (pp.3, 20-21, 78): directly printed 1:1 | — | 8 | `0`, `4`, `148` |
| 12 | `workers_total` | integer | `scale` | `curator_derived` | Работнишки персоналъ -> всичко (м. + ж.; no both-sexes column printed on p. 3 or p. 21) | — | Worker personnel, total (both sexes, male + female) | **D1:** workers_male + workers_female | — | 0 | `653`, `891`, `1253` |
| 13 | `workers_u15_male` | integer | `scale` | `printed_primary` | Работници, които работятъ дневно часа:  /  До 15 годишна възрасть вкл.  /  м.; Работници съ дневна заплата лева  /  До 15 годишна възрасть вкл.  /  м. | — | Workers under 15 years of age, males | — | — | 20 | `3`, `0`, `1` |
| 14 | `workers_u15_female` | integer | `scale` | `printed_primary` | Работници, които работятъ дневно часа:  /  До 15 годишна възрасть вкл.  /  ж.; Работници съ дневна заплата лева  /  До 15 годишна възрасть вкл.  /  ж. | — | Workers under 15 years of age, females | — | — | 20 | `19`, `0`, `4` |
| 15 | `workers_15p_male` | integer | `scale` | `printed_primary` | Работници, които работятъ дневно часа:  /  Отъ 15 год. възрасть нагорѣ  /  м.; Работници съ дневна заплата лева  /  Отъ 15 год. възрасть нагорѣ  /  м. | — | Workers 15 years of age and older, males | — | — | 20 | `268`, `730`, `19` |
| 16 | `workers_15p_female` | integer | `scale` | `printed_primary` | Работници, които работятъ дневно часа:  /  Отъ 15 год. възрасть нагорѣ  /  ж.; Работници съ дневна заплата лева  /  Отъ 15 год. възрасть нагорѣ  /  ж. | — | Workers 15 years of age and older, females | — | — | 20 | `24`, `0`, `19` |
| 17 | `literate_male` | integer | `scale` | `printed_agg_rate` | Грамотни -> Всичко -> м. | — | Literate workers, total, males | — | — | 62 | `424`, `845`, `673` |
| 18 | `literate_female` | integer | `scale` | `printed_agg_rate` | Грамотни -> Всичко -> ж. | — | Literate workers, total, females | — | — | 62 | `0`, `3`, `78` |
| 19 | `illiterate_male` | integer | `scale` | `printed_primary` | Неграмотни -> м. | — | Illiterate workers, males | — | — | 62 | `229`, `42`, `413` |
| 20 | `illiterate_female` | integer | `scale` | `printed_primary` | Неграмотни -> ж. | — | Illiterate workers, females | — | — | 62 | `0`, `1`, `66` |
| 21 | `lit_unspec_male` | integer | `scale` | `printed_primary` | Съ непоказана грамотность -> м. | — | Workers with unspecified literacy, males | — | — | 62 | `0`, `19`, `31` |
| 22 | `lit_unspec_female` | integer | `scale` | `printed_primary` | Съ непоказана грамотность -> ж. | — | Workers with unspecified literacy, females | — | — | 62 | `0`, `4`, `124` |
| 23 | `admin_tech_unpaid_owners_partners` | integer | `scale` | `printed_primary` | Административ. и технич. персоналъ -> безъ заплата стопани и съдружници | — | Administrative and technical personnel: unpaid owners and partners | — | — | 62 | `2`, `16`, `10` |
| 24 | `admin_tech_paid` | integer | `scale` | `printed_primary` | Административ. и технич. персоналъ -> съ заплата | — | Administrative and technical personnel: salaried/paid | — | — | 62 | `34`, `84`, `51` |
| 25 | `daily_wage_bill_male_leva` | numeric | `scale` | `printed_primary` | Заплата -> на работнишкия персоналъ — дневна -> Обща сума -> за мѫжетѣ [лева] | — | Daily wage bill of worker personnel, for males (leva) | — | — | 62 | `1768.39`, `2121.01`, `2156.32` |
| 26 | `daily_wage_bill_female_leva` | numeric | `scale` | `printed_primary` | Заплата -> на работнишкия персоналъ — дневна -> Обща сума -> за женитѣ [лева] | — | Daily wage bill of worker personnel, for females (leva) | — | — | 62 | `0.00`, `5.30`, `172.16` |
| 27 | `mean_daily_wage_male_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на работнишкия персоналъ — дневна -> Срѣдня заплата -> на 1 мѫжъ [лева] | — | Average daily wage of worker personnel, per 1 male (leva) | — | — | 62 | `2.72`, `2.49`, `1.96` |
| 28 | `mean_daily_wage_female_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на работнишкия персоналъ — дневна -> Срѣдня заплата -> на 1 жена [лева] | — | Average daily wage of worker personnel, per 1 female (leva) | — | — | 66 | `1.33`, `1.17`, `1.05` |
| 29 | `mean_daily_wage_all_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на работнишкия персоналъ — дневна -> Срѣдня заплата -> изобщо [лева] | — | Average daily wage of worker personnel, overall (leva) | — | — | 62 | `2.72`, `2.49`, `1.87` |
| 30 | `annual_admin_tech_salary_bill_leva` | integer | `scale` | `printed_primary` | Заплата -> на админ. и технич. персон. — годишна -> Обща сума [лева] | — | Annual salary bill of administrative and technical personnel, total sum (leva) | — | — | 62 | `101880`, `173740`, `99390` |
| 31 | `mean_annual_admin_tech_salary_leva` | numeric | `scale` | `printed_agg_rate` | Заплата -> на админ. и технич. персон. — годишна -> Срѣдня заплата на 1 лице [лева] | — | Average annual salary of administrative and technical personnel, per 1 person (leva) | — | — | 62 | `2996.00`, `2068.33`, `1948.82` |
| 32 | `strikes_total` | integer | `scale` | `printed_agg_rate` | Брой на обявенитѣ стачки  /  всичко | — | Total number of strikes | — | — | 66 | `1`, `2`, `3` |
| 33 | `strike_days` | numeric | `scale` | `printed_primary` | Стачни дни | — | Duration of strikes in days | — | — | 66 | `4.0`, `9.0`, `117.0` |
| 34 | `strikers_total` | integer | `scale` | `printed_agg_rate` | Брой на стачницитѣ | — | Total number of striking workers | — | — | 66 | `250`, `14`, `200` |
| 35 | `strikes_won_full` | integer | `scale` | `printed_primary` | Изходъ на стачкитѣ  /  Брой на стачкитѣ, свършили  /  съ пъл. успѣхъ | — | Strikes won in full | — | — | 66 | `0`, `2`, `3` |
| 36 | `strikes_won_partial` | integer | `scale` | `printed_primary` | Изходъ на стачкитѣ  /  Брой на стачкитѣ, свършили  /  съ частиченъ успѣхъ | — | Strikes won partially | — | — | 66 | `1`, `0`, `2` |
| 37 | `strikes_failed` | integer | `scale` | `printed_primary` | Изходъ на стачкитѣ  /  Брой на стачкитѣ, свършили  /  съ неуспѣхъ | — | Strikes failed/lost | — | — | 66 | `0`, `2`, `1` |
| 38 | `lost_worker_days` | integer | `scale` | `printed_primary` | Изгубени надници  /  Брой | — | Worker-days lost due to strikes | — | — | 66 | `1200`, `68`, `18630` |
| 39 | `lost_wages_leva` | integer | `scale` | `printed_primary` | Изгубени надници  /  Сума  /  лева | — | Lost worker wages due to strikes (leva) | — | — | 66 | `5000`, `165`, `32048` |
| 40 | `firm_loss_leva` | integer | `scale` | `printed_primary` | Загуба на заведенията отъ стачкитѣ  /  лева | — | Firm losses due to strikes (leva) | — | — | 68 | `31459`, `1750`, `265` |
| 41 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010014049` |
| 42 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page range | — | — | 0 | `pp. 2-3, 20-21`, `pp. 22-23`, `pp. 24-25` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`workers_male` (`D1`):** Panels B and C (NSI010014049 pp.22-25, 54 rows): workers_u15_male + workers_15p_male (source prints age-split columns only); Panels A and D (pp.3, 20-21, 78): directly printed 1:1
- **`workers_female` (`D1`):** Panels B and C (NSI010014049 pp.22-25, 54 rows): workers_u15_female + workers_15p_female (source prints age-split columns only); Panels A and D (pp.3, 20-21, 78): directly printed 1:1
- **`workers_total` (`D1`):** workers_male + workers_female
