"""Steam Game Discovery Dashboard — entrypoint.

UI/UX redesign happens in later phases; this P1 release modularizes the
data/util layers and fixes the known bugs (USD->INR, dedup, PCA cache, etc.).
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import altair as alt
from sklearn.preprocessing import MinMaxScaler
import bleach

from config import (
    USD_TO_INR, PLACEHOLDER_IMG, STEAM_IMG_URL, GENRE_LIST, DNA_CATEGORIES,
    PLAYER_STYLES, SORT_OPTIONS,
)
from data.loader import load_data, get_all_genres
from data.filters import apply_filters
from data.recommend import get_popular, get_trending, get_hidden_gems, compute_recommendations
from utils.image import get_game_image, validate_image_url
from utils.pca import compute_pca
from utils.description import generate_description

st.set_page_config(
    page_title="Steam Discovery Dashboard",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# NOTE: Full CSS theme lives here temporarily; moved to ui/theme.py in P2.
# For P1 we keep the original CSS by reading it from the legacy file is not
# available, so we inject a minimal dark theme. P2 restores full theming.
st.markdown("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@300;400;500;600;700&family=Russo+One&display=swap" rel="stylesheet">
<style>
:root {
  --color-primary: #7C3AED; --color-secondary: #A78BFA; --color-accent: #F43F5E;
  --color-background: #0F0F23; --color-foreground: #E2E8F0; --color-card: #1E1C35;
  --color-card-foreground: #E2E8F0; --color-muted: #27273B; --color-muted-foreground: #94A3B8;
  --color-border: #4C1D95; --color-destructive: #EF4444; --color-ring: #7C3AED;
  --space-xs:4px;--space-sm:8px;--space-md:16px;--space-lg:24px;--space-xl:32px;--space-2xl:48px;
}
[data-testid="stAppViewContainer"] { background: linear-gradient(135deg,#0F0F23 0%,#1E1C35 40%,#0F0F23 100%); color:var(--color-foreground); font-family:'Chakra Petch',sans-serif; }
[data-testid="stSidebar"] { background:rgba(15,15,35,0.85); border-right:1px solid var(--color-border); }
h1,h2,h3,h4,h5,h6,.section-title { font-family:'Russo One',sans-serif; color:var(--color-foreground); letter-spacing:0.02em; }
.glass-card, .game-card { background: var(--color-card); border:1px solid var(--color-border); border-radius:12px; padding:var(--space-md); margin:var(--space-sm) 0; transition: all 200ms ease; cursor:pointer; box-shadow:0 4px 6px rgba(0,0,0,0.1); }
.glass-card:hover, .game-card:hover { box-shadow:0 10px 15px rgba(0,0,0,0.15); transform:translateY(-2px); }
.section-title { font-size:1.6rem; font-weight:700; margin-bottom:4px; }
.section-subtitle { color:var(--color-muted-foreground); font-size:0.9rem; margin-bottom:18px; }
.stat-chip { display:inline-block; background:rgba(124,58,237,0.15); border:1px solid rgba(124,58,237,0.3); border-radius:20px; padding:3px 12px; font-size:0.78rem; color:var(--color-secondary); margin:2px 4px 2px 0; transition:all 150ms ease; }
.stat-chip-green { background:rgba(16,185,129,0.15); border-color:rgba(16,185,129,0.3); color:#6ee7b7; }
.stat-chip-purple { background:rgba(167,139,250,0.15); border-color:rgba(167,139,250,0.3); color:var(--color-secondary); }
.stat-chip-amber { background:rgba(244,63,94,0.15); border-color:rgba(244,63,94,0.3); color:#fca5a5; }
.price-badge { background:linear-gradient(135deg,var(--color-primary),var(--color-accent)); border-radius:8px; padding:4px 12px; font-weight:700; font-size:0.9rem; color:#fff; display:inline-block; }
.price-free { background:linear-gradient(135deg,#065f46,#047857); }
.rating-bar-wrap { background:rgba(255,255,255,0.07); border-radius:4px; height:6px; overflow:hidden; margin:4px 0; }
.rating-bar-fill { height:100%; border-radius:4px; }
.hero-banner { background:linear-gradient(135deg,rgba(124,58,237,0.25),rgba(244,63,94,0.18)); border:1px solid var(--color-border); border-radius:24px; padding:var(--space-2xl) var(--space-2xl); margin-bottom:var(--space-lg); box-shadow:0 20px 40px rgba(124,58,237,0.15); position:relative; overflow:hidden; }
.hero-banner::before { content:""; position:absolute; inset:0; background:radial-gradient(circle at 20% 30%, rgba(167,139,250,0.15), transparent 60%); pointer-events:none; }
.game-card { position:relative; overflow:hidden; }
.game-card::after { content:""; position:absolute; top:0; right:0; width:80px; height:80px; background:radial-gradient(circle, rgba(244,63,94,0.12), transparent 70%); pointer-events:none; }
.game-card img { transition: transform 300ms ease; }
.game-card:hover img { transform: scale(1.05); }
.price-badge { box-shadow:0 2px 8px rgba(124,58,237,0.3); }
.stat-chip:hover { transform:translateY(-1px); }
.match-score { text-shadow:0 0 12px rgba(52,211,153,0.4); }
.gradient-divider { height:2px; }
.section-title { background:linear-gradient(90deg,var(--color-foreground),var(--color-secondary)); -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent; }
[data-testid="stMetric"] { background:var(--color-card); border:1px solid var(--color-border); border-radius:12px; padding:var(--space-md); }
[data-testid="stMetricValue"] { color:var(--color-accent); font-family:'Russo One',sans-serif; }
[data-testid="stMetricLabel"] { color:var(--color-muted-foreground); }
.stTabs [data-baseweb="tab-list"] { gap:8px; }
.stTabs [data-baseweb="tab"] { background:var(--color-card); border-radius:8px; padding:8px 16px; border:1px solid var(--color-border); }
.stTabs [aria-selected="true"] { background:linear-gradient(135deg,var(--color-primary),var(--color-accent)); color:#fff; border:none; }
[data-testid="stSidebar"] .stSelectbox, [data-testid="stSidebar"] .stSlider { margin-bottom:var(--space-md); }
.hero-banner h1 { font-size:2.2rem; }
.match-score { font-size:1.3rem; font-weight:800; color:#34d399; }
.gradient-divider { height:1px; background:linear-gradient(90deg,transparent,var(--color-border),transparent); margin:var(--space-lg) 0; }
@media (prefers-reduced-motion: reduce) { .glass-card,.game-card,.stat-chip { transition:none; } }
@keyframes neonPulse { 0%,100% { box-shadow:0 0 8px rgba(124,58,237,0.4); } 50% { box-shadow:0 0 20px rgba(244,63,94,0.6); } }
@keyframes scanline { 0% { transform:translateY(-100%); } 100% { transform:translateY(100%); } }
@keyframes shimmer { 0% { background-position:-200% 0; } 100% { background-position:200% 0; } }
.hero-banner { animation: neonPulse 4s ease-in-out infinite; }
.hero-banner::after { content:""; position:absolute; inset:0; background:linear-gradient(180deg,transparent,rgba(255,255,255,0.03),transparent); animation:scanline 6s linear infinite; pointer-events:none; }
.hero-banner h1 { background:linear-gradient(90deg,#fff,#A78BFA,#F43F5E); -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent; }
.price-badge { animation:shimmer 3s linear infinite; background-size:200% 100%; background-image:linear-gradient(90deg,#7C3AED,#F43F5E,#7C3AED); }
.game-card { border-image:linear-gradient(135deg,#7C3AED,#F43F5E) 1; }
.game-card:hover { border-color:#F43F5E; box-shadow:0 0 24px rgba(244,63,94,0.35), 0 10px 20px rgba(0,0,0,0.4); }
.rating-bar-fill { background:linear-gradient(90deg,#7C3AED,#F43F5E); box-shadow:0 0 6px rgba(244,63,94,0.5); }
.match-score { background:linear-gradient(90deg,#34d399,#A78BFA); -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent; }
.gradient-divider { background:linear-gradient(90deg,transparent,#7C3AED,#F43F5E,#7C3AED,transparent); }
.stTabs [aria-selected="true"] { animation:neonPulse 2s ease-in-out infinite; }
[data-testid="stMetric"] { box-shadow:inset 0 0 0 1px rgba(124,58,237,0.2), 0 4px 12px rgba(0,0,0,0.3); }
[data-testid="stMetricValue"] { text-shadow:0 0 12px rgba(244,63,94,0.4); }
[data-testid="stSidebar"] { background:linear-gradient(180deg,rgba(15,15,35,0.95),rgba(30,28,53,0.95)); }
.stButton > button { background:linear-gradient(135deg,#7C3AED,#F43F5E); color:#fff; border:none; border-radius:8px; font-family:'Russo One',sans-serif; letter-spacing:0.05em; text-transform:uppercase; box-shadow:0 4px 12px rgba(124,58,237,0.4); transition:all 200ms ease; }
.stButton > button:hover { transform:translateY(-2px); box-shadow:0 6px 18px rgba(244,63,94,0.5); }
[data-testid="stExpander"] { border:1px solid var(--color-border); border-radius:12px; background:var(--color-card); }
</style>
""", unsafe_allow_html=True)


CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1"),
    xaxis=dict(gridcolor="rgba(100,180,255,0.1)", linecolor="rgba(100,180,255,0.2)"),
    yaxis=dict(gridcolor="rgba(100,180,255,0.1)", linecolor="rgba(100,180,255,0.2)"),
    margin=dict(l=40, r=20, t=40, b=40),
)


def render_dna_chart(row):
    values = [1.0 if c.lower() in str(row["genres"]).lower() else 0.2 for c in DNA_CATEGORIES]
    fig = go.Figure(go.Scatterpolar(
        r=values + [values[0]], theta=DNA_CATEGORIES + [DNA_CATEGORIES[0]],
        fill="toself", fillcolor="rgba(59,130,246,0.2)",
        line=dict(color="#60a5fa", width=2), marker=dict(color="#60a5fa", size=7),
        name=str(row["name"])[:30]))
    fig.update_layout(polar=dict(bgcolor="rgba(255,255,255,0.02)",
        radialaxis=dict(visible=True, range=[0, 1], tickfont=dict(color="#94a3b8", size=10),
                       gridcolor="rgba(100,180,255,0.15)"),
        angularaxis=dict(tickfont=dict(color="#cbd5e1", size=11))), paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", margin=dict(l=50, r=50, t=40, b=40), height=340, showlegend=False)
    return fig


def _sanitize(text: str) -> str:
    """Sanitize text for safe HTML interpolation — strips script/style tags and escapes."""
    return bleach.clean(text, tags=[], attributes={}, strip=True)


def render_game_card(row, show_recommend_btn=False, key_prefix=""):
    price_label = "FREE" if row["price_inr"] == 0 else f"₹{row['price_inr']:.0f}"
    price_class = "price-free" if row["price_inr"] == 0 else ""
    rating_color = "#34d399" if row["rating_pct"] >= 80 else "#fbbf24" if row["rating_pct"] >= 60 else "#f87171"
    img_url = get_game_image(int(row["appid"]))
    safe_name = _sanitize(row["name"])
    safe_genres = _sanitize(str(row["genres"]))
    st.markdown(f"""
    <div class="game-card">
        <img src="{img_url}" style="width:100%;border-radius:10px;margin-bottom:10px;object-fit:cover;max-height:130px;" />
        <div style="font-size:1rem;font-weight:700;color:#e2e8f0;margin-bottom:6px;">{safe_name}</div>
        <div style="font-size:0.75rem;color:#94a3b8;margin-bottom:8px;">{safe_genres}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <span class="price-badge {price_class}">{price_label}</span>
            <span style="font-size:0.78rem;color:{rating_color};font-weight:600;">{row['rating_pct']:.1f}%</span>
        </div>
        <div class="rating-bar-wrap"><div class="rating-bar-fill" style="width:{row['rating_pct']}%;background:{rating_color};"></div></div>
        <div style="margin-top:8px;">
            <span class="stat-chip">⏱ {int(row['average_playtime'])} min</span>
            <span class="stat-chip stat-chip-green">👍 {int(row['positive_ratings']):,}</span>
        </div>
    </div>""", unsafe_allow_html=True)
    if show_recommend_btn:
        if st.button("🔍 Recommend Similar", key=f"{key_prefix}_rec_{int(row['appid'])}"):
            st.session_state["recommend_game"] = row["name"]
            st.session_state["show_recommendations"] = True


def render_rec_card(row, match_score):
    img_url = get_game_image(int(row["appid"]))
    price_label = "FREE" if row["price_inr"] == 0 else f"₹{row['price_inr']:.0f}"
    safe_name = _sanitize(row["name"])
    safe_genres = _sanitize(str(row["genres"]))
    st.markdown(f"""
    <div class="glass-card" style="display:flex;gap:14px;align-items:center;">
        <img src="{img_url}" style="width:120px;height:60px;object-fit:cover;border-radius:8px;flex-shrink:0;" />
        <div style="flex:1;min-width:0;">
            <div style="font-weight:700;color:#e2e8f0;font-size:0.95rem;">{safe_name}</div>
            <div style="font-size:0.73rem;color:#94a3b8;margin:2px 0;">{safe_genres}</div>
            <div style="display:flex;gap:8px;align-items:center;margin-top:4px;">
                <span class="stat-chip">⭐ {row['rating_pct']:.1f}%</span>
                <span class="price-badge" style="font-size:0.75rem;padding:2px 8px;">{price_label}</span>
            </div>
        </div>
        <div style="text-align:center;flex-shrink:0;">
            <div class="match-score">{match_score:.0f}%</div>
            <div style="font-size:0.68rem;color:#94a3b8;">match</div>
        </div>
    </div>""", unsafe_allow_html=True)


def main():
    with st.spinner("Loading game data..."):
        df = load_data()

    all_genres = get_all_genres(df)

    if "recommend_game" not in st.session_state:
        st.session_state["recommend_game"] = None
    if "show_recommendations" not in st.session_state:
        st.session_state["show_recommendations"] = False

    with st.sidebar:
        st.markdown("**🎯 Genre**")
        genre_filter = st.selectbox("Genre", ["All"] + all_genres, label_visibility="collapsed")
        st.markdown("**🕹️ Player Style**")
        player_style = st.selectbox("Player Style", PLAYER_STYLES, label_visibility="collapsed")
        st.markdown("**💰 Price Range (₹)**")
        max_price_inr = int(df["price_inr"].max()) + 1 if not df.empty else 1
        price_range = st.slider("Price (INR)", 0, max_price_inr, (0, max_price_inr), step=100, label_visibility="collapsed")
        st.markdown("**⭐ Minimum Positive Ratings**")
        min_ratings = st.slider("Min Ratings", 0, int(df["positive_ratings"].max()) if not df.empty else 0, 1000, step=500, label_visibility="collapsed")
        st.markdown("**🔧 Options**")
        free_only = st.checkbox("Free-to-Play Only", value=False)
        st.markdown("**📊 Sort By**")
        sort_by = st.selectbox("Sort By", SORT_OPTIONS, label_visibility="collapsed")
        st.markdown("**🔎 Search Game**")
        game_names = sorted(df["name"].tolist())
        search_game = st.selectbox("Search Game", ["— Select a game —"] + game_names, label_visibility="collapsed")

    filtered_df = apply_filters(df, genre_filter, player_style, price_range, min_ratings, free_only, sort_by)

    safe_hero_title = _sanitize("Discover Your Next Favorite Game")
    safe_hero_sub = _sanitize(f"Explore {len(filtered_df):,} games · Smart recommendations · Deep analytics")
    st.markdown(f"""
    <div class="hero-banner">
        <div style="font-size:2.2rem;font-weight:900;color:#e2e8f0;">{safe_hero_title}</div>
        <div style="color:#94a3b8;font-size:0.95rem;">{safe_hero_sub}</div>
    </div>""", unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Games Found", f"{len(filtered_df):,}")
    with m2:
        avg_rating = filtered_df["rating_pct"].mean() if not filtered_df.empty else 0
        st.metric("Avg Rating", f"{avg_rating:.1f}%")
    with m3:
        free_count = int((filtered_df["price_inr"] == 0).sum())
        st.metric("Free Games", f"{free_count:,}")
    with m4:
        avg_playtime = int(filtered_df["average_playtime"].mean()) if not filtered_df.empty else 0
        st.metric("Avg Playtime", f"{avg_playtime:,} min")

    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)

    # Game detail
    if search_game and search_game != "— Select a game —":
        game_row = df[df["name"] == search_game]
        if not game_row.empty:
            game_data = game_row.iloc[0]
            safe_name = _sanitize(game_data["name"])
            st.markdown(f'<div class="section-title">🎯 {safe_name}</div>', unsafe_allow_html=True)
            col_img, col_desc, col_dna = st.columns([1.4, 2, 1.6])
            with col_img:
                st.image(get_game_image(int(game_data["appid"])), use_container_width=True)
                safe_price = "FREE" if game_data["price_inr"]==0 else f"₹{game_data['price_inr']:.0f}"
                safe_price_class = "price-free" if game_data["price_inr"]==0 else ""
                st.markdown(f'<span class="price-badge {safe_price_class}">{safe_price}</span>', unsafe_allow_html=True)
            with col_desc:
                for g in str(game_data["genres"]).split(";"):
                    safe_g = _sanitize(g.strip())
                    st.markdown(f'<span class="stat-chip stat-chip-purple">{safe_g}</span>', unsafe_allow_html=True)
                st.markdown(generate_description(game_data))
            with col_dna:
                st.plotly_chart(render_dna_chart(game_data), use_container_width=True, config={"displayModeBar": False})
            if st.button(f"🤖 Recommend Games Similar to {game_data['name'][:35]}"):
                st.session_state["recommend_game"] = game_data["name"]
                st.session_state["show_recommendations"] = True

    # Recommendations panel
    if st.session_state.get("show_recommendations") and st.session_state.get("recommend_game"):
        rec_game = st.session_state["recommend_game"]
        st.markdown(f'<div class="section-title">🤖 Games Similar to "{rec_game}"</div>', unsafe_allow_html=True)
        recs = compute_recommendations(df, rec_game)
        if recs.empty:
            st.info("No recommendations found.")
        else:
            for _, rec_row in recs.iterrows():
                render_rec_card(rec_row, rec_row["match_score"])
        if st.button("✕ Close Recommendations"):
            st.session_state["show_recommendations"] = False
            st.rerun()

    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)

    # Browser tabs
    st.markdown('<div class="section-title">🕹️ Game Browser</div>', unsafe_allow_html=True)
    tab_popular, tab_trending, tab_gems = st.tabs(["🔥 Popular", "📈 Trending", "💎 Hidden Gems"])

    def render_game_grid(games_df, tab_key):
        if games_df.empty:
            st.info("No games match current filters.")
            return
        cols_per_row = 4
        for i in range(0, len(games_df), cols_per_row):
            chunk = games_df.iloc[i:i + cols_per_row]
            cols = st.columns(cols_per_row)
            for col, (_, game) in zip(cols, chunk.iterrows()):
                with col:
                    render_game_card(game, show_recommend_btn=True, key_prefix=tab_key)

    with tab_popular:
        render_game_grid(get_popular(filtered_df), "pop")
    with tab_trending:
        render_game_grid(get_trending(filtered_df), "trend")
    with tab_gems:
        render_game_grid(get_hidden_gems(filtered_df), "gems")

    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)

    # Similarity map
    st.markdown('<div class="section-title">🗺️ Game Similarity Map</div>', unsafe_allow_html=True)
    if len(filtered_df) >= 5:
        coords = compute_pca(filtered_df)
        pca_df = filtered_df.copy()
        pca_df["pca_x"] = coords[:, 0]
        pca_df["pca_y"] = coords[:, 1]
        primary_genre = pca_df["genres"].astype(str).str.split(";").str[0].str.strip()
        fig_pca = px.scatter(pca_df, x="pca_x", y="pca_y", color=primary_genre,
                             hover_name="name", size="positive_ratings", size_max=28)
        fig_pca.update_layout(**CHART_LAYOUT, height=480)
        st.plotly_chart(fig_pca, use_container_width=True, config={"displayModeBar": False})
    else:
        st.info("Apply broader filters to see the similarity map (need at least 5 games).")

    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)

    # Analytics
    st.markdown('<div class="section-title">📊 Analytics Dashboard</div>', unsafe_allow_html=True)
    dash_df = filtered_df if not filtered_df.empty else df
    ch1, ch2 = st.columns(2)
    with ch1:
        paid = dash_df[dash_df["price_inr"] > 0]
        fig_price = px.histogram(paid, x="price_inr", nbins=30, title="Price Distribution (₹)")
        fig_price.update_layout(**CHART_LAYOUT, height=340, title_font_color="#e2e8f0")
        st.plotly_chart(fig_price, use_container_width=True, config={"displayModeBar": False})
    with ch2:
        fig_rating = px.histogram(dash_df, x="rating_pct", nbins=20, title="Rating Distribution (%)")
        fig_rating.update_layout(**CHART_LAYOUT, height=340, title_font_color="#e2e8f0")
        st.plotly_chart(fig_rating, use_container_width=True, config={"displayModeBar": False})
    # Altair interactive chart
    st.markdown('<div class="section-title">📈 Altair Interactive: Genre vs Avg Rating</div>', unsafe_allow_html=True)
    genre_agg = dash_df.assign(primary=dash_df["genres"].astype(str).str.split(";").str[0].str.strip()).groupby("primary", as_index=False).agg(avg_rating=("rating_pct","mean"), count=("name","size"))
    chart = alt.Chart(genre_agg).mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6).encode(
        x=alt.X("primary:N", title="Genre", sort="-y"),
        y=alt.Y("avg_rating:Q", title="Avg Rating %"),
        color=alt.Color("avg_rating:Q", scale=alt.Scale(scheme="magma")),
        tooltip=["primary","avg_rating","count"],
    ).properties(height=320).interactive()
    st.altair_chart(chart, use_container_width=True)

    # Raw data
    with st.expander("📋 Raw Data Explorer"):
        display_cols = ["name", "genres", "price_inr", "positive_ratings", "negative_ratings", "rating_pct", "average_playtime"]
        show_df = filtered_df[display_cols].rename(columns={"name": "Name", "genres": "Genres", "price_inr": "Price (₹)", "positive_ratings": "Positive", "negative_ratings": "Negative", "rating_pct": "Rating %", "average_playtime": "Avg Playtime (min)"})
        st.dataframe(show_df, use_container_width=True, height=380)
        st.download_button("⬇️ Download CSV", show_df.to_csv(index=False).encode("utf-8"), file_name="steam_filtered.csv", mime="text/csv")


if __name__ == "__main__":
    main()
