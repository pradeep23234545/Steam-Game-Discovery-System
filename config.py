"""Central configuration constants for the Steam Game Discovery System."""

from pathlib import Path
import os

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent


def _get_usd_to_inr() -> float:
    """Read the optional exchange rate from env or Streamlit secrets."""
    value = os.environ.get("USD_TO_INR")
    if value is None:
        try:
            value = st.secrets.get("USD_TO_INR", 82)
        except Exception:
            value = 82
    return float(value)


USD_TO_INR = _get_usd_to_inr()

PLACEHOLDER_IMG = "https://via.placeholder.com/460x215/1a2744/4a90d9?text=No+Image"
STEAM_IMG_URL = "https://cdn.akamai.steamstatic.com/steam/apps/{appid}/header.jpg"

GENRE_LIST = ["Action", "Adventure", "RPG", "Strategy", "Simulation",
              "Indie", "Sports", "Racing", "Horror", "Puzzle", "Casual"]
DNA_CATEGORIES = ["Action", "Adventure", "RPG", "Strategy", "Multiplayer"]

PLAYER_STYLES = ["All", "Casual", "Hardcore", "Competitive", "Story Lover"]
SORT_OPTIONS = ["Recommended", "Popularity", "Price", "Playtime"]

CSV_PATH = ROOT_DIR / "steam.csv"
