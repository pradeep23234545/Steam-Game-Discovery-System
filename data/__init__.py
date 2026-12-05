"""Data layer for the Steam Game Discovery System."""

from .loader import load_data, get_all_genres
from .filters import apply_filters
from .recommend import (
    get_popular, get_trending, get_hidden_gems, compute_recommendations,
)

__all__ = [
    "load_data", "get_all_genres", "apply_filters",
    "get_popular", "get_trending", "get_hidden_gems", "compute_recommendations",
]
