# Per-Table Diplomatic Codebook: `economy_01_farms_machinery_16_okruzi_1926.csv`

- **Primary CSV:** [`datasets/03_regions/tables/economy_01_farms_machinery_16_okruzi_1926.csv`](../../03_regions/tables/economy_01_farms_machinery_16_okruzi_1926.csv) (`48` rows × `45` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** Таблица 5. — Използуванъ въ частнитѣ и дружествени земедѣлски стопанства работенъ добитъкъ и разпредѣление на стопанствата споредъ количеството на сѫщия добитъкъ [crops PDF p.166-167; PDF p.38-39 show questionnaire XXXVI-XXXVII]
- **Printed Title (FR):** [crops show French stub: Etendue des exploitations d'après la superficie exploitée]
- **Source Volume / Pages:** NSI010001058 pp. p. 18; NSI010001058 pp. pp. 18, 146-147; NSI010001058 pp. p. 19; NSI010001058 pp. pp. 19, 148-149 (+ 28 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | [not on inspected crops; questionnaire mentions есеньта 1925 и пролѣтьта 1926 година] | [not on inspected crops] | Census year | — | — | 0 | `1926` |
| 2 | `okrug_id` | integer | `scale` | `structural_key` | [not on inspected crops] | [not on inspected crops] | Okrug identifier | — | — | 0 | `01`, `02`, `03` |
| 3 | `okrug_bg` | string | `nominal` | `structural_key` | [not on inspected crops; sample on p.120: IV. Окрѫгъ Вратца] | [sample on p.121: Département de Vratza] | Okrug name (Bulgarian) | — | — | 0 | `Бургазъ`, `Варна`, `Видинъ` |
| 4 | `okrug_en` | string | `nominal` | `structural_key` | [not on inspected crops; sample on p.120: IV. Окрѫгъ Вратца] | [sample on p.121: Département de Vratza] | Okrug name (English) | — | — | 0 | `Burgas`, `Varna`, `Vidin` |
| 5 | `settlement_type` | string | `nominal` | `structural_key` | Въ градоветѣ — / Въ селата — | Dans les villes | Settlement type (in towns / in villages / total) | — | — | 0 | `Urban`, `Rural`, `Total` |
| 6 | `farms_total` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; actual source table on printed pp. 18-19] | [not on inspected crops] | Total agricultural holdings | — | — | 0 | `13103`, `52334`, `65437` |
| 7 | `exploited_area_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; Table 5 stub shows: стопанисваната площь / декари] | [Table 5 stub: superficie exploitée] | Exploited area, decares | — | — | 0 | `382318.8`, `4374894.3`, `4757213.1` |
| 8 | `farms_own_only` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with own land only | — | — | 0 | `11546`, `40486`, `52032` |
| 9 | `own_only_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Area of holdings with own land only, decares | — | — | 0 | `253236.9`, `3429529.4`, `3682766.3` |
| 10 | `farms_own_ge50pct` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with 50% or more own land | — | — | 0 | `574`, `7289`, `7863` |
| 11 | `own_ge50pct_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own area of holdings with 50% or more own land, decares | — | — | 0 | `33507.8`, `567260.9`, `600768.7` |
| 12 | `farms_own_lt50pct` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with less than 50% own land | — | — | 0 | `379`, `2213`, `2592` |
| 13 | `own_lt50pct_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own area of holdings with less than 50% own land, decares | — | — | 0 | `12098.1`, `39946.3`, `52044.4` |
| 14 | `farms_rented_only` | integer | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Holdings with rented land only | — | — | 0 | `604`, `2346`, `2950` |
| 15 | `rented_only_area_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Area of holdings with rented land only, decares | — | — | 0 | `16055.1`, `93948.4`, `110003.5` |
| 16 | `rented_by_ge50pct_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Rented area of holdings with 50% or more own land, decares | — | — | 0 | `12119.1`, `131295.4`, `143414.5` |
| 17 | `rented_by_lt50pct_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Rented area of holdings with less than 50% own land, decares | — | — | 0 | `55301.8`, `112913.9`, `168215.7` |
| 18 | `rented_land_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Total rented land, decares | — | — | 0 | `83476.0`, `338157.7`, `421633.7` |
| 19 | `own_land_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Total own land, decares | — | — | 0 | `298842.8`, `4036736.6`, `4335579.4` |
| 20 | `own_acquired_inheritance_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own land acquired by inheritance, decares | — | — | 0 | `137498.1`, `3187598.0`, `3325096.1` |
| 21 | `own_acquired_purchase_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own land acquired by purchase, decares | — | — | 0 | `123627.4`, `680355.0`, `803982.4` |
| 22 | `own_acquired_other_decares` | numeric | `scale` | `printed_primary` | [not on inspected crops; printed pp. 18-19] | [not on inspected crops] | Own land acquired by other means, decares | — | — | 0 | `37717.3`, `168783.6`, `206500.9` |
| 23 | `cultivated_area_decares` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; printed pp. 146-147] | [not on inspected crops] | Cultivated area, decares | — | — | 32 | `4444956.5`, `1595978.8`, `2398853.8` |
| 24 | `mach_wooden_ards` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Wooden ards (ralo), number | — | — | 32 | `48860`, `18464`, `3843` |
| 25 | `mach_wooden_plows_trupitsi` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Wooden plows (trupitsi), number | — | — | 32 | `5166`, `3872`, `4383` |
| 26 | `mach_iron_plows` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Iron plows, number | — | — | 32 | `19669`, `12650`, `23672` |
| 27 | `mach_tractors` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147; questionnaire XXXVII lists 'Трактори'] | [not on inspected crops] | Tractors, number | — | — | 32 | `178`, `42`, `115` |
| 28 | `mach_cultivators` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Cultivators, number | — | — | 32 | `150`, `56`, `4627` |
| 29 | `mach_harrows` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Harrows, number | — | — | 32 | `1087`, `1813`, `6087` |
| 30 | `mach_rollers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Rollers, number | — | — | 32 | `122`, `381`, `142` |
| 31 | `mach_seeders` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Seeders, number | — | — | 32 | `34`, `44`, `246` |
| 32 | `mach_mowers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Mowers, number | — | — | 32 | `128`, `14`, `189` |
| 33 | `mach_hay_rakes` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Hay rakes, number | — | — | 32 | `55`, `11`, `21` |
| 34 | `mach_harvesters` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Harvesters, number | — | — | 32 | `881`, `383`, `1773` |
| 35 | `mach_threshers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Threshers, number | — | — | 32 | `381`, `172`, `447` |
| 36 | `mach_threshing_sledges_dikani` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Threshing sledges (dikani), number | — | — | 32 | `51793`, `10771`, `11` |
| 37 | `mach_winnowers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Winnowers, number | — | — | 32 | `9809`, `1947`, `657` |
| 38 | `mach_trieurs` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Trieurs (grain cleaners), number | — | — | 32 | `789`, `310`, `961` |
| 39 | `mach_corn_shellers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Corn shellers, number | — | — | 32 | `1158`, `645`, `5201` |
| 40 | `mach_cream_separators` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Cream separators, number | — | — | 32 | `125`, `33`, `356` |
| 41 | `mach_sprayers` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Sprayers, number | — | — | 32 | `5405`, `1716`, `8448` |
| 42 | `mach_other` | integer | `scale` | `printed_primary` | [not on inspected crops; Tabl. 6 on printed pp. 146-147] | [not on inspected crops] | Other agricultural machinery, number | — | — | 32 | `87`, `14`, `54` |
| 43 | `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | NSI digital archive identifier | — | — | 0 | `NSI010001058` |
| 44 | `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | [non imprimé — métadonnée de provenance] | Source page numbers | — | — | 0 | `p. 18`, `pp. 18, 146-147`, `p. 19` |
| 45 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | [non imprimé — note du conservateur] | Curator source note | — | — | 47 | `[QUIRK] Tabl. 6 Sofia Okrug ...` |
