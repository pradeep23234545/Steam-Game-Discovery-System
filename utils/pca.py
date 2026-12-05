"""Cached PCA computation for the similarity map."""

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.decomposition import PCA
import streamlit as st


@st.cache_data(show_spinner=False)
def compute_pca(df: pd.DataFrame) -> np.ndarray:
    """Reduce game features to 2D via PCA. Cached by Streamlit."""
    if df.empty:
        return np.empty((0, 2))
    genre_cols = [c for c in df.columns if c.startswith("genre_")]
    scaler = MinMaxScaler()
    numeric_scaled = scaler.fit_transform(df[["positive_ratings", "price_inr", "average_playtime"]])
    genre_vals = df[genre_cols].values if genre_cols else np.zeros((len(df), 0))
    features = np.hstack([genre_vals, numeric_scaled])
    pca = PCA(n_components=2, random_state=42)
    return pca.fit_transform(features)
