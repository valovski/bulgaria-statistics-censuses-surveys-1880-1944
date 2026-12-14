# Codebook & Variable Dictionary (`bulgaria-statistics-monographs-1880-1944`)

> **Documentation Status Note:** Per-table variable schemas and notes in this codebook were generated programmatically and drafted with LLM assistance (December 2026). All numeric data have passed `3,207` deterministic checks in `verify_all.py` (`0` errors); prose annotations are undergoing final manual historical verification by the curator ahead of data paper submission.

## 1. Missingness & Zero-Value Convention

| Original NSI Print | Meaning | CSV | Excel `.xlsx` | SPSS `.sav` | R / Python |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `—` (dash) | True zero (`0`) | `0` | `0` | `0` | `0` |
| `.`, `...`, blank, uncollected | Not available / not tabulated | `""` (empty) | True blank (`None`) | `SYSMIS` (row kept intact) | `NA` / `NaN` |

## 2. Catalog of Confirmed Original NSI Source Quirks (`[QUIRK]`)

All 15 discrepancies below were visually re-verified on `400–600 DPI` crops of the original NSI Digital Library scans and preserved diplomatically rather than silently altered:

| Table | Year / Scope | Source | Documented Original Printing Quirk |
| :--- | :--- | :--- | :--- |
| L01.2 `demography_02_emigration_religion_dest_1893_1902.csv` | 1899 | `NSI010000247` pp. IV–V | Printed female emigrants (`3,541`) and total (`7,572`) are `-100` below both the religion sum (`7,672`) and female destination sum (`3,641`). |
| L01.3 `economy_01_trade_partners_1886_1905.csv` | 1887–1895 (7 yrs) | `NSI010000269` | Bilateral export partner cells differ from printed national export totals (`45M–91M` leva) by `±1..30` leva (`1887: +10`, `1888: +2`, `1889: -9`, `1890: +30`, `1892: -10`, `1893: -1`, `1895: +4`). |
| L01.4 `economy_02_industry_output_1939_1944.csv` | 1939 | `NSI010001531` p. 3 | Manufacturing sales are literally printed as `20,625,098` thousand leva (`+10,000,000` leading-digit typo vs expected `10,625,098`). |
| L01.5 `health_01_urban_causes_of_death_1927_1944.csv` | 1934 | `NSI010001147` | Male cause-of-death cells sum to `8,906` vs printed Male total `8,916` (`-10`, making total cause sum `16,743` vs printed `16,753`). |
| L02.8 `economy_05_cooperatives_1890_1942.csv` | 1941 Rural | `NSI010001497` p. 11 | Printed `1926–1930` rural founded total is `595` vs exact sum of the 6 sectors `596` (`Urban 329 + Rural 596 = 925`, matching printed Ensemble `925`). |
| L02.11 `justice_01_convicted_comparative_1910_1929.csv` | 1921 Male Panel E | `NSI010001053` p. 54 | Printed penalty cells sum to `11,017` vs printed total `11,047` (`-30` original addition typo). |
| L03.3 `economy_01_farms_machinery_16_okruzi_1926.csv` | 1926 Sofia & Kingdom | `NSI010001058` pp. 13, 169 | (a) Sofia Okrug Tabl. 6 printed Total threshers `65` vs Urban `9` + Rural `57` = `66` (16-Okrug sum = `3,096` vs Kingdom `3,097`); (b) 16-Okrug winnowers sum = `145,855`, matching printed Kingdom Total `145,855` verbatim (vs Urban `2,673` + Rural `143,183` = `145,856`). |
| L03.4 `education_01_ottoman_macedonia_thrace_1893_1896.csv` | 1895–1896 | `NSI010000145` pp. 64–67, 84–85 | (a) p. 66 printed Salonica Vilayet Primary total (`124` schools, `6,381` pupils) erroneously omitted Salonica Sandjak (`133` schools, `7,214` pupils) — reconstructed from all 3 printed Sandjaks (`257` schools, `13,595` pupils, matching archival pencil correction); (b) p. 84 Secondary recap transposed row labels for Skopje and Salonica Vilayets (restored to verified unit-table Vilayets); minor addition typos on Bitola Primary F (`-100`), Constantinople examined M (`-1`), Adrianople Secondary total (`340` vs `239+71`), and Salonica mixed schools (`3` vs `13`). |
| L03.6 `politics_01_elections_okrug_votes_1914_1923.csv` | XVIII (1919) | `NSI010000744` pp. 50–53 | Okrug tables sum to `180` primary + `56` supplementary = `236` seats (Broad Socialists `28+10=38`), whereas p. 53 Recap misprinted `27+11=38` (`179+57=236`). |

## 3. Complete Variable Inventory (All 27 Canonical CSVs)

### `datasets/01_national_time_series/tables/demography_01_orthodox_divorces_1886_1900.csv` (`15` rows × `18` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1886`, `1887`, `1888` |
| `divorces_urban` | integer | 0 | `125`, `105`, `119` |
| `divorces_rural` | integer | 0 | `136`, `99`, `115` |
| `divorces_total` | integer | 0 | `261`, `204`, `234` |
| `prior_bachelor_maiden` | integer | 0 | `226`, `170`, `194` |
| `prior_bachelor_widow` | integer | 0 | `6`, `4`, `10` |
| `prior_widower_maiden` | integer | 0 | `7`, `10`, `6` |
| `prior_widower_widow` | integer | 0 | `22`, `20`, `24` |
| `children_0` | integer | 0 | `111`, `63`, `104` |
| `children_1` | integer | 0 | `54`, `36`, `45` |
| `children_2` | integer | 0 | `24`, `18`, `32` |
| `children_3` | integer | 0 | `0`, `8`, `10` |
| `children_4` | integer | 0 | `2`, `4`, `12` |
| `children_5` | integer | 0 | `1`, `3`, `0` |
| `children_over5` | integer | 0 | `1`, `0`, `3` |
| `children_unknown` | integer | 0 | `68`, `74`, `57` |
| `source_note` | string | 0 | `Orthodox Bulgarian population only (diocesan ` |
| `source_ref` | string | 0 | `NSI010000270_pIV_pdf004` |

### `datasets/01_national_time_series/tables/demography_02_emigration_religion_dest_1893_1902.csv` (`10` rows × `23` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1893`, `1894`, `1895` |
| `families_n` | integer | 0 | `2509`, `1925`, `1195` |
| `emigrants_male` | integer | 0 | `5861`, `4487`, `2586` |
| `emigrants_female` | integer | 0 | `5758`, `4445`, `2658` |
| `emigrants_total` | integer | 0 | `11619`, `8932`, `5244` |
| `rel_orthodox` | integer | 0 | `191`, `145`, `185` |
| `rel_muslim` | integer | 0 | `11412`, `8747`, `5006` |
| `rel_jewish` | integer | 0 | `1`, `30`, `24` |
| `rel_armenian_gregorian` | integer | 0 | `0`, `2`, `9` |
| `rel_catholic` | integer | 0 | `6`, `8`, `29` |
| `rel_protestant` | integer | 0 | `9`, `0`, `3` |
| `dest_turkey_male` | integer | 0 | `5771`, `4422`, `2492` |
| `dest_turkey_female` | integer | 0 | `5689`, `4415`, `2603` |
| `dest_serbia_male` | integer | 0 | `59`, `18`, `46` |
| `dest_serbia_female` | integer | 0 | `47`, `17`, `23` |
| `dest_romania_male` | integer | 0 | `23`, `18`, `65` |
| `dest_romania_female` | integer | 0 | `16`, `13`, `24` |
| `dest_austria_hungary_male` | integer | 0 | `6`, `13`, `17` |
| `dest_austria_hungary_female` | integer | 0 | `4`, `0`, `3` |
| `dest_other_male` | integer | 0 | `2`, `18`, `12` |
| `dest_other_female` | integer | 0 | `2`, `0`, `5` |
| `source_note` | string | 9 | `Original 1905 print quirk on p.IV: 1899 femal` |
| `source_ref` | string | 0 | `NSI010000247_pIV-V_pdf004-005` |

