"""
preprocessing.py
----------------
All data cleaning and feature engineering for the Netflix EDA project.
"""

import pandas as pd
import numpy as np


def clean_netflix_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Full cleaning pipeline.

    Steps
    -----
    1. Drop exact duplicate rows
    2. Strip whitespace from string columns
    3. Parse `date_added` → datetime; extract month/year added
    4. Fill missing categorical values with 'Unknown'
    5. Engineer `decade` and `duration_min` (movies only)

    Returns
    -------
    pd.DataFrame — cleaned copy (original is not mutated)
    """
    df = df.copy()

    # 1. Drop duplicates
    before = len(df)
    df.drop_duplicates(subset="show_id", inplace=True)
    print(f"[+] Dropped {before - len(df)} duplicate rows.")

    # 2. Strip whitespace
    str_cols = df.select_dtypes(include="object").columns
    for col in str_cols:
        df[col] = df[col].str.strip()

    # 3. Parse date_added
    if "date_added" in df.columns:
        df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
        df["month_added"] = df["date_added"].dt.month_name()
        df["year_added"]  = df["date_added"].dt.year

    # 4. Fill missing categorical values
    fill_cols = ["director", "cast", "country", "rating"]
    for col in fill_cols:
        if col in df.columns:
            df[col].fillna("Unknown", inplace=True)

    # 5. Feature engineering
    if "release_year" in df.columns:
        df["decade"] = (df["release_year"] // 10 * 10).astype(str) + "s"

    if "duration" in df.columns:
        df["duration_min"] = df["duration"].str.extract(r"(\d+)").astype(float)
        # duration_min is meaningful only for movies
        df.loc[df["type"] == "TV Show", "duration_min"] = np.nan

    print(f"[+] Cleaning complete. Final shape: {df.shape}")
    return df
