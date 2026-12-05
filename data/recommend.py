"""Recommendation and curated-section logic."""

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def get_popular(df: pd.DataFrame, n: int = 12) -> pd.DataFrame:
    if df.empty:
        return df
    return df.nlargest(n, "positive_ratings").reset_index(drop=True)


def get_trending(df: pd.DataFrame, n: int = 12) -> pd.DataFrame:
    if df.empty or len(df) < 2:
        return df.head(n).reset_index(drop=True)
    scaler = MinMaxScaler()
    tmp = df.copy()
    tmp["norm_ratings"] = scaler.fit_transform(tmp[["positive_ratings"]])
    tmp["norm_playtime"] = scaler.fit_transform(tmp[["average_playtime"]])
    tmp["trend_score"] = 0.7 * tmp["norm_ratings"] + 0.3 * tmp["norm_playtime"]
    return tmp.nlargest(n, "trend_score").reset_index(drop=True)


def get_hidden_gems(df: pd.DataFrame, n: int = 12) -> pd.DataFrame:
    """High rating % but relatively low positive rating count."""
    if df.empty or len(df) < 2:
        return df.head(n).reset_index(drop=True)
    scaler = MinMaxScaler()
    tmp = df.copy()
    tmp["norm_ratings"] = scaler.fit_transform(tmp[["positive_ratings"]])
    tmp["gem_score"] = tmp["rating_pct"] * (1 - tmp["norm_ratings"])
    gem_df = tmp[tmp["positive_ratings"] >= 1000]
    if gem_df.empty:
        gem_df = tmp
    return gem_df.nlargest(n, "gem_score").reset_index(drop=True)


def compute_recommendations(df: pd.DataFrame, game_name: str, top_n: int = 5) -> pd.DataFrame:
    """Recommend similar games using genre overlap + rating + price factors."""
    if df.empty:
        return pd.DataFrame()

    game_row = df[df["name"] == game_name]
    if game_row.empty:
        return pd.DataFrame()

    game = game_row.iloc[0]
    game_genres = {g.strip().lower() for g in str(game["genres"]).split(";") if g.strip()}
    game_price = game["price_inr"]
    game_rating = game["rating_pct"]

    max_price = float(df["price_inr"].max()) or 1.0

    scores = []
    for _, row in df.iterrows():
        if row["name"] == game_name:
            continue

        row_genres = {g.strip().lower() for g in str(row["genres"]).split(";") if g.strip()}
        union = game_genres | row_genres
        intersection = game_genres & row_genres
        genre_score = len(intersection) / len(union) if union else 0.0

        rating_diff = abs(row["rating_pct"] - game_rating)
        rating_score = max(0.0, 1 - rating_diff / 100.0)

        price_diff = abs(row["price_inr"] - game_price)
        price_score = max(0.0, 1 - price_diff / max_price)

        match = round((0.5 * genre_score + 0.3 * rating_score + 0.2 * price_score) * 100, 1)
        scores.append((row, match))

    scores.sort(key=lambda x: x[1], reverse=True)
    top = scores[:top_n]
    if not top:
        return pd.DataFrame()

    result = pd.DataFrame([r[0] for r in top])
    result["match_score"] = [r[1] for r in top]
    return result.reset_index(drop=True)
