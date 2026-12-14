#!/usr/bin/env python3
"""
Reproducible Derived Indicator Builder (OWID / Gapminder Format)
Repository: valovski/bulgaria-statistics-monographs-1880-1944 (DOI #2)

Design Principle (2026 Historical Data Standards):
  - Canonical raw counts remain untouched inside datasets/.
  - This script computes ONLY methodologically defensible, denominator-safe derived indicators
    (self-contained ratios, shares, averages, Effective Number of Parties, institutional survival rates)
    suitable for Gapminder, Our World in Data (OWID Grapher), Clio Infra, R, and Python visualization.
  - Zero fabricated interpolations; zero raw nominal currency lines across inflation regimes.
"""

import csv
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
DS = os.path.join(REPO, "datasets")


def load_dicts(rel):
    with open(os.path.join(DS, rel), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ival(r, k):
    v = r.get(k, "").strip()
    return 0 if v == "" else int(v)


def fval(r, k):
    v = r.get(k, "").strip()
    return 0.0 if v == "" else float(v)


def pct(num, den):
    return round(100.0 * num / den, 2) if den > 0 else ""


def build_national_owid():
    by_year = defaultdict(dict)

    # 1. Foreign Trade Partners 1886-1905 (inflation-invariant shares & coverage ratio!)
    for r in load_dicts("01_national_time_series/tables/economy_01_trade_partners_1886_1905.csv"):
        yr = int(r["year"])
        imp = ival(r, "imports_total_leva")
        exp = ival(r, "exports_total_leva")
        by_year[yr]["trade_export_import_coverage_pct"] = pct(exp, imp)
        by_year[yr]["imports_share_austria_hungary_pct"] = pct(ival(r, "imports_austria_hungary_leva"), imp)
        by_year[yr]["imports_share_uk_pct"] = pct(ival(r, "imports_uk_leva"), imp)
        by_year[yr]["imports_share_germany_pct"] = pct(ival(r, "imports_germany_leva"), imp)
        by_year[yr]["imports_share_ottoman_turkey_pct"] = pct(ival(r, "imports_turkey_leva"), imp)
        by_year[yr]["exports_share_ottoman_turkey_pct"] = pct(ival(r, "exports_turkey_leva"), exp)
        by_year[yr]["exports_share_uk_pct"] = pct(ival(r, "exports_uk_leva"), exp)
        by_year[yr]["exports_share_germany_pct"] = pct(ival(r, "exports_germany_leva"), exp)
        by_year[yr]["exports_share_belgium_pct"] = pct(ival(r, "exports_belgium_leva"), exp)

    # 2. Orthodox Divorces 1886-1900 (urban share & childless divorce share - exact internal denominators!)
    for r in load_dicts("01_national_time_series/tables/demography_01_orthodox_divorces_1886_1900.csv"):
        yr = int(r["year"])
        tot = ival(r, "divorces_total")
        by_year[yr]["orthodox_divorces_urban_share_pct"] = pct(ival(r, "divorces_urban"), tot)
        by_year[yr]["orthodox_divorces_childless_share_pct"] = pct(ival(r, "children_0"), tot)

    # 3. Emigration 1893-1902 (Muslim share, female share, Ottoman destination share)
    for r in load_dicts("01_national_time_series/tables/demography_02_emigration_religion_dest_1893_1902.csv"):
        yr = int(r["year"])
        tot = ival(r, "emigrants_total")
        by_year[yr]["emigrants_female_share_pct"] = pct(ival(r, "emigrants_female"), tot)
        by_year[yr]["emigrants_muslim_share_pct"] = pct(ival(r, "rel_muslim"), tot)
        by_year[yr]["emigrants_dest_ottoman_turkey_pct"] = pct(ival(r, "dest_turkey_male") + ival(r, "dest_turkey_female"), tot)

    # 4. Military Conscription Cohorts 1897-1911 (literacy & fitness rates)
    for r in load_dicts("01_national_time_series/tables/military_01_conscription_cohorts_1897_1911.csv"):
        yr = int(r["year"])
        tot = ival(r, "conscripts_presented_total")
        bg_tot = ival(r, "bg_literate") + ival(r, "bg_illiterate")
        by_year[yr]["conscripts_literacy_all_pct"] = pct(ival(r, "total_literate"), tot)
        by_year[yr]["conscripts_literacy_bulgarians_pct"] = pct(ival(r, "bg_literate"), bg_tot)
        by_year[yr]["conscripts_military_fit_pct"] = pct(ival(r, "fit_total"), tot)

    # 5. Parliamentary Elections 1908-1923 (vote shares & Laakso-Taagepera Effective Number of Parties)
    # Note: 1923 had TWO elections (Apr 1923 XX & Nov 1923 XXI); we take per-year unique or average?
    # Better: use election_year with clean note (for 1923 we take XX Apr 1923 pre-coup as 1923 and omit duplicate year collision, while keeping ALL 8 elections in dedicated election table!)
    elec_by_asm = defaultdict(list)
    for r in load_dicts("01_national_time_series/tables/politics_01_elections_national_parties_1908_1923.csv"):
        if "regular" in r["candidacy_type"].lower():
            elec_by_asm[(int(r["election_year"]), r["assembly"])].append(r)
    for (yr, asm), rows in sorted(elec_by_asm.items()):
        if asm == "XXI":
            continue  # Avoid duplicate year=1923 key in OWID 1D panel; XXI Nov 1923 is in canonical & subnational panels
        tv = sum(ival(x, "votes_total") for x in rows)
        shares = [ival(x, "votes_total") / tv for x in rows if tv > 0 and ival(x, "votes_total") > 0]
        enp = round(1.0 / sum(s * s for s in shares), 2) if shares else ""
        bzns_v = sum(ival(x, "votes_total") for x in rows if "agrarian" in x["party_en"].lower() and "other" not in x["party_en"].lower() and "coalition" not in x["party_en"].lower())
        comm_v = sum(ival(x, "votes_total") for x in rows if "communist" in x["party_en"].lower() or "narrow" in x["party_en"].lower())
        by_year[yr]["election_enp_votes"] = enp
        by_year[yr]["election_bzns_vote_share_pct"] = pct(bzns_v, tv)
        by_year[yr]["election_communist_vote_share_pct"] = pct(comm_v, tv)

    # 6. Urban Causes of Death 1927-1944 (proportional mortality % - exact internal denominator!)
    for r in load_dicts("01_national_time_series/tables/health_01_urban_causes_of_death_1927_1944.csv"):
        yr = int(r["year"])
        tot = ival(r, "deaths_total")
        tb = ival(r, "deaths_tb_respiratory") + ival(r, "deaths_tb_other")
        inf = sum(ival(r, c) for c in [
            "deaths_typhoid_paratyphoid", "deaths_typhus_exanthematic", "deaths_malaria",
            "deaths_measles", "deaths_scarlet_fever", "deaths_whooping_cough",
            "deaths_diphtheria", "deaths_influenza", "deaths_other_infectious_parasitic"
        ]) + tb
        by_year[yr]["urban_deaths_tb_share_pct"] = pct(tb, tot)
        by_year[yr]["urban_deaths_all_infectious_share_pct"] = pct(inf, tot)
        by_year[yr]["urban_deaths_cancer_share_pct"] = pct(ival(r, "deaths_cancer_malignant"), tot)
        by_year[yr]["urban_deaths_heart_disease_share_pct"] = pct(ival(r, "deaths_heart_diseases"), tot)
        by_year[yr]["urban_deaths_suicide_share_pct"] = pct(ival(r, "deaths_suicides"), tot)

    # 7. Wartime Industry 1939-1944 (structural shares & labor intensity - inflation-invariant!)
    for r in load_dicts("01_national_time_series/tables/economy_02_industry_output_1939_1944.csv"):
        yr = int(r["year"])
        by_year[yr]["industry_mining_employment_share_pct"] = pct(ival(r, "mining_employed_total"), ival(r, "total_employed_calc"))
        by_year[yr]["industry_manuf_workers_per_estab"] = round(ival(r, "manuf_workers_n") / ival(r, "manuf_estab_reporting"), 1)
        by_year[yr]["industry_manuf_elec_hp_share_pct"] = pct(
            ival(r, "manuf_hp_electric"),
            ival(r, "manuf_hp_primary") + ival(r, "manuf_hp_electric")
        )

    cols = [
        "entity", "code", "year",
        "trade_export_import_coverage_pct",
        "imports_share_austria_hungary_pct", "imports_share_uk_pct", "imports_share_germany_pct", "imports_share_ottoman_turkey_pct",
        "exports_share_ottoman_turkey_pct", "exports_share_uk_pct", "exports_share_germany_pct", "exports_share_belgium_pct",
        "orthodox_divorces_urban_share_pct", "orthodox_divorces_childless_share_pct",
        "emigrants_female_share_pct", "emigrants_muslim_share_pct", "emigrants_dest_ottoman_turkey_pct",
        "conscripts_literacy_all_pct", "conscripts_literacy_bulgarians_pct", "conscripts_military_fit_pct",
        "election_enp_votes", "election_bzns_vote_share_pct", "election_communist_vote_share_pct",
        "urban_deaths_tb_share_pct", "urban_deaths_all_infectious_share_pct", "urban_deaths_cancer_share_pct",
        "urban_deaths_heart_disease_share_pct", "urban_deaths_suicide_share_pct",
        "industry_mining_employment_share_pct", "industry_manuf_workers_per_estab", "industry_manuf_elec_hp_share_pct",
    ]
    out_fp = os.path.join(HERE, "indicators_national_owid.csv")
    with open(out_fp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for yr in sorted(by_year.keys()):
            row = ["Bulgaria", "BGR", yr] + [by_year[yr].get(c, "") for c in cols[3:]]
            w.writerow(row)
    print(f"Wrote {out_fp}: {len(by_year)} years x {len(cols)-3} national indicators")


def build_subnational_gapminder():
    rows_out = []

    # 1. Harmonized 12-Okruzi Census 1887, 1892, 1900
    for r in load_dicts("03_subnational_regions/tables/census_01_okruzi_1888_1900_comparative.csv"):
        pop = ival(r, "pop_total")
        rows_out.append({
            "region": r["okrug_en"], "year": int(r["year"]), "admin_regime": "12_Okruzi_1901_harmonized",
            "pop_total": pop, "pop_density_per_km2": fval(r, "pop_density_per_km2"),
            "urban_share_pct": pct(ival(r, "pop_urban_total"), pop),
            "literacy_rate_all_pct": pct(ival(r, "literate_male") + ival(r, "literate_female"), pop),
            "literacy_rate_male_pct": pct(ival(r, "literate_male"), ival(r, "pop_male")),
            "literacy_rate_female_pct": pct(ival(r, "literate_female"), ival(r, "pop_female")),
            "orthodox_share_pct": pct(ival(r, "orthodox_male") + ival(r, "orthodox_female"), pop),
            "muslim_share_pct": pct(ival(r, "muslim_male") + ival(r, "muslim_female"), pop),
        })

    # 2. 1925 Household Budgets 16 Okruzi (Engel's Law food share & monthly spending per CU)
    seen_reg = set()
    for r in load_dicts("03_subnational_regions/tables/households_01_budgets_16_okruzi_1925.csv"):
        if r["region_level"] == "Okrug" and r["region_en"] not in seen_reg:
            seen_reg.add(r["region_en"])
            rows_out.append({
                "region": r["region_en"], "year": 1925, "admin_regime": "16_Okruzi_interwar",
                "hh_budget_total_per_cu_leva": fval(r, "region_total_per_cu_leva"),
                "hh_budget_engel_food_share_pct": fval(r, "region_food_share_pct"),
            })

    # 3. 1926 Farms & Agricultural Mechanization across 16 Okruzi
    for r in load_dicts("03_subnational_regions/tables/economy_01_farms_machinery_16_okruzi_1926.csv"):
        if r["settlement_type"] == "Total":
            farms = ival(r, "farms_total")
            area = fval(r, "exploited_area_decares")
            ards = ival(r, "mach_wooden_ards")
            trup = ival(r, "mach_wooden_plows_trupitsi")
            iron = ival(r, "mach_iron_plows")
            all_plows = ards + trup + iron
            rows_out.append({
                "region": r["okrug_en"], "year": 1926, "admin_regime": "16_Okruzi_interwar",
                "farms_avg_size_decares": round(area / farms, 2),
                "farms_rented_land_share_pct": pct(fval(r, "rented_land_decares"), area),
                "farms_iron_plow_share_pct": pct(iron, all_plows),
                "farms_tractors_per_1000": round(1000.0 * ival(r, "mach_tractors") / farms, 2),
                "farms_threshers_per_1000": round(1000.0 * ival(r, "mach_threshers") / farms, 2),
                "farms_harvesters_per_1000": round(1000.0 * ival(r, "mach_harvesters") / farms, 2),
                "farms_dikani_per_1000": round(1000.0 * ival(r, "mach_threshing_sledges_dikani") / farms, 1),
            })

    # 4. Okrug Elections 1914, 1919, 1920, Apr 1923 (ENP, BZNS %, Communist %)
    by_eo = defaultdict(list)
    for r in load_dicts("03_subnational_regions/tables/politics_01_elections_okrug_votes_1914_1923.csv"):
        if r["assembly"] == "XXI":
            continue  # Keep single observation per (region, year) in Gapminder format (Apr 1923 pre-coup)
        by_eo[(int(r["election_date"][:4]), r["assembly"], r["okrug_en"])].append(r)
    for (yr, asm, oen), grp in sorted(by_eo.items()):
        tv = sum(ival(x, "votes") for x in grp)
        shares = [ival(x, "votes") / tv for x in grp if tv > 0 and ival(x, "votes") > 0]
        enp = round(1.0 / sum(s * s for s in shares), 2) if shares else ""
        bzns_v = sum(ival(x, "votes") for x in grp if x["party_code"] == "BZNS")
        comm_v = sum(ival(x, "votes") for x in grp if x["party_code"] == "COMM")
        rows_out.append({
            "region": oen, "year": yr, "admin_regime": f"Okruzi_{asm}_assembly",
            "election_enp_votes": enp,
            "election_bzns_vote_share_pct": pct(bzns_v, tv),
            "election_communist_vote_share_pct": pct(comm_v, tv),
        })

    cols = [
        "region", "year", "admin_regime",
        "pop_total", "pop_density_per_km2", "urban_share_pct",
        "literacy_rate_all_pct", "literacy_rate_male_pct", "literacy_rate_female_pct",
        "orthodox_share_pct", "muslim_share_pct",
        "hh_budget_total_per_cu_leva", "hh_budget_engel_food_share_pct",
        "farms_avg_size_decares", "farms_rented_land_share_pct", "farms_iron_plow_share_pct",
        "farms_tractors_per_1000", "farms_threshers_per_1000", "farms_harvesters_per_1000", "farms_dikani_per_1000",
        "election_enp_votes", "election_bzns_vote_share_pct", "election_communist_vote_share_pct",
    ]
    out_fp = os.path.join(HERE, "indicators_subnational_gapminder.csv")
    with open(out_fp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in sorted(rows_out, key=lambda x: (x["region"], x["year"])):
            w.writerow([r.get(c, "") for c in cols])
    print(f"Wrote {out_fp}: {len(rows_out)} (region, year) rows")


def build_coop_survival():
    cohorts = ["1890_1900","1901_1905","1906_1910","1911_1915","1916_1920","1921_1925","1926_1930","1931_1935","1936_1940","1941","1942"]
    rows = [r for r in load_dicts("02_structural_crosstabs_surveys/tables/economy_05_cooperatives_1890_1942.csv") if r["year"] == "1942"]
    out_fp = os.path.join(HERE, "indicators_cooperatives_survival_1890_1942.csv")
    n = 0
    with open(out_fp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["foundation_cohort", "sector_en", "settlement_type", "coops_founded", "coops_active_1942", "survival_rate_1942_pct"])
        for r in rows:
            for coh in cohorts:
                fn = ival(r, f"founded_{coh}")
                an = ival(r, f"active_founded_{coh}")
                w.writerow([coh.replace("_", "-"), r["sector_en"], r["settlement_type"], fn, an, pct(an, fn)])
                n += 1
    print(f"Wrote {out_fp}: {n} cohort-survival rows")


def build_metadata():
    meta = [
        ("trade_export_import_coverage_pct", "indicators_national_owid.csv", "100 * exports_total_leva / imports_total_leva", "%", "economy_01_trade_partners_1886_1905.csv", "Inflation-invariant trade balance ratio (Gold Lev era)"),
        ("imports_share_*_pct", "indicators_national_owid.csv", "100 * imports_partner_leva / imports_total_leva", "%", "economy_01_trade_partners_1886_1905.csv", "Partner share of total Bulgarian imports"),
        ("exports_share_*_pct", "indicators_national_owid.csv", "100 * exports_partner_leva / exports_total_leva", "%", "economy_01_trade_partners_1886_1905.csv", "Partner share of total Bulgarian exports"),
        ("orthodox_divorces_urban_share_pct", "indicators_national_owid.csv", "100 * divorces_urban / divorces_total", "%", "demography_01_orthodox_divorces_1886_1900.csv", "Orthodox Christian divorces only (does not cover Muslim/Jewish courts)"),
        ("orthodox_divorces_childless_share_pct", "indicators_national_owid.csv", "100 * children_0 / divorces_total", "%", "demography_01_orthodox_divorces_1886_1900.csv", "Share of Orthodox divorces with zero children"),
        ("emigrants_female_share_pct", "indicators_national_owid.csv", "100 * emigrants_female / emigrants_total", "%", "demography_02_emigration_religion_dest_1893_1902.csv", "1899 uses diplomatic printed total 7,572"),
        ("emigrants_muslim_share_pct", "indicators_national_owid.csv", "100 * rel_muslim / emigrants_total", "%", "demography_02_emigration_religion_dest_1893_1902.csv", "Share of recorded emigrants who were Muslim"),
        ("emigrants_dest_ottoman_turkey_pct", "indicators_national_owid.csv", "100 * (dest_turkey_male + dest_turkey_female) / emigrants_total", "%", "demography_02_emigration_religion_dest_1893_1902.csv", "Share of recorded emigrants bound for the Ottoman Empire"),
        ("conscripts_literacy_all_pct", "indicators_national_owid.csv", "100 * total_literate / conscripts_presented_total", "%", "military_01_conscription_cohorts_1897_1911.csv", "Male age-20 conscript cohorts only"),
        ("conscripts_literacy_bulgarians_pct", "indicators_national_owid.csv", "100 * bg_literate / (bg_literate + bg_illiterate)", "%", "military_01_conscription_cohorts_1897_1911.csv", "Ethnic Bulgarian male conscripts"),
        ("conscripts_military_fit_pct", "indicators_national_owid.csv", "100 * fit_total / conscripts_presented_total", "%", "military_01_conscription_cohorts_1897_1911.csv", "Regular + dispensation military fitness rate"),
        ("election_enp_votes", "indicators_national_owid.csv; indicators_subnational_gapminder.csv", "1 / sum(vote_share_i^2)", "index", "politics_01_elections_*.csv", "Laakso-Taagepera Effective Number of Parties by votes; 1923 uses XX Apr 1923 pre-coup election"),
        ("election_bzns_vote_share_pct", "indicators_national_owid.csv; indicators_subnational_gapminder.csv", "100 * bzns_votes / total_valid_votes", "%", "politics_01_elections_*.csv", "Standalone BZNS vote share (excl. dissidents/coalitions)"),
        ("election_communist_vote_share_pct", "indicators_national_owid.csv; indicators_subnational_gapminder.csv", "100 * communist_votes / total_valid_votes", "%", "politics_01_elections_*.csv", "Narrow Socialists / BCP standalone vote share"),
        ("urban_deaths_*_share_pct", "indicators_national_owid.csv", "100 * deaths_cause / deaths_total", "%", "health_01_urban_causes_of_death_1927_1944.csv", "Proportional mortality within urban population (exact internal denominator; avoids mixing urban deaths with total national population)"),
        ("industry_mining_employment_share_pct", "indicators_national_owid.csv", "100 * mining_employed_total / total_employed_calc", "%", "economy_02_industry_output_1939_1944.csv", "Mining share of large-scale industrial employment"),
        ("industry_manuf_elec_hp_share_pct", "indicators_national_owid.csv", "100 * manuf_hp_electric / (manuf_hp_primary + manuf_hp_electric)", "%", "economy_02_industry_output_1939_1944.csv", "Electrification share of installed manufacturing horsepower"),
        ("pop_density_per_km2; urban_share_pct; literacy_rate_*", "indicators_subnational_gapminder.csv", "Harmonized 12 Okruzi (1901 borders, 96,345.5 km2)", "per km2 / %", "census_01_okruzi_1888_1900_comparative.csv", "100% boundary-consistent across 1887, 1892, 1900"),
        ("hh_budget_engel_food_share_pct", "indicators_subnational_gapminder.csv", "Printed Engel food share of monthly household expenditure", "%", "households_01_budgets_16_okruzi_1925.csv", "March 1925 national household budget survey"),
        ("farms_iron_plow_share_pct", "indicators_subnational_gapminder.csv", "100 * mach_iron_plows / (araires + trupitsi + iron_plows)", "%", "economy_01_farms_machinery_16_okruzi_1926.csv", "Agricultural mechanization index across 16 interwar Okruzi"),
        ("farms_tractors_per_1000; threshers/harvesters/dikani_per_1000", "indicators_subnational_gapminder.csv", "1000 * machinery_units / farms_total", "per 1,000 farms", "economy_01_farms_machinery_16_okruzi_1926.csv", "Exact internal denominator (farms_total per Okrug)"),
        ("survival_rate_1942_pct", "indicators_cooperatives_survival_1890_1942.csv", "100 * coops_active_1942 / coops_founded", "%", "economy_05_cooperatives_1890_1942.csv", "Institutional survival rate to Dec 31, 1942 by foundation cohort"),
    ]
    out_fp = os.path.join(HERE, "indicators_metadata.csv")
    with open(out_fp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["indicator", "output_file", "formula", "unit", "source_canonical_csv", "methodological_note"])
        w.writerows(meta)
    print(f"Wrote {out_fp}: {len(meta)} documented indicator definitions")


if __name__ == "__main__":
    build_national_owid()
    build_subnational_gapminder()
    build_coop_survival()
    build_metadata()
