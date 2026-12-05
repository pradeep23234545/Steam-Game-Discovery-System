import pandas as pd
import pytest

from data.filters import apply_filters


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "name": ["A", "B", "C"],
        "genres": ["Action;RPG", "Strategy", "Action;Indie"],
        "price": [0, 10, 5],
        "price_inr": [0, 820, 410],
        "positive_ratings": [1000, 500, 2000],
        "negative_ratings": [100, 50, 100],
        "rating_pct": [90.9, 90.9, 95.2],
        "average_playtime": [100, 500, 200],
    })


def test_genre_filter(sample_df):
    out = apply_filters(sample_df, "Action", "All", (0, 10000), 0, False, "Recommended")
    assert set(out["name"]) == {"A", "C"}


def test_price_validation_swap(sample_df):
    out = apply_filters(sample_df, "All", "All", (1000, 0), 0, False, "Recommended")
    # swapped -> all within 0..1000
    assert len(out) == 3


def test_free_only(sample_df):
    out = apply_filters(sample_df, "All", "All", (0, 10000), 0, True, "Recommended")
    assert list(out["name"]) == ["A"]


def test_empty_df():
    empty = pd.DataFrame(columns=["name", "genres", "price", "price_inr",
                                  "positive_ratings", "negative_ratings",
                                  "rating_pct", "average_playtime"])
    out = apply_filters(empty, "All", "All", (0, 100), 0, False, "Recommended")
    assert out.empty