### `datasets/01_national_time_series/tables/economy_01_trade_partners_1886_1905.csv` (`20` rows × `45` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1886`, `1887`, `1888` |
| `imports_total_leva` | integer | 0 | `64285209`, `64742481`, `66362431` |
| `exports_total_leva` | integer | 0 | `50404314`, `45747247`, `64198634` |
| `trade_balance_leva` | integer | 0 | `-13880895`, `-18995234`, `-2163797` |
| `imports_austria_hungary_leva` | integer | 0 | `17055785`, `15276658`, `18186754` |
| `imports_uk_leva` | integer | 0 | `18290539`, `21923776`, `19519326` |
| `imports_germany_leva` | integer | 0 | `2116839`, `2940161`, `4390403` |
| `imports_turkey_leva` | integer | 0 | `11219829`, `9586611`, `9871138` |
| `imports_france_leva` | integer | 0 | `3783783`, `4140080`, `3891592` |
| `imports_italy_leva` | integer | 0 | `1371316`, `1115763`, `1017334` |
| `imports_russia_leva` | integer | 0 | `3596169`, `3277412`, `3008139` |
| `imports_romania_leva` | integer | 0 | `3279638`, `2924753`, `2204042` |
| `imports_belgium_leva` | integer | 0 | `638125`, `1061580`, `1333776` |
| `imports_serbia_leva` | integer | 0 | `844853`, `793602`, `1484331` |
| `imports_switzerland_leva` | integer | 0 | `758243`, `908655`, `1001728` |
| `imports_greece_leva` | integer | 0 | `479592`, `356957`, `285589` |
| `imports_usa_leva` | integer | 0 | `528141`, `421247`, `144668` |
| `imports_netherlands_leva` | integer | 0 | `12785`, `15226`, `23611` |
| `imports_sweden_norway_leva` | integer | 0 | `0`, `32637`, `117752` |
| `imports_spain_leva` | integer | 15 | `19359`, `124801`, `166622` |
| `imports_egypt_leva` | integer | 15 | `28865`, `49319`, `42531` |
| `imports_crete_leva` | integer | 15 | `28458`, `14739`, `48224` |
| `imports_other_countries_leva` | integer | 0 | `309572`, `0`, `56` |
| `exports_austria_hungary_leva` | integer | 0 | `2452085`, `3618766`, `2628669` |
| `exports_uk_leva` | integer | 0 | `4636018`, `5802411`, `10275628` |
| `exports_germany_leva` | integer | 0 | `89902`, `299399`, `265012` |
| `exports_turkey_leva` | integer | 0 | `29235085`, `24860563`, `27747688` |
| `exports_france_leva` | integer | 0 | `9623445`, `6456087`, `13883006` |
| `exports_italy_leva` | integer | 0 | `1496696`, `857603`, `1020599` |
| `exports_russia_leva` | integer | 0 | `266405`, `118106`, `31260` |
| `exports_romania_leva` | integer | 0 | `1290371`, `607580`, `2375976` |
| `exports_belgium_leva` | integer | 0 | `0`, `386115`, `622965` |
| `exports_serbia_leva` | integer | 0 | `261800`, `272482`, `267633` |
| `exports_switzerland_leva` | integer | 0 | `0`, `25`, `1377` |
| `exports_greece_leva` | integer | 0 | `575129`, `362005`, `755974` |
| `exports_usa_leva` | integer | 0 | `0`, `6700`, `7722` |
| `exports_netherlands_leva` | integer | 0 | `0`, `396420`, `292528` |
| `exports_sweden_norway_leva` | integer | 14 | `0`, `322` |
| `exports_spain_leva` | integer | 14 | `0`, `824783`, `777` |
| `exports_egypt_leva` | integer | 14 | `0`, `57338`, `247413` |
| `exports_crete_leva` | integer | 14 | `0`, `9774`, `3722` |
| `exports_other_countries_leva` | integer | 10 | `4836573`, `2911877`, `818528` |
| `exports_indeterminate_leva` | integer | 4 | `477378`, `2106115`, `4316149` |
| `source_volume` | string | 0 | `NSI010000269_pp10-15`, `NSI010000411_pp10-15` |
| `source_note` | string | 0 | `Gold leva (1 lev = 1 French franc); Spain/Egy`, `Gold leva; Imports Spain/Egypt/Crete braced i`, `Gold leva; Imports Spain/Egypt/Crete braced i` |

### `datasets/01_national_time_series/tables/economy_02_industry_output_1939_1944.csv` (`6` rows × `48` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1939`, `1940`, `1941` |
| `mining_estab_total` | integer | 0 | `58`, `63`, `73` |
| `mining_estab_reporting` | integer | 0 | `58`, `63`, `72` |
| `mining_employed_total` | integer | 0 | `11355`, `13621`, `16373` |
| `mining_employed_paid` | integer | 0 | `11331`, `13602`, `16349` |
| `mining_workers_n` | integer | 0 | `10268`, `12494`, `15072` |
| `mining_workdays` | integer | 0 | `2985168`, `3705565`, `4499342` |
| `mining_payroll_total_1000_lv` | integer | 0 | `306906`, `394572`, `546695` |
| `mining_payroll_workers_1000_lv` | integer | 0 | `249816`, `334058`, `466688` |
| `mining_hp_primary` | integer | 0 | `2391`, `2498`, `4586` |
| `mining_hp_electric` | integer | 0 | `13605`, `15963`, `19905` |
| `mining_materials_1000_lv` | integer | 0 | `45222`, `51389`, `61048` |
| `mining_fuel_1000_lv` | integer | 0 | `15263`, `20384`, `38909` |
| `mining_elec_bought_1000_lv` | integer | 0 | `14081`, `18997`, `25360` |
| `mining_output_1000_lv` | integer | 0 | `734099`, `955875`, `1218372` |
| `mining_sales_1000_lv` | integer | 0 | `713722`, `936600`, `1126300` |
| `manuf_estab_total` | integer | 0 | `3297`, `3462`, `3799` |
| `manuf_estab_reporting` | integer | 0 | `3282`, `3436`, `3795` |
| `manuf_employed_total` | integer | 0 | `92686`, `93954`, `100246` |
| `manuf_employed_paid` | integer | 0 | `89742`, `90819`, `96858` |
| `manuf_workers_n` | integer | 0 | `82858`, `83631`, `89219` |
| `manuf_workdays` | integer | 0 | `21912742`, `22220908`, `23626726` |
| `manuf_payroll_total_1000_lv` | integer | 0 | `1459391`, `1640345`, `2073674` |
| `manuf_payroll_workers_1000_lv` | integer | 0 | `1147562`, `1296814`, `1652825` |
| `manuf_hp_primary` | integer | 0 | `244916`, `251830`, `259821` |
| `manuf_hp_electric` | integer | 0 | `119036`, `127654`, `139413` |
| `manuf_materials_1000_lv` | integer | 0 | `7335453`, `8953103`, `11802995` |
| `manuf_fuel_1000_lv` | integer | 0 | `356945`, `432583`, `551373` |
| `manuf_elec_bought_1000_lv` | integer | 0 | `196015`, `222172`, `247584` |
| `manuf_output_1000_lv` | integer | 0 | `11932975`, `14565332`, `18458444` |
| `manuf_sales_1000_lv` | integer | 0 | `20625098`, `13653463`, `18448718` |
| `total_estab_calc` | integer | 0 | `3355`, `3525`, `3872` |
| `total_estab_reporting_calc` | integer | 0 | `3340`, `3499`, `3867` |
| `total_employed_calc` | integer | 0 | `104041`, `107575`, `116619` |
| `total_employed_paid_calc` | integer | 0 | `101073`, `104421`, `113207` |
| `total_workers_calc` | integer | 0 | `93126`, `96125`, `104291` |
| `total_workdays_calc` | integer | 0 | `24897910`, `25926473`, `28126068` |
| `total_payroll_1000_lv_calc` | integer | 0 | `1766297`, `2034917`, `2620369` |
| `total_payroll_workers_1000_lv_calc` | integer | 0 | `1397378`, `1630872`, `2119513` |
| `total_hp_primary_calc` | integer | 0 | `247307`, `254328`, `264407` |
| `total_hp_electric_calc` | integer | 0 | `132641`, `143617`, `159318` |
| `total_materials_1000_lv_calc` | integer | 0 | `7380675`, `9004492`, `11864043` |
| `total_fuel_1000_lv_calc` | integer | 0 | `372208`, `452967`, `590282` |
| `total_elec_bought_1000_lv_calc` | integer | 0 | `210096`, `241169`, `272944` |
| `total_output_1000_lv_calc` | integer | 0 | `12667074`, `15521207`, `19676816` |
| `total_sales_1000_lv_calc` | integer | 0 | `21338820`, `14590063`, `19575018` |
| `source_note` | string | 3 | `Revised final 1939 figures superseding prelim`, `From 1941 onward, includes Southern Dobrudzha`, `1944 sales include special excise/municipal t` |
| `source_ref` | string | 0 | `NSI010001531_p2-5_pdf014-017` |

