"""
app.py
------
Streamlit dashboard for the Netflix EDA project.

Run:
    streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sys, os

sys.path.insert(0, os.path.dirname(__file__))
from src.data_loader import load_netflix_data
from src.preprocessing import clean_netflix_data
from src.analysis import get_top_n, yearly_content_trend

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Netflix EDA Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS (Netflix-inspired dark theme) ───────────────────────────────────
st.markdown("""
<style>
    body, .stApp { background-color: #141414; color: #e5e5e5; }
    .metric-card {
        background: #1f1f1f;
        border-radius: 12px;
        padding: 20px 24px;
        border-left: 4px solid #E50914;
        margin-bottom: 12px;
    }
    .metric-label { font-size: 13px; color: #a0a0a0; margin-bottom: 4px; }
    .metric-value { font-size: 28px; font-weight: 700; color: #ffffff; }
    h1, h2, h3 { color: #ffffff !important; }
    .stSidebar { background-color: #1a1a1a !important; }
    .section-title {
        font-size: 18px;
        font-weight: 600;
        color: #E50914;
        border-bottom: 1px solid #333;
        padding-bottom: 6px;
        margin-bottom: 16px;
    }
</style>
""", unsafe_allow_html=True)

NETFLIX_RED  = "#E50914"
DARK_GRAY    = "#564d4d"
PLOTLY_THEME = "plotly_dark"


# ── Data loading (cached) ──────────────────────────────────────────────────────
@st.cache_data(show_spinner="Loading dataset...")
def get_data():
    df = load_netflix_data()
    return clean_netflix_data(df)

df = get_data()


# ── Sidebar filters ────────────────────────────────────────────────────────────
st.sidebar.image(
    "https://upload.wikimedia.org/wikipedia/commons/0/08/Netflix_2015_logo.svg",
    width=160
)
st.sidebar.markdown("## Filters")

content_type = st.sidebar.multiselect(
    "Content Type", options=df["type"].unique().tolist(),
    default=df["type"].unique().tolist()
)

year_min, year_max = int(df["release_year"].min()), int(df["release_year"].max())
year_range = st.sidebar.slider("Release Year Range", year_min, year_max, (2000, year_max))

top_countries = get_top_n(df["country"], n=20).index.tolist()
selected_countries = st.sidebar.multiselect(
    "Country (top 20)", options=top_countries, default=[]
)

# Apply filters
mask = (
    df["type"].isin(content_type) &
    df["release_year"].between(*year_range)
)
if selected_countries:
    country_mask = df["country"].str.contains("|".join(selected_countries), na=False)
    mask &= country_mask

filtered = df[mask].copy()


# ── Header ─────────────────────────────────────────────────────────────────────
st.title("🎬 Netflix Content Intelligence Dashboard")
st.markdown(f"Analysing **{len(filtered):,}** titles · {year_range[0]}–{year_range[1]}")
st.markdown("---")


# ── KPI Metrics ────────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)

metrics = [
    ("Total Titles",       f"{len(filtered):,}",                              col1),
    ("Movies",             f"{(filtered['type']=='Movie').sum():,}",           col2),
    ("TV Shows",           f"{(filtered['type']=='TV Show').sum():,}",         col3),
    ("Countries Covered",  str(filtered['country'].str.split(', ').explode()
                                .nunique()),                                    col4),
]

for label, value, col in metrics:
    col.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("---")


# ── Row 1: Content Type Pie | Ratings Bar ─────────────────────────────────────
st.markdown('<div class="section-title">Content Composition</div>', unsafe_allow_html=True)
c1, c2 = st.columns(2)

with c1:
    type_counts = filtered["type"].value_counts()
    fig_pie = px.pie(
        values=type_counts.values, names=type_counts.index,
        color_discrete_map={"Movie": NETFLIX_RED, "TV Show": DARK_GRAY},
        hole=0.45, template=PLOTLY_THEME,
        title="Movies vs TV Shows"
    )
    fig_pie.update_traces(textinfo="percent+label", textfont_size=14)
    st.plotly_chart(fig_pie, use_container_width=True)

with c2:
    rating_counts = filtered["rating"].value_counts().head(8)
    fig_rating = px.bar(
        x=rating_counts.index, y=rating_counts.values,
        labels={"x": "Rating", "y": "Count"},
        color=rating_counts.values,
        color_continuous_scale="Reds",
        template=PLOTLY_THEME,
        title="Top Ratings Distribution"
    )
    fig_rating.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig_rating, use_container_width=True)


# ── Row 2: Yearly Trend ────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Content Trend Over Time</div>', unsafe_allow_html=True)

yearly = yearly_content_trend(filtered, min_year=year_range[0])
fig_line = px.line(
    yearly, x="release_year", y="count", color="type",
    markers=True,
    color_discrete_map={"Movie": NETFLIX_RED, "TV Show": DARK_GRAY},
    labels={"release_year": "Year", "count": "Number of Titles", "type": "Type"},
    template=PLOTLY_THEME,
    title="Netflix Content Released per Year"
)
fig_line.update_traces(line_width=2.5)
st.plotly_chart(fig_line, use_container_width=True)


# ── Row 3: Top Countries | Top Genres ─────────────────────────────────────────
st.markdown('<div class="section-title">Geography & Genre Breakdown</div>', unsafe_allow_html=True)
c3, c4 = st.columns(2)

with c3:
    country_top = get_top_n(filtered["country"], n=12)
    fig_country = px.bar(
        x=country_top.values, y=country_top.index,
        orientation="h",
        color=country_top.values,
        color_continuous_scale="Reds",
        labels={"x": "Titles", "y": "Country"},
        template=PLOTLY_THEME,
        title="Top 12 Content-Producing Countries"
    )
    fig_country.update_layout(
        yaxis={"categoryorder": "total ascending"},
        coloraxis_showscale=False
    )
    st.plotly_chart(fig_country, use_container_width=True)

with c4:
    genre_top = get_top_n(filtered["listed_in"], n=12)
    fig_genre = px.treemap(
        names=genre_top.index,
        parents=[""] * len(genre_top),
        values=genre_top.values,
        color=genre_top.values,
        color_continuous_scale="Reds",
        template=PLOTLY_THEME,
        title="Top Genres (Treemap)"
    )
    st.plotly_chart(fig_genre, use_container_width=True)


# ── Row 4: Movie Duration | Monthly Additions ──────────────────────────────────
st.markdown('<div class="section-title">Duration & Seasonality</div>', unsafe_allow_html=True)
c5, c6 = st.columns(2)

with c5:
    movies_only = filtered[filtered["type"] == "Movie"].dropna(subset=["duration_min"])
    if len(movies_only) > 0:
        fig_dur = px.histogram(
            movies_only, x="duration_min", nbins=40,
            color_discrete_sequence=[NETFLIX_RED],
            labels={"duration_min": "Duration (min)"},
            template=PLOTLY_THEME,
            title="Movie Duration Distribution"
        )
        median_dur = movies_only["duration_min"].median()
        fig_dur.add_vline(x=median_dur, line_dash="dash", line_color="white",
                          annotation_text=f"Median: {median_dur:.0f} min",
                          annotation_font_color="white")
        st.plotly_chart(fig_dur, use_container_width=True)

with c6:
    if "month_added" in filtered.columns:
        month_order = ["January","February","March","April","May","June",
                       "July","August","September","October","November","December"]
        month_counts = (
            filtered["month_added"]
            .dropna()
            .value_counts()
            .reindex(month_order, fill_value=0)
        )
        fig_month = px.bar(
            x=month_counts.index, y=month_counts.values,
            color=month_counts.values,
            color_continuous_scale="Reds",
            labels={"x": "Month", "y": "Titles Added"},
            template=PLOTLY_THEME,
            title="Titles Added by Month"
        )
        fig_month.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_month, use_container_width=True)


# ── Row 5: Top Directors ───────────────────────────────────────────────────────
st.markdown('<div class="section-title">Top Directors</div>', unsafe_allow_html=True)
director_top = filtered[filtered["director"] != "Unknown"]["director"].value_counts().head(10)
fig_dir = px.bar(
    x=director_top.values, y=director_top.index,
    orientation="h",
    color=director_top.values,
    color_continuous_scale="Reds",
    labels={"x": "Number of Titles", "y": "Director"},
    template=PLOTLY_THEME,
    title="Top 10 Directors on Netflix"
)
fig_dir.update_layout(yaxis={"categoryorder": "total ascending"}, coloraxis_showscale=False)
st.plotly_chart(fig_dir, use_container_width=True)


# ── Raw Data Explorer ──────────────────────────────────────────────────────────
with st.expander("🔍 Explore Raw Data"):
    search = st.text_input("Search by title or director")
    display_df = filtered.copy()
    if search:
        display_df = display_df[
            display_df["title"].str.contains(search, case=False, na=False) |
            display_df["director"].str.contains(search, case=False, na=False)
        ]
    st.dataframe(
        display_df[["title", "type", "release_year", "country", "rating",
                     "duration", "listed_in", "director"]].reset_index(drop=True),
        use_container_width=True, height=350
    )
    st.caption(f"Showing {len(display_df):,} rows")


# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#555; font-size:13px;'>"
    "Built with Streamlit · Pandas · Plotly &nbsp;|&nbsp; "
    "Dataset: Netflix Movies and TV Shows (Kaggle) &nbsp;|&nbsp; "
    "Project 1 / 5 — Data Science Portfolio"
    "</p>",
    unsafe_allow_html=True
)
