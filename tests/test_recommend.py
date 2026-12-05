import pandas as pd
import pytest

from data.recommend import compute_recommendations, get_popular, get_hidden_gems


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "name": ["A", "B", "C"],
        "genres": ["Action;RPG", "Action;RPG", "Strategy"],
        "price": [0, 10, 5],
        "price_inr": [0, 820, 410],
        "positive_ratings": [1000, 500, 2000],
        "negative_ratings": [100, 50, 100],
        "rating_pct": [90.9, 90.9, 95.2],
        "average_playtime": [100, 500, 200],
    })


def test_recommendations_exclude_self(sample_df):
    recs = compute_recommendations(sample_df, "A", top_n=5)
    assert "A" not in list(recs["name"])
    assert len(recs) >= 1


def test_recommendations_empty_for_unknown(sample_df):
    recs = compute_recommendations(sample_df, "ZZZ", top_n=5)
    assert recs.empty


def test_get_popular(sample_df):
    out = get_popular(sample_df, n=2)
    assert len(out) == 2
    assert out.iloc[0]["name"] == "C"


def test_get_hidden_gems_handles_empty():
    empty = pd.DataFrame(columns=["name", "genres", "price", "price_inr",
                                  "positive_ratings", "negative_ratings",
                                  "rating_pct", "average_playtime"])
    out = get_hidden_gems(empty, n=3)
    assert out.empty