### `datasets/01_national_time_series/tables/health_01_urban_causes_of_death_1927_1944.csv` (`18` rows × `48` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1927`, `1928`, `1929` |
| `icd_revision` | string | 0 | `ICD-3 (1920)`, `ICD-4 (1929)`, `ICD-5 (1938)` |
| `cities_covered` | integer | 0 | `80`, `97`, `104` |
| `deaths_total` | integer | 0 | `19094`, `18373`, `18865` |
| `deaths_male` | integer | 0 | `9938`, `9733`, `9909` |
| `deaths_female` | integer | 0 | `9156`, `8640`, `8956` |
| `deaths_typhoid_paratyphoid` | integer | 0 | `117`, `83`, `116` |
| `deaths_typhus_exanthematic` | integer | 0 | `16`, `11`, `6` |
| `deaths_malaria` | integer | 0 | `100`, `159`, `200` |
| `deaths_measles` | integer | 0 | `47`, `86`, `15` |
| `deaths_scarlet_fever` | integer | 0 | `110`, `31`, `15` |
| `deaths_whooping_cough` | integer | 0 | `103`, `164`, `131` |
| `deaths_diphtheria` | integer | 0 | `101`, `51`, `84` |
| `deaths_influenza` | integer | 0 | `1268`, `462`, `210` |
| `deaths_other_infectious_parasitic` | integer | 0 | `108`, `100`, `86` |
| `deaths_tb_respiratory` | integer | 0 | `2737`, `2674`, `2589` |
| `deaths_tb_other` | integer | 0 | `730`, `742`, `670` |
| `deaths_cancer_malignant` | integer | 0 | `710`, `665`, `755` |
| `deaths_stroke_cerebral` | integer | 0 | `883`, `999`, `1047` |
| `deaths_heart_diseases` | integer | 0 | `1564`, `1750`, `1933` |
| `deaths_bronchitis` | integer | 0 | `148`, `137`, `174` |
| `deaths_pneumonia` | integer | 0 | `1066`, `983`, `1049` |
| `deaths_other_respiratory` | integer | 0 | `1450`, `1665`, `1669` |
| `deaths_diarrhea_enteritis` | integer | 0 | `1682`, `1392`, `1427` |
| `deaths_appendicitis` | integer | 0 | `61`, `85`, `97` |
| `deaths_nephritis` | integer | 0 | `362`, `372`, `416` |
| `deaths_maternal_puerperal` | integer | 0 | `172`, `167`, `182` |
| `deaths_congenital_prematurity` | integer | 0 | `1064`, `1150`, `1160` |
| `deaths_senility` | integer | 0 | `1474`, `1390`, `1570` |
| `deaths_suicides` | integer | 0 | `182`, `205`, `183` |
| `deaths_violent_homicide_accidental` | integer | 0 | `453`, `532`, `565` |
| `deaths_other_defined_diseases` | integer | 0 | `1845`, `1833`, `2012` |
| `deaths_ill_defined_unspecified` | integer | 0 | `541`, `485`, `537` |
| `tb_respiratory_male` | integer | 0 | `1399`, `1391`, `1357` |
| `tb_respiratory_female` | integer | 0 | `1338`, `1283`, `1232` |
| `cancer_malignant_male` | integer | 0 | `354`, `330`, `370` |
| `cancer_malignant_female` | integer | 0 | `356`, `335`, `385` |
| `heart_diseases_male` | integer | 0 | `793`, `920`, `991` |
| `heart_diseases_female` | integer | 0 | `771`, `830`, `942` |
| `suicides_male` | integer | 0 | `129`, `161`, `140` |
| `suicides_female` | integer | 0 | `53`, `44`, `43` |
| `violent_homicide_accidental_male` | integer | 0 | `325`, `412`, `429` |
| `violent_homicide_accidental_female` | integer | 0 | `128`, `120`, `136` |
| `memo_syphilis` | integer | 4 | `22`, `38`, `32` |
| `memo_homicides` | integer | 4 | `125`, `168`, `162` |
| `memo_auto_accidents` | integer | 13 | `32`, `80`, `43` |
| `source_volume` | string | 0 | `NSI010000896_p125`, `NSI010000897_p127`, `NSI010000898_p127` |
| `source_note` | string | 0 | `80 towns; ICD-3 1920 abridged list (syphilis/`, `97 towns; ICD-4 1929 abridged list`, `97 towns; ICD-4 1929 abridged list; [QUIRK] V` |

### `datasets/01_national_time_series/tables/military_01_conscription_cohorts_1897_1911.csv` (`15` rows × `38` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1897`, `1898`, `1899` |
| `cohort_roman` | string | 0 | `XXI`, `XXII`, `XXIII` |
| `conscripts_presented_total` | integer | 0 | `46209`, `43968`, `52110` |
| `nat_bulgarians` | integer | 0 | `36104`, `34250`, `41742` |
| `nat_turks` | integer | 0 | `7198`, `6807`, `6602` |
| `nat_greeks` | integer | 0 | `655`, `805`, `1114` |
| `nat_jews` | integer | 0 | `417`, `391`, `394` |
| `nat_armenians` | integer | 0 | `96`, `90`, `97` |
| `nat_roma` | integer | 0 | `567`, `712`, `1142` |
| `nat_other_unknown` | integer | 0 | `1172`, `913`, `1019` |
| `bg_illiterate` | integer | 0 | `15729`, `13281`, `13495` |
| `bg_literate` | integer | 0 | `20343`, `20960`, `28173` |
| `turk_illiterate` | integer | 0 | `6843`, `6420`, `6185` |
| `turk_literate` | integer | 0 | `354`, `382`, `406` |
| `greek_illiterate` | integer | 0 | `294`, `377`, `561` |
| `greek_literate` | integer | 0 | `360`, `428`, `552` |
| `jew_illiterate` | integer | 0 | `72`, `34`, `43` |
| `jew_literate` | integer | 0 | `345`, `355`, `350` |
| `armenian_illiterate` | integer | 0 | `19`, `12`, `11` |
| `armenian_literate` | integer | 0 | `77`, `78`, `86` |
| `roma_illiterate` | integer | 0 | `544`, `686`, `1080` |
| `roma_literate` | integer | 0 | `23`, `26`, `62` |
| `other_illiterate` | integer | 0 | `830`, `604`, `696` |
| `other_literate` | integer | 0 | `342`, `309`, `319` |
| `literacy_unknown` | integer | 0 | `34`, `16`, `91` |
| `total_illiterate` | integer | 0 | `24331`, `21414`, `22071` |
| `total_literate` | integer | 0 | `21844`, `22538`, `29948` |
| `fit_regular` | integer | 0 | `18571`, `23751`, `21867` |
| `fit_with_dispensation` | integer | 0 | `4256`, `3981`, `3719` |
| `fit_total` | integer | 0 | `22827`, `27732`, `25586` |
| `deferred_next_year` | integer | 0 | `19574`, `11645`, `21933` |
| `exempt_permanent` | integer | 0 | `3765`, `4589`, `4590` |
| `result_unknown` | integer | 0 | `43`, `2`, `1` |
| `bg_literacy_pct_calc` | number | 0 | `56.4`, `61.21`, `67.61` |
| `total_literacy_pct_calc` | number | 0 | `47.31`, `51.28`, `57.57` |
| `fit_pct_calc` | number | 0 | `49.4`, `63.07`, `49.1` |
| `source_note` | string | 0 | `Exemption-buyout law (1902) for Muslim conscr` |
| `source_ref` | string | 0 | `NSI010000466_p2-3_pdf012-013` |

### `datasets/01_national_time_series/tables/politics_01_elections_national_parties_1908_1923.csv` (`168` rows × `15` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `election_year` | integer | 0 | `1908`, `1911`, `1914` |
| `election_date` | string | 0 | `1908-05-25`, `1911-06-05`, `1911-09-04` |
| `assembly` | string | 0 | `XIV Ordinary National Assembly`, `V Grand National Assembly`, `XV Ordinary National Assembly` |
| `candidacy_type` | string | 0 | `registered`, `unregistered_30plus` |
| `party_bg` | string | 0 | `Демократическа`, `Земеделчески съюз`, `Либерална` |
| `party_en` | string | 0 | `Democratic Party`, `Bulgarian Agrarian National Union (BZNS)`, `Liberal Party (Radoslavist)` |
| `candidates_elected` | integer | 0 | `166`, `23`, `5` |
| `candidates_supplementary` | integer | 104 | `114`, `112`, `29` |
| `candidates_not_elected` | integer | 0 | `41`, `30`, `43` |
| `candidates_total` | integer | 0 | `207`, `53`, `48` |
| `votes_with_mandates` | integer | 0 | `531901`, `70249`, `17927` |
| `votes_without_mandates` | integer | 0 | `54451`, `34730`, `28504` |
| `votes_total` | integer | 0 | `586352`, `104979`, `46431` |
| `source_volume` | string | 0 | `NSI010000337_pXIV`, `NSI010000440_pXV`, `NSI010000440_pXVI` |
| `source_note` | string | 0 | `Pre-PR / mixed candidacy system (supplementar`, `Proportional representation party lists` |

### `datasets/02_structural_crosstabs_surveys/tables/census_01_1934_religion_language_education.csv` (`621` rows × `14` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1934` |
| `panel` | string | 0 | `A_religion_x_language_national`, `B_literacy_x_language_settlement`, `C_literacy_x_language_oblast` |
| `scope` | string | 0 | `Kingdom Total`, `Urban`, `Rural` |
| `age_group` | string | 0 | `All ages`, `Age 10+` |
| `language_bg` | string | 0 | `Български`, `Полски`, `Руски` |
| `language_en` | string | 0 | `Bulgarian`, `Polish`, `Russian` |
| `attribute_domain` | string | 0 | `Religion`, `Literacy` |
| `attribute_bg` | string | 0 | `Източноправославно`, `Католическо`, `Протестантско` |
| `attribute_en` | string | 0 | `Eastern Orthodox`, `Catholic`, `Protestant` |
| `males` | integer | 0 | `2543938`, `20116`, `2445` |
| `females` | integer | 0 | `2528670`, `20563`, `2538` |
| `total` | integer | 0 | `5072608`, `40679`, `4983` |
| `source_nsi_id` | string | 0 | `NSI010000901` |
| `source_pages` | string | 0 | `pp. 22-23`, `pp. 46-47` |

