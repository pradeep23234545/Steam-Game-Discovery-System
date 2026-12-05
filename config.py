"""Central configuration constants for the Steam Game Discovery System."""

from pathlib import Path
import os

ROOT_DIR = Path(__file__).resolve().parent

# Exchange rate: read from environment (Streamlit secrets) with fallback
# Set in .streamlit/secrets.toml or as environment variable
USD_TO_INR = float(os.environ.get("USD_TO_INR", 82))

PLACEHOLDER_IMG = "https://via.placeholder.com/460x215/1a2744/4a90d9?text=No+Image"
STEAM_IMG_URL = "https://cdn.akamai.steamstatic.com/steam/apps/{appid}/header.jpg"

GENRE_LIST = ["Action", "Adventure", "RPG", "Strategy", "Simulation",
              "Indie", "Sports", "Racing", "Horror", "Puzzle", "Casual"]
DNA_CATEGORIES = ["Action", "Adventure", "RPG", "Strategy", "Multiplayer"]

PLAYER_STYLES = ["All", "Casual", "Hardcore", "Competitive", "Story Lover"]
SORT_OPTIONS = ["Recommended", "Popularity", "Price", "Playtime"]

CSV_PATH = ROOT_DIR / "steam.csv"
"""Path to the Steam dataset CSV."""
