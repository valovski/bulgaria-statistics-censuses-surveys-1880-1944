# Преброявания, специални анкети и тематични статистически издания на Княжество и Царство България (1880–1944)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25501203.svg)](https://doi.org/10.5281/zenodo.25501203) [![Verify Datasets](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944/actions/workflows/verify.yml/badge.svg)](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944/actions/workflows/verify.yml) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

> **[English Version (`README.md`)](README.md)** · **[Пълна методология на български (`METHODOLOGY_BG.md`)](datasets/METHODOLOGY_BG.md)** · **[Authoritative English Methodology (`METHODOLOGY_EN.md`)](datasets/METHODOLOGY_EN.md)**

> **АЛФА ПРЕДВАРИТЕЛНО ИЗДАНИЕ (`v0.9.1-alpha` — С AI ПОМОЩ / НЕОДИТИРАНО РЪЧНО):** Всички `27` основни CSV таблици (`7 120` реда, `102 876` клетки от `61` издания на ГДС/НСИ) са транскрибирани визуално с **Google Gemini Neon** (ниво `High` — първоначално `Gemini 4 Neon`, дек. 2026 г.) и **Google Gemini Hydrogen** (дек. 2026 г. — визуален одит на печатните заглавия; `0%` суров OCR за числа; пълна матрица в [`datasets/METHODOLOGY_BG.md`](datasets/METHODOLOGY_BG.md)) и преминават `3 308` детерминистични проверки (`verify_all.py`) и `5 800+` междуфайлови проверки (`audit_integrity.py`) с `0` грешки, както и пълен визуален одит на предговорите и бележките под линия по всички `61` тома. Текстовата документация е чернова с AI помощ, а независимият стратифициран сляп визуален одит от автора (`n = 150` на DOI / `450` общо за 3-DOI архива, `seed = 2026`, 95% ДИ на Clopper–Pearson + тегла на Horvitz–Thompson) и авторската редакция предстоят преди финалната версия `v1.0.0`.

## 1. Общ преглед на колекцията (DOI #2 · `1880–1944`)

Колекцията съдържа структурирани исторически данни от **61 оригинални преброявания, специални анкети и тематични статистически публикации** на Главната дирекция на статистиката (`1880–1944 г.`, [Дигитална библиотека на НСИ](https://statlib.nsi.bg/bg)), които не присъстват или са силно съкратени в Статистическите годишници (DOI #1).

Колекцията е **DOI #2** от тритомния архив **„Български статистически масиви от данни (1880–1991)“** в Zenodo Community [`bulgaria-statistics`](https://zenodo.org/communities/bulgaria-statistics):
1. **DOI #1 (`1880–1942`):** Статистически годишници на Царство България — [`10.5281/zenodo.24783494`](https://doi.org/10.5281/zenodo.24783494)
2. **DOI #2 (`1880–1944`, това хранилище):** Преброявания, анкети и тематични статистически издания — [`10.5281/zenodo.25501203`](https://doi.org/10.5281/zenodo.25501203)
3. **DOI #3 (`1943–1991`):** Статистически масиви за Народна република България — [`10.5281/zenodo.25501525`](https://doi.org/10.5281/zenodo.25501525)

## 2. Структура на данните (`27` основни CSV таблици в 3 слоя)

| Слой | Директория | Таблици | Основни теми и времеви обхват |
| :---: | :--- | :---: | :--- |
| **Слой 01** | `datasets/01_national_time_series/` | `7` | Православни разводи (`1886–1900`), емиграция по религия и дестинация (`1893–1902`), външна търговия по 19 партньори (`1886–1905`), наборни контингенти (`1897–1911`), парламентарни избори (`1908–1923`), градска смъртност по причини (`1927–1944`, МКБ-3/4/5), военновременна индустрия (`1939–1944`) |
| **Слой 02** | `datasets/02_censuses_and_surveys/` | `13` | Преброяване `1934` (27 майчини езика × 7 религии × грамотност, `N = 6 077 939`), активно население и социални класи (`1910–1934`), домакинства (`1934`, `N = 1 284 993`), насърчавана индустрия (`1904`), работници/надници/стачки (`1904–1909`), антропометрия и наборни детайли (`1897–1911`, 14 набора), домакински бюджети на 3 класи (`1925`), преброяване на заведенията (`1926`), поземлена собственост (`1897/1908`), стопанства и земеделски машини (`1926/1934`), кооперативна демография (`1890–1942`), жилища и комунални услуги (`1934`), криминална статистика (`1910–1929`) |
| **Слой 03** | `datasets/03_regions/` | `7` | Източна Румелия (`1880/1885`), хармонизирани `12` окръга (`1887–1900`), български екзархийски училища в Османска Македония и Одринска Тракия (`1893–1896`), избори по окръзи (`1914–1923`), бюджети по окръзи (`1925`), стопанства и машини по 16 окръга (`1926`), географски ключ (`1880–1934`) |

## 3. Готови формати и документация

- **Формати за анализ:** `27` UTF-8 CSV таблици · `27` IBM SPSS `.sav` файла ([`README_SPSS.md`](datasets/README_SPSS.md)) · `3` Excel `.xlsx` книги + `load_datasets.py` / `load_datasets.R` ([`README_EXCEL_R_PYTHON.md`](datasets/README_EXCEL_R_PYTHON.md)) · OWID & Gapminder експорти ([`README_GAPMINDER.md`](exports/owid_gapminder/README_GAPMINDER.md)) · Frictionless [`datapackage.json`](datapackage.json) · [`SHA256SUMS.txt`](SHA256SUMS.txt).
- **Основна документация:** [`datasets/METHODOLOGY_BG.md`](datasets/METHODOLOGY_BG.md) (пълна методология на български) · [`datasets/METHODOLOGY_EN.md`](datasets/METHODOLOGY_EN.md) (английска методология) · [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md) + [`datasets/codebook_master.csv`](datasets/codebook_master.csv) (`datasets/codebooks/`) · [`datasets/ARCHIVAL_FOOTNOTES.md`](datasets/ARCHIVAL_FOOTNOTES.md) · [`datasets/PROVENANCE_AND_EXCLUSIONS.md`](datasets/PROVENANCE_AND_EXCLUSIONS.md) · [`datasets/DATA_COVERAGE_MATRIX.md`](datasets/DATA_COVERAGE_MATRIX.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`CROSS_DOI_GUIDE.md`](CROSS_DOI_GUIDE.md).

## 4. Цитиране и лиценз

Курираните данни, схеми, скриптове и документация се разпространяват под лиценз [CC BY 4.0](LICENSE). Оригиналните печатни издания на ГДС (`1880–1944 г.`) са официални документи в обществено достояние (ЗАПСП, чл. 4); сканирани PDF страници на НСИ не се преразпространяват.

> Valovski, V. (2026). *Censuses, Special Surveys, and Thematic Statistical Publications of the Kingdom of Bulgaria (1880–1944)* (0.9.1-alpha) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25501203