### `datasets/02_structural_crosstabs_surveys/tables/census_02_active_pop_class_1910_1934.csv` (`181` rows × `13` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `panel` | string | 0 | `A_active_6_sectors_1910_1926`, `B_active_10_divisions_1920_1926`, `C_total_pop_9_domains_1934` |
| `year` | integer | 0 | `1910`, `1920`, `1926` |
| `activity_status` | string | 0 | `Active`, `Inactive_Dependent` |
| `sector_bg` | string | 0 | `Земеделие и селско стопанство, риболовство и `, `Индустрия, занаяти и транспорт (отдели II, II`, `Търговия (отдел V и гр. 484)` |
| `sector_en` | string | 0 | `Agriculture, livestock, fishing and hunting`, `Industry, crafts, mining and transport`, `Trade and commerce` |
| `social_position_code` | string | 0 | `ind`, `aid_sal`, `wrk` |
| `social_position_bg` | string | 0 | `Самостоятелни`, `Помощници и служащи`, `Работници` |
| `social_position_en` | string | 0 | `Independent / self-employed`, `Assisting family members and salaried employe`, `Wage workers` |
| `males` | integer | 0 | `465827`, `357031`, `106092` |
| `females` | integer | 0 | `9623`, `827300`, `54928` |
| `total` | integer | 0 | `475450`, `1184331`, `161020` |
| `source_nsi_id` | string | 0 | `NSI010000989`, `NSI010001322` |
| `source_pages` | string | 0 | `pp. 2-3`, `pp. 2-10` |

### `datasets/02_structural_crosstabs_surveys/tables/census_03_households_religion_marital_1934.csv` (`70` rows × `40` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1934` |
| `settlement_type` | string | 0 | `Urban`, `Rural` |
| `religion_bg` | string | 0 | `Източноправославни`, `Мохамедани`, `Израилтяни` |
| `religion_en` | string | 0 | `Eastern Orthodox`, `Muslim`, `Jewish` |
| `marital_status_bg` | string | 0 | `неженени`, `женени`, `овдовели` |
| `marital_status_en` | string | 0 | `Single`, `Married`, `Widowed` |
| `households_total` | integer | 0 | `52041`, `218870`, `40129` |
| `hh_size_1` | integer | 0 | `38773`, `9185`, `10021` |
| `hh_size_2` | integer | 0 | `7887`, `30351`, `9800` |
| `hh_size_3` | integer | 0 | `3058`, `48680`, `8467` |
| `hh_size_4` | integer | 0 | `1347`, `54677`, `5724` |
| `hh_size_5` | integer | 0 | `545`, `39691`, `3300` |
| `hh_size_6` | integer | 0 | `246`, `21146`, `1645` |
| `hh_size_7` | integer | 0 | `98`, `9064`, `700` |
| `hh_size_8` | integer | 0 | `42`, `3704`, `261` |
| `hh_size_9` | integer | 0 | `19`, `1406`, `114` |
| `hh_size_10` | integer | 0 | `14`, `587`, `49` |
| `hh_size_11` | integer | 0 | `4`, `176`, `22` |
| `hh_size_12` | integer | 0 | `1`, `88`, `9` |
| `hh_size_13` | integer | 0 | `2`, `36`, `7` |
| `hh_size_14` | integer | 0 | `0`, `27`, `2` |
| `hh_size_15` | integer | 0 | `0`, `20`, `3` |
| `hh_size_16` | integer | 0 | `0`, `8`, `1` |
| `hh_size_17` | integer | 0 | `1`, `11`, `0` |
| `hh_size_18` | integer | 0 | `2`, `7`, `0` |
| `hh_size_19` | integer | 0 | `0`, `3`, `1` |
| `hh_size_20` | integer | 0 | `0`, `1`, `131` |
| `hh_size_21` | integer | 0 | `0`, `62`, `12` |
| `hh_size_22` | integer | 0 | `0`, `1`, `46` |
| `hh_size_23` | integer | 0 | `0`, `38`, `7` |
| `hh_size_24` | integer | 0 | `0`, `1`, `23` |
| `hh_size_25` | integer | 0 | `0`, `13`, `2` |
| `hh_size_26` | integer | 0 | `0`, `9`, `1` |
| `hh_size_27` | integer | 0 | `0`, `1`, `9` |
| `hh_size_28` | integer | 0 | `0`, `3`, `1` |
| `hh_size_29` | integer | 0 | `0`, `2` |
| `hh_size_30` | integer | 0 | `0`, `4`, `2` |
| `hh_size_31_plus` | integer | 0 | `2`, `0`, `1` |
| `source_nsi_id` | string | 0 | `NSI010001323` |
| `source_pages` | string | 0 | `pp. 2-5` |

### `datasets/02_structural_crosstabs_surveys/tables/economy_01_industry_encouraged_1904.csv` (`10` rows × `35` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1904` |
| `industry_code` | string | 0 | `I`, `II`, `III` |
| `industry_bg` | string | 0 | `Минни индустрии`, `Метални индустрии`, `Керамически индустрии` |
| `industry_en` | string | 0 | `Mining industries`, `Metal industries`, `Ceramic industries (brick, tile, pottery)` |
| `establishments` | integer | 0 | `3`, `8`, `6` |
| `initial_capital_leva` | number | 0 | `66750.92`, `191641.84`, `1730237.16` |
| `placed_capital_1904_leva` | number | 0 | `1463399.68`, `399083.50`, `2490540.39` |
| `inventory_value_1904_leva` | number | 0 | `774077.52`, `369698.34`, `1926898.87` |
| `admin_tech_male` | integer | 0 | `72`, `28`, `37` |
| `admin_tech_female` | integer | 0 | `0`, `1`, `3` |
| `admin_tech_total` | integer | 0 | `72`, `28`, `37` |
| `workers_male` | integer | 0 | `1347`, `238`, `170` |
| `workers_female` | integer | 0 | `0`, `65`, `106` |
| `workers_total` | integer | 0 | `1347`, `238`, `170` |
| `personnel_total` | integer | 0 | `1419`, `266`, `207` |
| `establishments_with_motors` | integer | 0 | `2`, `6`, `5` |
| `motors_steam_stationary_n` | integer | 0 | `2`, `4`, `3` |
| `motors_steam_stationary_hp` | number | 0 | `70.0`, `22.0`, `142.0` |
| `motors_locomobiles_n` | integer | 0 | `0`, `1`, `7` |
| `motors_locomobiles_hp` | number | 0 | `0.0`, `3.0`, `64.0` |
| `motors_turbines_n` | integer | 0 | `0`, `9`, `7` |
| `motors_turbines_hp` | number | 0 | `0.0`, `321.0`, `182.0` |
| `motors_waterwheels_n` | integer | 0 | `0`, `11`, `4` |
| `motors_waterwheels_hp` | number | 0 | `0.0`, `29.0`, `65.0` |
| `motors_oil_benzine_n` | integer | 0 | `0`, `2`, `1` |
| `motors_oil_benzine_hp` | number | 0 | `0.0`, `16.0`, `3.0` |
| `motors_electric_n` | integer | 0 | `1`, `0`, `4` |
| `motors_electric_hp` | number | 0 | `1.25`, `2.0`, `0.0` |
| `motors_other_n` | integer | 0 | `0`, `1`, `4` |
| `motors_other_hp` | number | 0 | `0.0`, `12.0`, `7.0` |
| `motors_total_n` | integer | 0 | `3`, `8`, `11` |
| `motors_total_hp` | number | 0 | `71.25`, `43.0`, `218.0` |
| `annual_production_value_1904_leva` | number | 0 | `1367924.29`, `502287.19`, `440390.20` |
| `source_nsi_id` | string | 0 | `NSI010000255` |
| `source_pages` | string | 0 | `pp. 2-5, 10-13, 26-29, 42-45` |

### `datasets/02_structural_crosstabs_surveys/tables/economy_02_establishments_census_1926.csv` (`23` rows × `32` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1926` |
| `division_code` | string | 0 | `A`, `B`, `C` |
| `division_en` | string | 0 | `Non-agricultural horticulture, livestock, for`, `Mining, quarrying and saltworks`, `Industry and handicrafts` |
| `class_code` | string | 0 | `Div_A`, `Div_B`, `I` |
| `branch_bg` | string | 0 | `Неземеделско градинарство и животновъдство, д`, `Добиване минерални вещества (вкл. солници)`, `Текстилна индустрия` |
| `branch_en` | string | 0 | `Non-agricultural horticulture, livestock, for`, `Mining, quarrying and saltworks`, `Textile industry` |
| `establishments_total` | integer | 0 | `4346`, `499`, `9768` |
| `employed_male` | integer | 0 | `6663`, `7202`, `10412` |
| `employed_female` | integer | 0 | `1342`, `66`, `12772` |
| `employed_total` | integer | 0 | `8005`, `7268`, `23184` |
| `owners_male` | integer | 0 | `3474`, `253`, `3551` |
| `owners_female` | integer | 0 | `81`, `14`, `3767` |
| `coop_members_male` | integer | 0 | `253`, `6`, `30` |
| `coop_members_female` | integer | 0 | `0`, `4`, `1` |
| `directors_male` | integer | 0 | `44`, `54`, `172` |
| `directors_female` | integer | 0 | `1`, `0`, `14` |
| `clerical_male` | integer | 0 | `36`, `212`, `329` |
| `clerical_female` | integer | 0 | `1`, `3`, `50` |
| `technical_male` | integer | 0 | `16`, `305`, `384` |
| `technical_female` | integer | 0 | `0`, `27`, `1` |
| `workers_male` | integer | 0 | `1805`, `6329`, `5289` |
| `workers_female` | integer | 0 | `110`, `41`, `7975` |
| `family_members_male` | integer | 0 | `1035`, `43`, `657` |
| `family_members_female` | integer | 0 | `1149`, `8`, `935` |
| `rural_establishments` | integer | 0 | `2800`, `239`, `5740` |
| `rural_employed_male` | integer | 0 | `3506`, `6782`, `3460` |
| `rural_employed_female` | integer | 0 | `897`, `56`, `3427` |
| `rural_employed_total` | integer | 0 | `4403`, `6838`, `6887` |
| `urban_establishments` | integer | 0 | `1546`, `260`, `4028` |
| `urban_employed_total` | integer | 0 | `3602`, `430`, `16297` |
| `source_nsi_id` | string | 0 | `NSI010000921` |
| `source_pages` | string | 0 | `pp. 34-49` |

