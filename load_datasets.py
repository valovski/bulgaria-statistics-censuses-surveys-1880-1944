"""
Quick Python loader for:
Historical Monographs, Micro-Censuses and Subnational Surveys of the Kingdom of Bulgaria (1880-1944)

Usage:
    from load_datasets import load_table, list_tables, load_owid_national, load_gapminder_subnational
    df = load_table("economy_01_farms_machinery_16_okruzi_1926")
"""

import glob
import os
import pandas as pd

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
DATASETS_DIR = os.path.join(REPO_ROOT, "datasets")
OWID_DIR = os.path.join(REPO_ROOT, "exports", "owid_gapminder")


def list_tables():
    """Return sorted list of (layer, stem, rel_path) for all 27 canonical CSVs."""
    out = []
    for fp in sorted(glob.glob(os.path.join(DATASETS_DIR, "*", "tables", "*.csv"))):
        rel = os.path.relpath(fp, REPO_ROOT).replace("\\", "/")
        layer = rel.split("/")[1]
        stem = os.path.splitext(os.path.basename(fp))[0]
        out.append((layer, stem, rel))
    return out


def load_table(name: str) -> pd.DataFrame:
    """Load any canonical table by filename stem (without .csv) or relative path."""
    if os.path.exists(os.path.join(REPO_ROOT, name)):
        return pd.read_csv(os.path.join(REPO_ROOT, name), na_values=[""], keep_default_na=False)
    for _, stem, rel in list_tables():
        if stem == name or stem == name.replace(".csv", ""):
            return pd.read_csv(os.path.join(REPO_ROOT, rel), na_values=[""], keep_default_na=False)
    raise FileNotFoundError(f"Dataset not found: {name}. Call list_tables() to see available tables.")


def load_owid_national() -> pd.DataFrame:
    return pd.read_csv(os.path.join(OWID_DIR, "indicators_national_owid.csv"), na_values=[""], keep_default_na=False)


def load_gapminder_subnational() -> pd.DataFrame:
    return pd.read_csv(os.path.join(OWID_DIR, "indicators_subnational_gapminder.csv"), na_values=[""], keep_default_na=False)


if __name__ == "__main__":
    tbls = list_tables()
    print(f"Found {len(tbls)} canonical datasets:")
    for layer, stem, _ in tbls:
        print(f"  [{layer}] {stem}")
