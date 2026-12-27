# Per-Table Diplomatic Codebook: `military_01_conscription_cohorts_1897_1911.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/military_01_conscription_cohorts_1897_1911.csv`](../../01_national_time_series/tables/military_01_conscription_cohorts_1897_1911.csv) (`15` rows × `38` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** Сравнителна таблица за наборитѣ отъ 1897 до 1911 години
- **Printed Title (FR):** Tableau comparatif des recrutements de 1897 à 1911.
- **Source Volume / Pages:** NSI010000466_p2-3_pdf012-013
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | 1897 год. ... 1911 год. | 1897 год. ... 1911 год. | Conscription year | — | — | 0 | `1897`, `1898`, `1899` |
| 2 | `cohort_roman` | string | `nominal` | `structural_key` | XXI ... XXXV | XXI ... XXXV | Conscription cohort Roman numeral | — | — | 0 | `XXI`, `XXII`, `XXIII` |
| 3 | `conscripts_presented_total` | integer | `scale` | `printed_agg_rate` | а) Правилно прѣдставени прѣдъ наборнитѣ комисии младежи -> Всичко | a) Jeunes gens présentés régulièrement devant les commissions de recrutement -> Total | Total young men regularly presented before recruitment commissions | — | — | 0 | `46209`, `43968`, `52110` |
| 4 | `nat_bulgarians` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Българи | b) Répartition des jeunes gens par nationalité -> Bulgares | Young men by nationality: Bulgarians | — | — | 0 | `36104`, `34250`, `41742` |
| 5 | `nat_turks` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Турци | b) Répartition des jeunes gens par nationalité -> Turcs | Young men by nationality: Turks | — | — | 0 | `7198`, `6807`, `6602` |
| 6 | `nat_greeks` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Гърци | b) Répartition des jeunes gens par nationalité -> Grecs | Young men by nationality: Greeks | — | — | 0 | `655`, `805`, `1114` |
| 7 | `nat_jews` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Евреи | b) Répartition des jeunes gens par nationalité -> Juifs | Young men by nationality: Jews | — | — | 0 | `417`, `391`, `394` |
| 8 | `nat_armenians` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Арменци | b) Répartition des jeunes gens par nationalité -> Arméniens | Young men by nationality: Armenians | — | — | 0 | `96`, `90`, `97` |
| 9 | `nat_roma` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Цигани | b) Répartition des jeunes gens par nationalité -> Tziganes | Young men by nationality: Tziganes (Roma) | — | — | 0 | `567`, `712`, `1142` |
| 10 | `nat_other_unknown` | integer | `scale` | `printed_primary` | б) Разпрѣдѣление на младежитѣ по народность -> Други народности и непоказани | b) Répartition des jeunes gens par nationalité -> Autres nationalités et nationalités inconnues | Young men by nationality: other nationalities and unknown nationalities | — | — | 0 | `1172`, `913`, `1019` |
| 11 | `bg_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Българи -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Bulgares -> illettrés | Bulgarian young men, illiterate | — | — | 0 | `15729`, `13281`, `13495` |
| 12 | `bg_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Българи -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Bulgares -> lettrés | Bulgarian young men, literate | — | — | 0 | `20343`, `20960`, `28173` |
| 13 | `turk_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Турци -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Turcs -> illettrés | Turkish young men, illiterate | — | — | 0 | `6843`, `6420`, `6185` |
| 14 | `turk_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Турци -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Turcs -> lettrés | Turkish young men, literate | — | — | 0 | `354`, `382`, `406` |
| 15 | `greek_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Гърци -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Grecs -> illettrés | Greek young men, illiterate | — | — | 0 | `294`, `377`, `561` |
| 16 | `greek_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Гърци -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Grecs -> lettrés | Greek young men, literate | — | — | 0 | `360`, `428`, `552` |
| 17 | `jew_illiterate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Евреи -> неграмотни | c) Répartition des jeunes gens par nationalité et instruction -> Juifs -> illettrés | Jewish young men, illiterate | — | — | 0 | `72`, `34`, `43` |
| 18 | `jew_literate` | integer | `scale` | `printed_primary` | в) Разпрѣдѣление на младежитѣ по народность и грамотность -> Евреи -> грамотни | c) Répartition des jeunes gens par nationalité et instruction -> Juifs -> lettrés | Jewish young men, literate | — | — | 0 | `345`, `355`, `350` |
| 19 | `armenian_illiterate` | integer | `scale` | `printed_primary` | — | — | Armenian young men, illiterate | — | — | 0 | `19`, `12`, `11` |
| 20 | `armenian_literate` | integer | `scale` | `printed_primary` | — | — | Armenian young men, literate | — | — | 0 | `77`, `78`, `86` |
| 21 | `roma_illiterate` | integer | `scale` | `printed_primary` | — | — | Tzigane (Roma) young men, illiterate | — | — | 0 | `544`, `686`, `1080` |
| 22 | `roma_literate` | integer | `scale` | `printed_primary` | — | — | Tzigane (Roma) young men, literate | — | — | 0 | `23`, `26`, `62` |
| 23 | `other_illiterate` | integer | `scale` | `printed_primary` | — | — | Other nationality young men, illiterate | — | — | 0 | `830`, `604`, `696` |
| 24 | `other_literate` | integer | `scale` | `printed_primary` | — | — | Other nationality young men, literate | — | — | 0 | `342`, `309`, `319` |
| 25 | `literacy_unknown` | integer | `scale` | `printed_primary` | — | — | Young men with unknown literacy | — | — | 0 | `34`, `16`, `91` |
| 26 | `total_illiterate` | integer | `scale` | `printed_agg_rate` | — | — | Total illiterate young men | — | — | 0 | `24331`, `21414`, `22071` |
| 27 | `total_literate` | integer | `scale` | `printed_agg_rate` | — | — | Total literate young men | — | — | 0 | `21844`, `22538`, `29948` |
| 28 | `fit_regular` | integer | `scale` | `printed_primary` | — | — | Young men declared fit for military service without dispensation | — | — | 0 | `18571`, `23751`, `21867` |
| 29 | `fit_with_dispensation` | integer | `scale` | `printed_primary` | — | — | Young men declared fit for military service with dispensation | — | — | 0 | `4256`, `3981`, `3719` |
| 30 | `fit_total` | integer | `scale` | `printed_agg_rate` | — | — | Total young men declared fit for military service | — | — | 0 | `22827`, `27732`, `25586` |
| 31 | `deferred_next_year` | integer | `scale` | `printed_primary` | — | — | Young men deferred to the next year | — | — | 0 | `19574`, `11645`, `21933` |
| 32 | `exempt_permanent` | integer | `scale` | `printed_primary` | — | — | Young men permanently exempted | — | — | 0 | `3765`, `4589`, `4590` |
| 33 | `result_unknown` | integer | `scale` | `printed_primary` | — | — | Young men with unknown recruitment decision | — | — | 0 | `43`, `2`, `1` |
| 34 | `bg_literacy_pct_calc` | numeric | `scale` | `curator_derived` | — | — | Curator-calculated percentage literate among Bulgarians (excluding unknown literacy) | **D3:** 100 * bg_literate / (bg_literate + bg_illiterate) | — | 0 | `56.4`, `61.21`, `67.61` |
| 35 | `total_literacy_pct_calc` | numeric | `scale` | `curator_derived` | — | — | Curator-calculated percentage literate among all conscripts (excluding unknown literacy) | **D3:** 100 * total_literate / (total_literate + total_illiterate) | — | 0 | `47.31`, `51.28`, `57.57` |
| 36 | `fit_pct_calc` | numeric | `scale` | `curator_derived` | — | — | Curator-calculated percentage fit among presented conscripts | **D3:** 100 * fit_total / presented_total | — | 0 | `49.4`, `63.07`, `49.1` |
| 37 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | — | 0 | `Exemption-buyout law (1902) ...` |
| 38 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source NSI volume and page reference | — | — | 0 | `NSI010000466_p2-3_pdf012-013` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`bg_literacy_pct_calc` (`D3`):** 100 * bg_literate / (bg_literate + bg_illiterate)
- **`total_literacy_pct_calc` (`D3`):** 100 * total_literate / (total_literate + total_illiterate)
- **`fit_pct_calc` (`D3`):** 100 * fit_total / presented_total