### `datasets/02_structural_crosstabs_surveys/tables/economy_03_land_ownership_1897_1908.csv` (`76` rows × `11` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `panel` | string | 0 | `A_private_holdings_by_size`, `B_kingdom_surface_by_ownership`, `C_exploited_land_by_use` |
| `year` | integer | 0 | `1897`, `1908` |
| `category_bg` | string | 0 | `5 и по-малко декари`, `От 5 до 10 декари`, `От 10 до 20 декари` |
| `category_en` | string | 0 | `Up to 5 decares`, `5 to 10 decares`, `10 to 20 decares` |
| `holdings_total` | integer | 40 | `166765`, `180304`, `90508` |
| `holdings_local` | integer | 40 | `65870`, `73609`, `37256` |
| `holdings_non_local` | integer | 40 | `100895`, `106695`, `53252` |
| `parcels` | integer | 24 | `248129`, `265626`, `247229` |
| `area_decares` | number | 0 | `416514.5`, `462317.4`, `672997.5` |
| `source_nsi_id` | string | 0 | `NSI010000441` |
| `source_pages` | string | 0 | `p. 4`, `p. 3` |

### `datasets/02_structural_crosstabs_surveys/tables/economy_04_farm_tenure_machinery_1926_1934.csv` (`66` rows × `52` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1926`, `1934` |
| `settlement_type` | string | 0 | `Urban`, `Rural` |
| `size_bracket_bg` | string | 0 | `До 10 декари`, `10 - 20 декари`, `20 - 30 декари` |
| `size_bracket_en` | string | 0 | `Up to 10 decares`, `10 to 20 decares`, `20 to 30 decares` |
| `farms_total` | integer | 0 | `40076`, `14281`, `7892` |
| `parcels_total` | integer | 34 | `85171`, `70561`, `53316` |
| `exploited_area_decares` | number | 0 | `165273.1`, `198227.5`, `189439.9` |
| `cultivated_area_decares` | number | 0 | `149651.0`, `179373.5`, `172229.4` |
| `arable_decares` | number | 34 | `64537.8`, `126286.3`, `129358.5` |
| `vegetable_gardens_decares` | number | 34 | `4101.6`, `6353.1`, `4657.3` |
| `vineyards_decares` | number | 34 | `75877.1`, `40719.6`, `22114.6` |
| `orchards_decares` | number | 34 | `4923.4`, `5036.1`, `3532.2` |
| `mulberry_decares` | number | 34 | `1770.0`, `1907.9`, `1413.3` |
| `rose_gardens_decares` | number | 34 | `1017.9`, `1203.6`, `835.2` |
| `meadows_decares` | number | 34 | `7835.8`, `19152.8`, `20718.4` |
| `uncultivated_area_decares` | number | 34 | `11814.4`, `17960.6`, `16211.7` |
| `pastures_decares` | number | 34 | `881.7`, `2122.7`, `1678.7` |
| `forests_decares` | number | 34 | `4138.2`, `9944.3`, `10695.8` |
| `wasteland_decares` | number | 34 | `6662.3`, `5770.4`, `3671.9` |
| `other_uncultivated_decares` | number | 34 | `132.2`, `123.2`, `165.3` |
| `farms_own_only` | integer | 0 | `35266`, `11546`, `6064` |
| `farms_own_ge50pct` | integer | 0 | `736`, `1031`, `861` |
| `farms_own_lt50pct` | integer | 0 | `548`, `596`, `440` |
| `farms_rented_only` | integer | 0 | `3526`, `1108`, `527` |
| `own_land_decares` | number | 0 | `145601.3`, `173533.8`, `163693.8` |
| `rented_land_decares` | number | 0 | `19671.8`, `24693.7`, `25746.1` |
| `own_acquired_inheritance_decares` | number | 32 | `85142.9`, `110180.9`, `108762.4` |
| `own_acquired_purchase_decares` | number | 32 | `54054.0`, `55158.0`, `46203.0` |
| `own_acquired_other_decares` | number | 32 | `6404.4`, `8194.9`, `8728.4` |
| `farms_leasing_out` | integer | 34 | `7146`, `2870`, `1367` |
| `leased_out_decares` | number | 34 | `147827.2`, `60619.0`, `36268.2` |
| `mach_wooden_ards` | integer | 32 | `1182`, `2538`, `2629` |
| `mach_wooden_plows_trupitsi` | integer | 32 | `132`, `343`, `412` |
| `mach_iron_plows` | integer | 32 | `522`, `1405`, `1784` |
| `mach_tractors` | integer | 32 | `3`, `0`, `1` |
| `mach_cultivators` | integer | 32 | `16`, `22`, `40` |
| `mach_harrows` | integer | 32 | `29`, `93`, `142` |
| `mach_rollers` | integer | 32 | `5`, `3`, `7` |
| `mach_seeders` | integer | 32 | `1`, `0`, `3` |
| `mach_mowers` | integer | 32 | `1`, `2`, `0` |
| `mach_hay_rakes` | integer | 32 | `0`, `4`, `2` |
| `mach_harvesters` | integer | 32 | `3`, `8`, `9` |
| `mach_threshers` | integer | 32 | `18`, `9`, `17` |
| `mach_threshing_sledges_dikani` | integer | 32 | `132`, `576`, `896` |
| `mach_winnowers` | integer | 32 | `24`, `85`, `133` |
| `mach_trieurs` | integer | 32 | `30`, `21`, `16` |
| `mach_corn_shellers` | integer | 32 | `44`, `51`, `58` |
| `mach_cream_separators` | integer | 32 | `60`, `68`, `45` |
| `mach_sprayers` | integer | 32 | `4079`, `2516`, `1547` |
| `mach_other` | integer | 32 | `19`, `13`, `12` |
| `source_nsi_id` | string | 0 | `NSI010001058`, `NSI010001379` |
| `source_pages` | string | 0 | `pp. 3, 12-13`, `pp. 2-4, 8-9` |

### `datasets/02_structural_crosstabs_surveys/tables/economy_05_cooperatives_1890_1942.csv` (`24` rows × `38` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1941`, `1942` |
| `sector_code` | string | 0 | `01`, `02`, `03` |
| `sector_bg` | string | 0 | `Сдружения в областта на производството`, `Сдружения в областта на търговията`, `Сдружения в областта на кредита` |
| `sector_en` | string | 0 | `Production cooperatives`, `Commerce and consumer cooperatives`, `Credit cooperatives (incl. popular banks)` |
| `settlement_type` | string | 0 | `Urban`, `Rural` |
| `coops_active` | integer | 0 | `282`, `619`, `277` |
| `coops_inactive` | integer | 0 | `91`, `216`, `86` |
| `coops_merged` | integer | 0 | `27`, `42`, `28` |
| `coops_permanently_closed` | integer | 0 | `631`, `252`, `660` |
| `coops_total_registered` | integer | 0 | `1031`, `1129`, `1051` |
| `coops_transferred_from_other` | integer | 0 | `42`, `29`, `46` |
| `coops_transferred_to_other` | integer | 0 | `76`, `21`, `80` |
| `founded_1890_1900` | integer | 0 | `0`, `7`, `1` |
| `founded_1901_1905` | integer | 0 | `7`, `2`, `13` |
| `founded_1906_1910` | integer | 0 | `27`, `15`, `14` |
| `founded_1911_1915` | integer | 0 | `49`, `26`, `50` |
| `founded_1916_1920` | integer | 0 | `161`, `68`, `159` |
| `founded_1921_1925` | integer | 0 | `286`, `196`, `288` |
| `founded_1926_1930` | integer | 0 | `149`, `196`, `151` |
| `founded_1931_1935` | integer | 0 | `197`, `234`, `235` |
| `founded_1936_1940` | integer | 0 | `177`, `353`, `176` |
| `founded_1941` | integer | 0 | `12`, `31`, `14` |
| `founded_1942` | integer | 0 | `0`, `16`, `25` |
| `founded_total` | integer | 0 | `1065`, `1121`, `1085` |
| `active_founded_1890_1900` | integer | 0 | `0`, `3`, `9` |
| `active_founded_1901_1905` | integer | 0 | `3`, `0`, `107` |
| `active_founded_1906_1910` | integer | 0 | `1`, `4`, `3` |
| `active_founded_1911_1915` | integer | 0 | `6`, `13`, `5` |
| `active_founded_1916_1920` | integer | 0 | `28`, `20`, `39` |
| `active_founded_1921_1925` | integer | 0 | `62`, `93`, `59` |
| `active_founded_1926_1930` | integer | 0 | `36`, `107`, `101` |
| `active_founded_1931_1935` | integer | 0 | `62`, `158`, `58` |
| `active_founded_1936_1940` | integer | 0 | `80`, `217`, `68` |
| `active_founded_1941` | integer | 0 | `4`, `7`, `12` |
| `active_founded_1942` | integer | 0 | `0`, `7`, `10` |
| `active_cohorts_total` | integer | 0 | `282`, `619`, `277` |
| `source_nsi_id` | string | 0 | `NSI010001497` |
| `source_pages` | string | 0 | `pp. 2-11` |

