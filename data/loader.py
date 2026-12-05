"""Data loading and cleaning for the Steam dataset."""

import pandas as pd
import numpy as np
import streamlit as st
import logging
from pathlib import Path

from config import (USD_TO_INR, GENRE_LIST, CSV_PATH)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@st.cache_data(show_spinner=False)
def load_data(csv_path: str | None = None) -> pd.DataFrame:
    """Load and clean the Steam dataset.

    Fixes applied:
    - USD_TO_INR conversion now applied to ``price_inr``.
    - Dedupe by (appid, name) keeping highest-rated row.
    - Quantile thresholds computed later on the full dataset (not here).
    """
    path = Path(csv_path) if csv_path else CSV_PATH
    if not path.exists():
        st.error("Data file not found. Please ensure steam.csv is in the project root.")
        logger.error(f"Data file not found: {path}")
        return pd.DataFrame()

    try:
        # on_bad_lines="warn" logs warnings instead of silently skipping
        df = pd.read_csv(path, on_bad_lines="warn")
    except Exception as exc:  # pragma: no cover - defensive
        logger.exception("Failed to read data file")
        st.error("Failed to load game data. Please try again later.")
        return pd.DataFrame()

    if "languages" in df.columns:
        df = df[df["languages"].astype(str).str.contains("english", case=False, na=False)].copy()

    cols = ["appid", "name", "genres", "price", "positive_ratings",
            "negative_ratings", "average_playtime"]
    missing = [c for c in cols if c not in df.columns]
    if missing:
        st.error(f"Dataset missing required columns: {missing}")
        return pd.DataFrame()

    df = df[cols].copy()

    # Clean numerics
    df["appid"] = pd.to_numeric(df["appid"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce").fillna(0)
    df["price_inr"] = (df["price"] * USD_TO_INR).round(2)
    df["positive_ratings"] = pd.to_numeric(df["positive_ratings"], errors="coerce").fillna(0)
    df["negative_ratings"] = pd.to_numeric(df["negative_ratings"], errors="coerce").fillna(0)
    df["average_playtime"] = pd.to_numeric(df["average_playtime"], errors="coerce").fillna(0)

    # Rating percentage
    total = df["positive_ratings"] + df["negative_ratings"]
    df["rating_pct"] = np.where(total > 0, (df["positive_ratings"] / total * 100).round(1), 0.0)

    # Drop CS:GO (noisy outlier)
    df = df[~df["name"].astype(str).str.contains("Counter-Strike: Global Offensive", na=False)]

    # Dedupe by (appid, name) keeping highest positive_ratings
    df = df.sort_values("positive_ratings", ascending=False)
    df = df.drop_duplicates(subset=["appid", "name"], keep="first")

    # Genre flags
    for genre in GENRE_LIST:
        df[f"genre_{genre}"] = df["genres"].astype(str).str.contains(genre, case=False, na=False).astype(int)

    df = df.reset_index(drop=True)
    return df


@st.cache_data(show_spinner=False)
def get_all_genres(df: pd.DataFrame) -> list[str]:
    """Extract sorted unique genres from the dataset."""
    if df.empty:
        return []
    genres: set[str] = set()
    for g in df["genres"].dropna():
        for item in str(g).split(";"):
            item = item.strip()
            if item:
                genres.add(item)
    return sorted(genres)
