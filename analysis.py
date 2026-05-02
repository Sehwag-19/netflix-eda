"""
analysis.py
-----------
Summary statistics and insight generation for the Netflix EDA project.
"""

import pandas as pd
import numpy as np


def generate_summary(df: pd.DataFrame) -> None:
    """Print a structured key-insights summary to stdout."""
    print("=" * 55)
    print("         NETFLIX CONTENT — KEY INSIGHTS SUMMARY")
    print("=" * 55)

    total   = len(df)
    movies  = (df["type"] == "Movie").sum()
    tvshows = (df["type"] == "TV Show").sum()

    print(f"\n  Total titles   : {total:,}")
    print(f"  Movies         : {movies:,}  ({movies/total*100:.1f}%)")
    print(f"  TV Shows       : {tvshows:,}  ({tvshows/total*100:.1f}%)")

    if "release_year" in df.columns:
        peak_year = int(df["release_year"].value_counts().idxmax())
        print(f"\n  Peak release year  : {peak_year}")

    if "country" in df.columns:
        top_country = (
            df["country"]
            .dropna()
            .str.split(", ")
            .explode()
            .value_counts()
            .idxmax()
        )
        print(f"  Top producing country : {top_country}")

    if "listed_in" in df.columns:
        top_genre = (
            df["listed_in"]
            .dropna()
            .str.split(", ")
            .explode()
            .value_counts()
            .idxmax()
        )
        print(f"  Most common genre     : {top_genre}")

    if "rating" in df.columns:
        top_rating = df["rating"].value_counts().idxmax()
        print(f"  Most common rating    : {top_rating}")

    if "duration_min" in df.columns:
        avg_dur = df["duration_min"].dropna().mean()
        print(f"\n  Avg movie duration    : {avg_dur:.1f} minutes")

    if "month_added" in df.columns:
        top_month = df["month_added"].dropna().value_counts().idxmax()
        print(f"  Most titles added in  : {top_month}")

    print("\n" + "=" * 55)


def get_top_n(series: pd.Series, n: int = 10) -> pd.Series:
    """Return the top-N value counts from a column that may contain
    comma-separated multi-values (e.g. country, cast, listed_in)."""
    return series.dropna().str.split(", ").explode().value_counts().head(n)


def yearly_content_trend(df: pd.DataFrame, min_year: int = 2000) -> pd.DataFrame:
    """Return a tidy DataFrame of (release_year, type, count) for plotting."""
    return (
        df[df["release_year"] >= min_year]
        .groupby(["release_year", "type"])
        .size()
        .reset_index(name="count")
    )