### `datasets/02_structural_crosstabs_surveys/tables/households_01_budgets_3_classes_1925.csv` (`1,617` rows × `12` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1925` |
| `month` | string | 0 | `March` |
| `social_class_bg` | string | 0 | `Чиновници`, `Занаятчии`, `Работници` |
| `social_class_en` | string | 0 | `Civil Servants`, `Artisans`, `Workers` |
| `expenditure_bracket_bg` | string | 0 | `По-малко от 3,000 лв.`, `3,000-4,000 лв.`, `4,000-5,000 лв.` |
| `expenditure_bracket_en` | string | 0 | `Under 3,000 leva`, `3,000-4,000 leva`, `4,000-5,000 leva` |
| `category_group` | string | 0 | `Food_Drink_Tobacco`, `Clothing_Housing_Other` |
| `item_bg` | string | 0 | `Хляб`, `Брашно`, `Макарони, фиде и др.` |
| `item_en` | string | 0 | `Bread`, `Flour`, `Macaroni, vermicelli, etc.` |
| `monthly_leva_per_household` | integer | 0 | `982`, `3`, `2` |
| `source_nsi_id` | string | 0 | `NSI010014065` |
| `source_page` | string | 0 | `p. 156`, `p. 190`, `p. 230` |

### `datasets/02_structural_crosstabs_surveys/tables/housing_01_urban_materials_utilities_1934.csv` (`132` rows × `11` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1934` |
| `panel` | string | 0 | `A_kingdom_buildings_by_use`, `B_urban_construction_era`, `C_urban_wall_materials` |
| `scope` | string | 0 | `Urban`, `Rural` |
| `stories_group` | string | 0 | `All stories`, `1 story`, `2 stories` |
| `attribute_domain` | string | 0 | `Building_Use`, `Construction_Era`, `Wall_Material` |
| `category_bg` | string | 0 | `Жилищни — обикновени къщи`, `Жилищни — други сгради за живеене`, `Жилищни — обслужващи домакинството` |
| `category_en` | string | 0 | `Residential only — ordinary houses`, `Residential only — other dwellings`, `Residential only — household service building` |
| `value` | integer | 0 | `211255`, `2327`, `18720` |
| `unit` | string | 0 | `buildings`, `dwellings`, `rooms` |
| `source_nsi_id` | string | 0 | `NSI010007969` |
| `source_pages` | string | 0 | `pp. 8-9`, `p. 63`, `p. 147` |

### `datasets/02_structural_crosstabs_surveys/tables/justice_01_convicted_comparative_1910_1929.csv` (`636` rows × `12` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `panel` | string | 0 | `A_offenses_by_crime_category`, `B_convicted_by_education`, `C_convicted_by_religion` |
| `year` | integer | 0 | `1910`, `1911`, `1920` |
| `legal_basis` | string | 0 | `Penal Code`, `Special Laws`, `Total (Penal Code + Special Laws)` |
| `unit` | string | 0 | `offenses`, `convicted_persons` |
| `category_bg` | string | 0 | `Престъпления против държавата, обществения ре`, `Престъпления против личността`, `Престъпления против имота` |
| `category_en` | string | 0 | `Crimes against the state, public order and re`, `Crimes against persons`, `Crimes against property` |
| `males` | integer | 96 | `3361`, `4385`, `1034` |
| `females` | integer | 96 | `737`, `132`, `36` |
| `total` | integer | 0 | `481`, `3776`, `4436` |
| `source_nsi_id` | string | 0 | `NSI010001053` |
| `source_pages` | string | 0 | `pp. 4-5`, `pp. 18-19`, `pp. 40-41` |
| `source_note` | string | 625 | `Diplomatic [QUIRK]: printed 1921 Male penalty` |

### `datasets/02_structural_crosstabs_surveys/tables/labor_01_industrial_workers_wages_1904_1909.csv` (`74` rows × `42` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `panel` | string | 0 | `A_industry_workers_wages_literacy`, `B_working_day_hours_distribution`, `C_daily_wage_bracket_distribution` |
| `year` | integer | 0 | `1909` |
| `ownership_sector` | string | 0 | `Private`, `State` |
| `category_code` | string | 0 | `I`, `II`, `III` |
| `category_bg` | string | 0 | `Мини и кариери`, `Метални индустрии`, `Керамика` |
| `category_en` | string | 0 | `Mines and quarries`, `Metal industries`, `Ceramics, brick, cement and glass` |
| `establishments` | integer | 62 | `4`, `16`, `10` |
| `workshops` | integer | 62 | `22`, `97`, `87` |
| `worker_housing_units` | integer | 62 | `34`, `2`, `105` |
| `workers_male` | integer | 8 | `653`, `887`, `1105` |
| `workers_female` | integer | 8 | `0`, `4`, `148` |
| `workers_total` | integer | 0 | `653`, `891`, `1253` |
| `workers_u15_male` | integer | 20 | `3`, `0`, `1` |
| `workers_u15_female` | integer | 20 | `19`, `0`, `4` |
| `workers_15p_male` | integer | 20 | `268`, `730`, `19` |
| `workers_15p_female` | integer | 20 | `24`, `0`, `19` |
| `literate_male` | integer | 62 | `424`, `845`, `673` |
| `literate_female` | integer | 62 | `0`, `3`, `78` |
| `illiterate_male` | integer | 62 | `229`, `42`, `413` |
| `illiterate_female` | integer | 62 | `0`, `1`, `66` |
| `lit_unspec_male` | integer | 62 | `0`, `19`, `31` |
| `lit_unspec_female` | integer | 62 | `0`, `4`, `124` |
| `admin_staff_unpaid` | integer | 62 | `2`, `16`, `10` |
| `admin_staff_paid` | integer | 62 | `34`, `84`, `51` |
| `daily_wage_bill_male_leva` | number | 62 | `1768.39`, `2121.01`, `2156.32` |
| `daily_wage_bill_female_leva` | number | 62 | `0.00`, `5.30`, `172.16` |
| `mean_daily_wage_male_leva` | number | 62 | `2.72`, `2.49`, `1.96` |
| `mean_daily_wage_female_leva` | number | 66 | `1.33`, `1.17`, `1.05` |
| `mean_daily_wage_all_leva` | number | 62 | `2.72`, `2.49`, `1.87` |
| `annual_admin_salary_bill_leva` | integer | 62 | `101880`, `173740`, `99390` |
| `mean_annual_admin_salary_leva` | number | 62 | `2996.00`, `2068.33`, `1948.82` |
| `strikes_total` | integer | 66 | `1`, `2`, `3` |
| `strike_days` | number | 66 | `4.0`, `9.0`, `117.0` |
| `strikers_total` | integer | 66 | `250`, `14`, `200` |
| `strikes_won_full` | integer | 66 | `0`, `2`, `3` |
| `strikes_won_partial` | integer | 66 | `1`, `0`, `2` |
| `strikes_failed` | integer | 66 | `0`, `2`, `1` |
| `lost_worker_days` | integer | 66 | `1200`, `68`, `18630` |
| `lost_wages_leva` | integer | 66 | `5000`, `165`, `32048` |
| `firm_loss_leva` | integer | 68 | `31459`, `1750`, `265` |
| `source_nsi_id` | string | 0 | `NSI010014049` |
| `source_pages` | string | 0 | `pp. 2-3, 20-21`, `pp. 22-23`, `pp. 24-25` |

### `datasets/02_structural_crosstabs_surveys/tables/military_02_conscript_height_exemptions_1911.csv` (`71` rows × `9` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1911` |
| `panel_section` | string | 0 | `height_distribution_fit`, `military_branch_assignment`, `temporary_deferral_causes` |
| `category_bg` | string | 0 | `153 и по-малко`, `154`, `155` |
| `category_en` | string | 0 | `153 cm and under`, `154 cm`, `155 cm` |
| `height_cm` | integer | 37 | `153`, `154`, `155` |
| `conscripts_count` | integer | 0 | `44`, `366`, `401` |
| `pct_of_panel` | number | 0 | `0.13`, `1.1`, `1.21` |
| `source_volume` | string | 0 | `NSI010000466_pIX`, `NSI010000466_pX` |
| `source_note` | string | 0 | `XXXV conscription cohort fit for service (N=3`, `Fit conscripts without right to reduced servi`, `Conscripts deferred to next year's call-up (N` |

