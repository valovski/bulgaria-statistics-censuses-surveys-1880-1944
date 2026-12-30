# Per-Table Codebook: `census_01_okruzi_1888_1900_comparative.csv`

- **Primary CSV:** [`datasets/03_regions/tables/census_01_okruzi_1888_1900_comparative.csv`](../../03_regions/tables/census_01_okruzi_1888_1900_comparative.csv) (`36` rows × `33` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** Таблица I — Б. Домакинства и население по полъ.
- **Printed Title (FR):** Tableau I — B. Ménages et population par sexe.
- **Source Volume / Pages:** NSI010000284 pp. pp. 5-15, 304-314, 488-498
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | годинитѣ на прѣброяванията (1887, 1892, 1900) | années des recensements (1887, 1892, 1900) | Population census year | — | — | 0 | `1887`, `1892`, `1900` |
| 2 | `okrug_bg` | string | `nominal` | `structural_key` | III. Окрѫгъ Видинъ / VII. Окрѫгъ Плѣвенъ | I. Département de Bourgas / XI. Département de Tirnovo | Department (okrug) name in Bulgarian | — | — | 0 | `Бургас`, `Варна`, `Видин` |
| 3 | `okrug_en` | string | `nominal` | `structural_key` | Окрѫгъ | Département | Department (okrug) name in English | — | — | 0 | `Burgas`, `Varna`, `Vidin` |
| 4 | `area_km2` | numeric | `scale` | `printed_primary` | Гѫстота на населението -> Пространство въ □ километра | Densité de la population -> Etendue en kilomètres □ | Area in square kilometers (km2) | — | — | 0 | `11856.2`, `9031.0`, `4405.0` |
| 5 | `pop_urban_male` | integer | `scale` | `printed_primary` | Население -> Брой на жителитѣ -> мѫже (Градско) | Population -> Nombre des habitants -> hommes (Urbaine) | Urban population: number of inhabitants, males | — | — | 0 | `34613`, `40337`, `44095` |
| 6 | `pop_urban_female` | integer | `scale` | `printed_primary` | Население -> Брой на жителитѣ -> жени (Градско) | Population -> Nombre des habitants -> femmes (Urbaine) | Urban population: number of inhabitants, females | — | — | 0 | `34504`, `37719`, `41129` |
| 7 | `pop_urban_total` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> всичко (Градско) | Population -> Nombre des habitants -> total (Urbaine) | Urban population: number of inhabitants, total | — | — | 0 | `69117`, `78056`, `85224` |
| 8 | `pop_rural_male` | integer | `scale` | `curator_derived` | Въ селата съ повече отъ 2000 жители + Въ селата съ по-малко отъ 2000 жители -> мѫже | Dans les villages ayant plus de 2000 habitants + moins de 2000 habitants -> hommes | Rural population: number of inhabitants in villages (>2000 + <2000), males | **D1:** pop_villages_over2000_male + pop_villages_under2000_male | — | 0 | `99446`, `102896`, `116327` |
| 9 | `pop_rural_female` | integer | `scale` | `curator_derived` | Въ селата съ повече отъ 2000 жители + Въ селата съ по-малко отъ 2000 жители -> жени | Dans les villages ayant plus de 2000 habitants + moins de 2000 habitants -> femmes | Rural population: number of inhabitants in villages (>2000 + <2000), females | **D1:** pop_villages_over2000_female + pop_villages_under2000_female | — | 0 | `96007`, `98392`, `110912` |
| 10 | `pop_rural_total` | integer | `scale` | `curator_derived` | Въ селата съ повече отъ 2000 жители + Въ селата съ по-малко отъ 2000 жители -> всичко | Dans les villages ayant plus de 2000 habitants + moins de 2000 habitants -> total | Rural population: number of inhabitants in villages (>2000 + <2000), total | **D1:** pop_villages_over2000_total + pop_villages_under2000_total | — | 0 | `195453`, `201288`, `227239` |
| 11 | `pop_male` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> мѫже | Population -> Nombre des habitants -> hommes | Total department population: number of inhabitants, males | — | — | 0 | `134059`, `143233`, `160422` |
| 12 | `pop_female` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> жени | Population -> Nombre des habitants -> femmes | Total department population: number of inhabitants, females | — | — | 0 | `130511`, `136111`, `152041` |
| 13 | `pop_total` | integer | `scale` | `printed_agg_rate` | Население -> Брой на жителитѣ -> всичко | Population -> Nombre des habitants -> total | Total department population: number of inhabitants, total | — | — | 0 | `264570`, `279344`, `312463` |
| 14 | `pop_density_per_km2` | numeric | `scale` | `curator_derived` | Гѫстота на населението -> На 1 □ килом. се падатъ жители | Densité de la population -> A 1 kilom. carré viennent habitants | Population density: inhabitants per 1 square kilometer | **D2:** Rule 4 ratio: pop_total / area_km2 rounded to 3 decimals across all 36 rows (NSI010000284 pp. 5-15 col. 24 prints rounded integer densities only) | — | 0 | `22.31`, `23.56`, `26.35` |
| 15 | `orthodox_male` | integer | `scale` | `printed_primary` | Православни  /  Мѫже | Gr.-Orthodoxes  /  Hommes | Eastern Orthodox population, males | — | — | 0 | `104886`, `118142`, `134656` |
| 16 | `orthodox_female` | integer | `scale` | `printed_primary` | Православни  /  Жени | Gr.-Orthodoxes  /  Femmes | Eastern Orthodox population, females | — | — | 0 | `102924`, `112430`, `128014` |
| 17 | `mohammedan_male` | integer | `scale` | `printed_primary` | Мохамедани  /  Мѫже | Mahométans  /  Hommes | Mohammedan population, males | — | — | 0 | `27519`, `23010`, `22802` |
| 18 | `mohammedan_female` | integer | `scale` | `printed_primary` | Мохамедани  /  Жени | Mahométans  /  Femmes | Mohammedan population, females | — | — | 0 | `26027`, `21644`, `21601` |
| 19 | `israelite_male` | integer | `scale` | `printed_primary` | Израилтяни  /  Мѫже | Israélites  /  Hommes | Israelite population, males | — | — | 0 | `1012`, `1338`, `1524` |
| 20 | `israelite_female` | integer | `scale` | `printed_primary` | Израилтяни  /  Жени | Israélites  /  Femmes | Israelite population, females | — | — | 0 | `1033`, `1418`, `1609` |
| 21 | `catholic_male` | integer | `scale` | `printed_primary` | Католици  /  Мѫже | Catholiques  /  Hommes | Catholic population, males | — | — | 0 | `213`, `202`, `294` |
| 22 | `catholic_female` | integer | `scale` | `printed_primary` | Католици  /  Жени | Catholiques  /  Femmes | Catholic population, females | — | — | 0 | `184`, `173`, `255` |
| 23 | `protestant_male` | integer | `scale` | `printed_primary` | Протестанти  /  Мѫже | Protestants  /  Hommes | Protestant population, males | — | — | 0 | `80`, `60`, `143` |
| 24 | `protestant_female` | integer | `scale` | `printed_primary` | Протестанти  /  Жени | Protestants  /  Femmes | Protestant population, females | — | — | 0 | `71`, `55`, `114` |
| 25 | `other_religion_male` | integer | `scale` | `curator_derived` | Армено-Григорянци  /  Мѫже + Други  /  Мѫже + Непоказани  /  Мѫже | Arm.-Grégoriens  /  Hommes + Autres  /  Hommes + Inconnus  /  Hommes | Armenian-Gregorians, other religions, and unknown religion: males (derived sum) | **D1:** Printed Армено-Григорянци (Мѫже) + Други (Мѫже) + Непоказани (Мѫже) summed from NSI010000284 | — | 0 | `349`, `481`, `1003` |
| 26 | `other_religion_female` | integer | `scale` | `curator_derived` | Армено-Григорянци  /  Жени + Други  /  Жени + Непоказани  /  Жени | Arm.-Grégoriens  /  Femmes + Autres  /  Femmes + Inconnus  /  Femmes | Armenian-Gregorians, other religions, and unknown religion: females (derived sum) | **D1:** Printed Армено-Григорянци (Жени) + Други (Жени) + Непоказани (Жени) summed from NSI010000284 | — | 0 | `272`, `391`, `448` |
| 27 | `literate_male` | integer | `scale` | `printed_primary` | Грамотни  /  Мѫже | Lettrés  /  Hommes | Literate population, males | — | Table title/subtitle on p. 488: „Грамотность (съ дѣцата отъ 0—6 години) — Instruction (y compris les enfants jusqu'à l'âge de 6 ans)“. | 0 | `26015`, `36814`, `59229` |
| 28 | `literate_female` | integer | `scale` | `printed_primary` | Грамотни  /  Жени | Lettrés  /  Femmes | Literate population, females | — | Table title/subtitle on p. 488: „Грамотность (съ дѣцата отъ 0—6 години) — Instruction (y compris les enfants jusqu'à l'âge de 6 ans)“. | 0 | `7625`, `11557`, `20380` |
| 29 | `illiterate_male` | integer | `scale` | `printed_primary` | Неграмотни  /  Мѫже | Illettrés  /  Hommes | Illiterate population, males | — | Table title/subtitle on p. 488: „Грамотность (съ дѣцата отъ 0—6 години) — Instruction (y compris les enfants jusqu'à l'âge de 6 ans)“. | 0 | `108044`, `106419`, `101193` |
| 30 | `illiterate_female` | integer | `scale` | `printed_primary` | Неграмотни  /  Жени | Illettrés  /  Femmes | Illiterate population, females | — | Table title/subtitle on p. 488: „Грамотность (съ дѣцата отъ 0—6 години) — Instruction (y compris les enfants jusqu'à l'âge de 6 ans)“. | 0 | `122886`, `124554`, `131661` |
| 31 | `literacy_rate_all_pct` | numeric | `scale` | `printed_agg_rate` | На 100 жители  /  Грамотни  /  Всичко | Sur 100 habitants  /  Lettrés  /  Total | Literate share of total population (%) | — | Table title/subtitle on p. 488: „Грамотность (съ дѣцата отъ 0—6 години) — Instruction (y compris les enfants jusqu'à l'âge de 6 ans)“. | 0 | `12.71`, `17.32`, `25.48` |
| 32 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | Source NSI volume identifier | — | — | 0 | `NSI010000284` |
| 33 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page ranges | — | — | 0 | `pp. 5-15, 304-314, 488-498` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`pop_rural_male` (`D1`):** pop_villages_over2000_male + pop_villages_under2000_male
- **`pop_rural_female` (`D1`):** pop_villages_over2000_female + pop_villages_under2000_female
- **`pop_rural_total` (`D1`):** pop_villages_over2000_total + pop_villages_under2000_total
- **`pop_density_per_km2` (`D2`):** Rule 4 ratio: pop_total / area_km2 rounded to 3 decimals across all 36 rows (NSI010000284 pp. 5-15 col. 24 prints rounded integer densities only)
- **`other_religion_male` (`D1`):** Printed Армено-Григорянци (Мѫже) + Други (Мѫже) + Непоказани (Мѫже) summed from NSI010000284
- **`other_religion_female` (`D1`):** Printed Армено-Григорянци (Жени) + Други (Жени) + Непоказани (Жени) summed from NSI010000284
