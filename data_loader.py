"""
data_loader.py
--------------
Handles loading the Netflix dataset either from local CSV or directly
from Kaggle via the kaggle API. Falls back to a synthetic sample for demo.
"""

import pandas as pd
import numpy as np
import os


def load_netflix_data(filepath: str = "data/netflix_titles.csv") -> pd.DataFrame:
    """
    Load Netflix dataset.
    
    Priority:
      1. Local CSV at `filepath`
      2. Kaggle download (if kaggle CLI is configured)
      3. Synthetic demo data (so notebooks run without any download)

    Returns
    -------
    pd.DataFrame  — raw Netflix titles dataframe
    """
    if os.path.exists(filepath):
        print(f"[+] Loading from local file: {filepath}")
        return pd.read_csv(filepath)

    try:
        import subprocess
        print("[*] Attempting Kaggle download...")
        subprocess.run(
            ["kaggle", "datasets", "download", "-d",
             "shivamb/netflix-shows", "--unzip", "-p", "data/"],
            check=True, capture_output=True
        )
        if os.path.exists(filepath):
            print("[+] Kaggle download successful.")
            return pd.read_csv(filepath)
    except Exception as e:
        print(f"[!] Kaggle download failed: {e}")

    print("[*] Generating synthetic demo dataset...")
    return _generate_demo_data()


def _generate_demo_data(n: int = 1000) -> pd.DataFrame:
    """Generate a realistic synthetic Netflix dataset for demo purposes."""
    np.random.seed(42)
    rng = np.random.default_rng(42)

    types = rng.choice(["Movie", "TV Show"], size=n, p=[0.7, 0.3])
    years = rng.integers(2000, 2022, size=n)
    countries = rng.choice(
        ["United States", "India", "United Kingdom", "Canada", "France",
         "Japan", "South Korea", "Germany", "Australia", "Spain"],
        size=n, p=[0.35, 0.20, 0.10, 0.07, 0.06, 0.06, 0.05, 0.04, 0.04, 0.03]
    )
    ratings = rng.choice(
        ["TV-MA", "TV-14", "TV-PG", "R", "PG-13", "PG", "G", "NR"],
        size=n, p=[0.30, 0.25, 0.12, 0.12, 0.10, 0.06, 0.03, 0.02]
    )
    genres = rng.choice(
        ["Dramas", "Comedies", "Documentaries", "Action & Adventure",
         "International Movies", "Thrillers", "Horror Movies",
         "Children & Family Movies", "Romantic Movies", "Stand-Up Comedy"],
        size=n
    )
    directors = rng.choice(
        ["Rajiv Chilaka", "Jan Suter", "Raúl Campos", "Marcus Raboy",
         "Jay Karas", "Cathy Garcia-Molina", "Jay Chapman", "Martin Scorsese",
         "Christopher Nolan", np.nan],
        size=n, p=[0.07, 0.06, 0.06, 0.05, 0.05, 0.05, 0.04, 0.03, 0.03, 0.56]
    )
    durations = np.where(
        types == "Movie",
        [f"{d} min" for d in rng.integers(60, 180, size=n)],
        [f"{s} Season{'s' if s > 1 else ''}" for s in rng.integers(1, 6, size=n)]
    )

    titles = [f"Title {i+1}" for i in range(n)]
    added_months = rng.choice(
        ["January", "February", "March", "April", "May", "June",
         "July", "August", "September", "October", "November", "December"],
        size=n
    )
    added_days = rng.integers(1, 28, size=n)
    added_years = rng.integers(2015, 2022, size=n)
    date_added = [f"{m} {d}, {y}" for m, d, y in zip(added_months, added_days, added_years)]

    descriptions = ["A gripping tale that keeps you on the edge of your seat."] * n

    return pd.DataFrame({
        "show_id": [f"s{i+1}" for i in range(n)],
        "type": types,
        "title": titles,
        "director": directors,
        "cast": ["Actor A, Actor B, Actor C"] * n,
        "country": countries,
        "date_added": date_added,
        "release_year": years,
        "rating": ratings,
        "duration": durations,
        "listed_in": genres,
        "description": descriptions
    })