### `datasets/03_subnational_regions/tables/census_01_okruzi_1888_1900_comparative.csv` (`36` rows × `33` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1887`, `1892`, `1900` |
| `okrug_bg` | string | 0 | `Бургас`, `Варна`, `Видин` |
| `okrug_en` | string | 0 | `Burgas`, `Varna`, `Vidin` |
| `area_km2` | number | 0 | `11856.2`, `9031.0`, `4405.0` |
| `pop_urban_male` | integer | 0 | `34613`, `40337`, `44095` |
| `pop_urban_female` | integer | 0 | `34504`, `37719`, `41129` |
| `pop_urban_total` | integer | 0 | `69117`, `78056`, `85224` |
| `pop_rural_male` | integer | 0 | `99446`, `102896`, `116327` |
| `pop_rural_female` | integer | 0 | `96007`, `98392`, `110912` |
| `pop_rural_total` | integer | 0 | `195453`, `201288`, `227239` |
| `pop_male` | integer | 0 | `134059`, `143233`, `160422` |
| `pop_female` | integer | 0 | `130511`, `136111`, `152041` |
| `pop_total` | integer | 0 | `264570`, `279344`, `312463` |
| `pop_density_per_km2` | number | 0 | `22.31`, `23.56`, `26.35` |
| `orthodox_male` | integer | 0 | `104886`, `118142`, `134656` |
| `orthodox_female` | integer | 0 | `102924`, `112430`, `128014` |
| `muslim_male` | integer | 0 | `27519`, `23010`, `22802` |
| `muslim_female` | integer | 0 | `26027`, `21644`, `21601` |
| `jewish_male` | integer | 0 | `1012`, `1338`, `1524` |
| `jewish_female` | integer | 0 | `1033`, `1418`, `1609` |
| `catholic_male` | integer | 0 | `213`, `202`, `294` |
| `catholic_female` | integer | 0 | `184`, `173`, `255` |
| `protestant_male` | integer | 0 | `80`, `60`, `143` |
| `protestant_female` | integer | 0 | `71`, `55`, `114` |
| `other_religion_male` | integer | 0 | `349`, `481`, `1003` |
| `other_religion_female` | integer | 0 | `272`, `391`, `448` |
| `literate_male` | integer | 0 | `26015`, `36814`, `59229` |
| `literate_female` | integer | 0 | `7625`, `11557`, `20380` |
| `illiterate_male` | integer | 0 | `108044`, `106419`, `101193` |
| `illiterate_female` | integer | 0 | `122886`, `124554`, `131661` |
| `literacy_rate_all_pct` | number | 0 | `12.71`, `17.32`, `25.48` |
| `source_nsi_id` | string | 0 | `NSI010000284` |
| `source_pages` | string | 0 | `pp. 5-15, 304-314, 488-498` |

### `datasets/03_subnational_regions/tables/demography_01_eastern_rumelia_okruzi_1880_1885.csv` (`57` rows × `34` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1880`, `1885` |
| `department_en` | string | 0 | `Plovdiv`, `Stara Zagora`, `Haskovo` |
| `okolia_bg` | string | 0 | `гр. Пловдив`, `Пловдивска околия`, `Овчехълмска околия` |
| `okolia_en` | string | 0 | `Plovdiv City`, `Plovdiv Okolia`, `Ovchehalm Okolia` |
| `houses` | integer | 0 | `3749`, `2510`, `4097` |
| `shops_magazines` | integer | 29 | `2095`, `730`, `817` |
| `households_or_families` | integer | 1 | `5077`, `2936`, `5258` |
| `pop_male` | integer | 0 | `11989`, `7241`, `11544` |
| `pop_female` | integer | 0 | `12064`, `7012`, `11297` |
| `pop_total` | integer | 0 | `24053`, `14253`, `22841` |
| `bulgarians_male` | integer | 0 | `5450`, `5518`, `10316` |
| `bulgarians_female` | integer | 0 | `5459`, `5393`, `10229` |
| `turks_male` | integer | 0 | `2782`, `1229`, `852` |
| `turks_female` | integer | 0 | `2776`, `1175`, `714` |
| `greeks_male` | integer | 0 | `2330`, `90`, `0` |
| `greeks_female` | integer | 0 | `2451`, `80`, `0` |
| `romani_male` | integer | 0 | `445`, `309`, `261` |
| `romani_female` | integer | 0 | `420`, `290`, `240` |
| `jews_male` | integer | 0 | `577`, `0`, `27` |
| `jews_female` | integer | 0 | `557`, `0`, `24` |
| `armenians_male` | integer | 0 | `405`, `0`, `132` |
| `armenians_female` | integer | 0 | `401`, `0`, `144` |
| `italians_total` | integer | 29 | `158`, `0`, `1` |
| `russians_total` | integer | 29 | `66`, `2`, `0` |
| `french_total` | integer | 29 | `81`, `0`, `12` |
| `germans_total` | integer | 29 | `117`, `0`, `4` |
| `other_nationalities_total` | integer | 29 | `313`, `21`, `23` |
| `bulgarian_refugees_families` | integer | 28 | `0`, `50`, `66` |
| `bulgarian_refugees_male` | integer | 28 | `0`, `95`, `115` |
| `bulgarian_refugees_female` | integer | 28 | `0`, `74`, `114` |
| `greek_refugees_male` | integer | 28 | `0`, `27`, `93` |
| `greek_refugees_female` | integer | 28 | `0`, `33`, `50` |
| `source_nsi_id` | string | 0 | `NSI010000002`, `NSI010000033` |
| `source_pages` | string | 0 | `p. 88`, `pp. 4-9` |

### `datasets/03_subnational_regions/tables/economy_01_farms_machinery_16_okruzi_1926.csv` (`48` rows × `45` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1926` |
| `okrug_id` | string | 0 | `01`, `02`, `03` |
| `okrug_bg` | string | 0 | `Бургазъ`, `Варна`, `Видинъ` |
| `okrug_en` | string | 0 | `Burgas`, `Varna`, `Vidin` |
| `settlement_type` | string | 0 | `Urban`, `Rural`, `Total` |
| `farms_total` | integer | 0 | `13103`, `52334`, `65437` |
| `exploited_area_decares` | number | 0 | `382318.8`, `4374894.3`, `4757213.1` |
| `farms_own_only` | integer | 0 | `11546`, `40486`, `52032` |
| `own_only_area_decares` | number | 0 | `253236.9`, `3429529.4`, `3682766.3` |
| `farms_own_ge50pct` | integer | 0 | `574`, `7289`, `7863` |
| `own_ge50pct_area_decares` | number | 0 | `33507.8`, `567260.9`, `600768.7` |
| `farms_own_lt50pct` | integer | 0 | `379`, `2213`, `2592` |
| `own_lt50pct_area_decares` | number | 0 | `12098.1`, `39946.3`, `52044.4` |
| `farms_rented_only` | integer | 0 | `604`, `2346`, `2950` |
| `rented_only_area_decares` | number | 0 | `16055.1`, `93948.4`, `110003.5` |
| `rented_by_ge50pct_decares` | number | 0 | `12119.1`, `131295.4`, `143414.5` |
| `rented_by_lt50pct_decares` | number | 0 | `55301.8`, `112913.9`, `168215.7` |
| `rented_land_decares` | number | 0 | `83476.0`, `338157.7`, `421633.7` |
| `own_land_decares` | number | 0 | `298842.8`, `4036736.6`, `4335579.4` |
| `own_acquired_inheritance_decares` | number | 0 | `137498.1`, `3187598.0`, `3325096.1` |
| `own_acquired_purchase_decares` | number | 0 | `123627.4`, `680355.0`, `803982.4` |
| `own_acquired_other_decares` | number | 0 | `37717.3`, `168783.6`, `206500.9` |
| `cultivated_area_decares` | number | 32 | `4444956.5`, `1595978.8`, `2398853.8` |
| `mach_wooden_ards` | integer | 32 | `48860`, `18464`, `3843` |
| `mach_wooden_plows_trupitsi` | integer | 32 | `5166`, `3872`, `4383` |
| `mach_iron_plows` | integer | 32 | `19669`, `12650`, `23672` |
| `mach_tractors` | integer | 32 | `178`, `42`, `115` |
| `mach_cultivators` | integer | 32 | `150`, `56`, `4627` |
| `mach_harrows` | integer | 32 | `1087`, `1813`, `6087` |
| `mach_rollers` | integer | 32 | `122`, `381`, `142` |
| `mach_seeders` | integer | 32 | `34`, `44`, `246` |
| `mach_mowers` | integer | 32 | `128`, `14`, `189` |
| `mach_hay_rakes` | integer | 32 | `55`, `11`, `21` |
| `mach_harvesters` | integer | 32 | `881`, `383`, `1773` |
| `mach_threshers` | integer | 32 | `381`, `172`, `447` |
| `mach_threshing_sledges_dikani` | integer | 32 | `51793`, `10771`, `11` |
| `mach_winnowers` | integer | 32 | `9809`, `1947`, `657` |
| `mach_trieurs` | integer | 32 | `789`, `310`, `961` |
| `mach_corn_shellers` | integer | 32 | `1158`, `645`, `5201` |
| `mach_cream_separators` | integer | 32 | `125`, `33`, `356` |
| `mach_sprayers` | integer | 32 | `5405`, `1716`, `8448` |
| `mach_other` | integer | 32 | `87`, `14`, `54` |
| `source_nsi_id` | string | 0 | `NSI010001058` |
| `source_pages` | string | 0 | `p. 18`, `pp. 18, 146-147`, `p. 19` |
| `source_note` | string | 47 | `[QUIRK] Tabl. 6 Sofia Okrug Total threshers p` |

