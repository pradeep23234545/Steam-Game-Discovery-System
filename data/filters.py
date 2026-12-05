"""Filtering logic for the Steam dataset."""

import pandas as pd

from config import GENRE_LIST


def apply_filters(df: pd.DataFrame, genre: str, player_style: str,
                  price_range: tuple, min_ratings: int,
                  free_only: bool, sort_by: str) -> pd.DataFrame:
    """Apply sidebar filters to the dataframe.

    Quantile thresholds for player styles are computed on the *full* dataset
    passed in (``df``) before filtering, so behaviour is consistent.
    """
    if df.empty:
        return df.copy()

    fdf = df.copy()

    # Genre filter
    if genre and genre != "All":
        fdf = fdf[fdf["genres"].astype(str).str.contains(genre, case=False, na=False)]

    # Player style filter — thresholds on full dataset
    if player_style == "Casual":
        threshold = df["average_playtime"].quantile(0.4)
        fdf = fdf[fdf["average_playtime"] <= threshold]
    elif player_style == "Hardcore":
        threshold = df["average_playtime"].quantile(0.7)
        fdf = fdf[fdf["average_playtime"] >= threshold]
    elif player_style == "Competitive":
        fdf = fdf[fdf["genres"].astype(str).str.contains("Multiplayer|Action", case=False, na=False)]
    elif player_style == "Story Lover":
        fdf = fdf[fdf["genres"].astype(str).str.contains("Adventure|RPG", case=False, na=False)]

    # Price filter (INR) with validation
    lo, hi = price_range
    if lo > hi:
        lo, hi = hi, lo
    fdf = fdf[(fdf["price_inr"] >= lo) & (fdf["price_inr"] <= hi)]

    # Minimum ratings
    fdf = fdf[fdf["positive_ratings"] >= min_ratings]

    # Free-to-play
    if free_only:
        fdf = fdf[fdf["price"] == 0]

    # Sort
    if sort_by == "Recommended":
        fdf = fdf.sort_values("rating_pct", ascending=False)
    elif sort_by == "Popularity":
        fdf = fdf.sort_values("positive_ratings", ascending=False)
    elif sort_by == "Price":
        fdf = fdf.sort_values("price_inr", ascending=True)
    elif sort_by == "Playtime":
        fdf = fdf.sort_values("average_playtime", ascending=False)

    return fdf.reset_index(drop=True)