### `datasets/03_subnational_regions/tables/education_01_ottoman_macedonia_thrace_1893_1896.csv` (`30` rows × `40` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `school_year` | string | 0 | `1893-1894`, `1894-1895`, `1895-1896` |
| `vilayet_bg` | string | 0 | `Солунски вилаетъ`, `Битолски вилаетъ`, `Скопски вилаетъ` |
| `vilayet_en` | string | 0 | `Salonica Vilayet`, `Bitola (Monastir) Vilayet`, `Skopje (Uskub) Vilayet` |
| `school_level` | string | 0 | `primary`, `secondary` |
| `schools_boys` | integer | 0 | `105`, `85`, `73` |
| `schools_girls` | integer | 0 | `10`, `23`, `9` |
| `schools_mixed` | integer | 0 | `96`, `90`, `23` |
| `schools_total` | integer | 0 | `211`, `198`, `105` |
| `enrolled_kindergarten_m` | integer | 15 | `2827`, `2671`, `1059` |
| `enrolled_kindergarten_f` | integer | 15 | `1119`, `1270`, `489` |
| `enrolled_grade1_m` | integer | 3 | `2694`, `2367`, `1545` |
| `enrolled_grade1_f` | integer | 3 | `548`, `731`, `316` |
| `enrolled_grade2_m` | integer | 3 | `1900`, `1527`, `855` |
| `enrolled_grade2_f` | integer | 3 | `298`, `445`, `170` |
| `enrolled_grade3_m` | integer | 3 | `1372`, `1036`, `523` |
| `enrolled_grade3_f` | integer | 3 | `184`, `244`, `98` |
| `enrolled_grade4_m` | integer | 3 | `804`, `535`, `298` |
| `enrolled_grade4_f` | integer | 3 | `112`, `156`, `76` |
| `enrolled_total_m` | integer | 0 | `9597`, `8136`, `4280` |
| `enrolled_total_f` | integer | 0 | `2261`, `2846`, `1149` |
| `enrolled_total` | integer | 0 | `11858`, `10982`, `5429` |
| `examined_kindergarten_m` | integer | 15 | `1630`, `1465`, `626` |
| `examined_kindergarten_f` | integer | 15 | `618`, `698`, `322` |
| `examined_grade1_m` | integer | 3 | `1487`, `1645`, `1078` |
| `examined_grade1_f` | integer | 3 | `320`, `556`, `239` |
| `examined_grade2_m` | integer | 3 | `1204`, `1103`, `668` |
| `examined_grade2_f` | integer | 3 | `237`, `352`, `145` |
| `examined_grade3_m` | integer | 3 | `921`, `704`, `432` |
| `examined_grade3_f` | integer | 3 | `136`, `196`, `85` |
| `examined_grade4_m` | integer | 3 | `506`, `348`, `244` |
| `examined_grade4_f` | integer | 3 | `94`, `118`, `69` |
| `examined_total_m` | integer | 0 | `5748`, `5265`, `3048` |
| `examined_total_f` | integer | 0 | `1405`, `1920`, `860` |
| `examined_total` | integer | 0 | `7153`, `7185`, `3908` |
| `teachers_m` | integer | 0 | `270`, `219`, `134` |
| `teachers_f` | integer | 0 | `42`, `50`, `30` |
| `teachers_total` | integer | 0 | `312`, `269`, `164` |
| `source_id` | string | 0 | `NSI010000130`, `NSI010000138`, `NSI010000145` |
| `source_pages` | string | 0 | `pp. 50-51`, `pp. 66-67`, `pp. 60-61` |
| `source_note` | string | 0 | `Recap by Vilayet (По вилаети)`, `Totals include Salonica Boys' and Girls' Gymn`, `Constantinople Ecclesiastical Seminary; close` |

### `datasets/03_subnational_regions/tables/households_01_budgets_16_okruzi_1925.csv` (`1,232` rows × `14` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `year` | integer | 0 | `1925` |
| `month` | string | 0 | `March` |
| `region_level` | string | 0 | `Okrug_or_Territory`, `Kingdom_Total` |
| `region_bg` | string | 0 | `Гр. София`, `Окръг Бургас`, `Окръг Варна` |
| `region_en` | string | 0 | `Sofia City`, `Burgas`, `Varna` |
| `category_group` | string | 0 | `Food_Drink_Tobacco`, `Clothing_Housing_Other` |
| `item_bg` | string | 0 | `Хляб`, `Брашно`, `Макарони, фиде и др.` |
| `item_en` | string | 0 | `Bread`, `Flour`, `Macaroni, vermicelli, etc.` |
| `monthly_leva_per_household` | integer | 0 | `778`, `27`, `18` |
| `region_total_hh_leva` | integer | 0 | `5194`, `4421`, `4141` |
| `region_total_per_cu_leva` | number | 0 | `1548.32`, `1337.17`, `1284.01` |
| `region_food_share_pct` | number | 0 | `49.34`, `47.66`, `48.51` |
| `source_nsi_id` | string | 0 | `NSI010014065` |
| `source_page` | string | 0 | `p. 254`, `p. 255`, `p. 256` |

### `datasets/03_subnational_regions/tables/politics_01_elections_okrug_votes_1914_1923.csv` (`547` rows × `17` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `assembly` | string | 0 | `XVII`, `XVIII`, `XIX` |
| `election_date` | string | 0 | `1914-02-23`, `1919-08-17`, `1920-03-28` |
| `okrug_bg` | string | 0 | `Бургазъ`, `Варна`, `Видинъ` |
| `okrug_en` | string | 0 | `Burgas`, `Varna`, `Vidin` |
| `party_code` | string | 0 | `LIB_COAL`, `NAT`, `PROGLIB` |
| `party_bg` | string | 0 | `Коалирани либерали`, `Народна`, `Прогресивно-либерална` |
| `party_en` | string | 0 | `Coalition Liberals (Radoslavist/Nat.-Lib./You`, `People's Party (Narodna)`, `Progressive Liberal Party` |
| `party_family` | string | 0 | `Liberal`, `Conservative/Centre-Right`, `Centre-Right` |
| `votes` | integer | 0 | `19413`, `4168`, `1466` |
| `okrug_total_valid_votes` | integer | 0 | `53079`, `27727`, `37364` |
| `vote_share_pct` | number | 0 | `36.57`, `7.85`, `2.76` |
| `seats_primary_quotient` | integer | 0 | `6`, `1`, `0` |
| `seats_supplementary` | integer | 0 | `2`, `0`, `1` |
| `seats_total` | integer | 0 | `8`, `1`, `0` |
| `source_nsi_id` | string | 0 | `NSI010000744`, `NSI010000702`, `NSI010000745` |
| `source_page` | string | 0 | `p. 17`, `p. 18`, `p. 19` |
| `source_note` | string | 536 | `All 4 BZNS seats in Sofia were annulled on 2 `, `Political Union 'Kambana'`, `Republican Party` |

### `datasets/03_subnational_regions/tables/region_crosswalk_1880_1934.csv` (`26` rows × `9` cols)

| Column | Type | Missing Cells | Sample Non-Empty Values |
| :--- | :--- | ---: | :--- |
| `okrug_1888_1900_bg` | string | 3 | `Бургас`, `Сливен`, `Варна` |
| `okrug_1888_1900_en` | string | 3 | `Burgas`, `Sliven`, `Varna` |
| `eastern_rumelia_dept_1880_1885` | string | 20 | `Burgas Department`, `Sliven Department`, `Plovdiv Department` |
| `okrug_1901_1912_en` | string | 3 | `Burgas`, `Varna`, `Vidin` |
| `okrug_1920_1934_bg` | string | 0 | `Бургаски`, `Варненски`, `Видински` |
| `okrug_1920_1934_en` | string | 0 | `Burgas`, `Varna`, `Vidin` |
| `oblast_1934_bg` | string | 0 | `Бургас`, `Шумен`, `Враца` |
| `oblast_1934_en` | string | 0 | `Burgas`, `Shumen`, `Vratsa` |
| `territory_regime_note` | string | 0 | `Eastern Rumelia (unified 1885); gained Malko `, `Eastern Rumelia (unified 1885); merged into B`, `Principality of Bulgaria; lost Balchik/Dobric` |
