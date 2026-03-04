import streamlit as st
import json
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Analytics — Research Copilot",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');

    :root {
        --forest:  #1c3a2a;
        --moss:    #3d5c3a;
        --ochre:   #c9831a;
        --sand:    #e8d9c0;
        --cream:   #f5f0e8;
        --text:    #1a1a14;
        --muted:   #6b6b5a;
        --border:  #d4c9b0;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        background-color: var(--cream) !important;
    }
    [data-testid="stSidebar"] {
        background: var(--forest) !important;
        border-right: 1px solid var(--moss);
    }
    [data-testid="stSidebar"] * { color: var(--sand) !important; }
    [data-testid="stSidebar"] hr { border-color: var(--moss) !important; opacity: 0.5; }
    .page-header {
        background: linear-gradient(135deg, var(--forest) 0%, #0f2318 100%);
        border-radius: 14px;
        padding: 2rem 2.5rem;
        margin-bottom: 1.8rem;
        position: relative;
        overflow: hidden;
    }
    .page-header::after {
        content: '';
        position: absolute;
        top: -30px; right: -30px;
        width: 200px; height: 200px;
        background: radial-gradient(circle, rgba(201,131,26,0.2) 0%, transparent 70%);
        border-radius: 50%;
    }
    .page-header-eyebrow {
        font-family: 'DM Mono', monospace;
        font-size: 0.7rem;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        color: var(--ochre);
        margin-bottom: 0.5rem;
    }
    .page-header-title {
        font-family: 'DM Serif Display', serif;
        font-size: 2rem;
        color: var(--sand);
    }
    .page-header-sub {
        font-size: 0.88rem;
        color: rgba(232,217,192,0.65);
        margin-top: 0.3rem;
        font-weight: 300;
    }
    .metric-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1.3rem;
        text-align: center;
        border-top: 3px solid var(--ochre);
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .metric-number {
        font-family: 'DM Serif Display', serif;
        font-size: 2.2rem;
        color: var(--forest);
        line-height: 1;
    }
    .metric-label {
        font-family: 'DM Mono', monospace;
        font-size: 0.72rem;
        color: var(--muted);
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-top: 0.4rem;
    }
    .chart-container {
        background: white;
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .chart-title {
        font-family: 'DM Serif Display', serif;
        font-size: 1.1rem;
        color: var(--forest);
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid var(--border);
    }
    .paper-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.6rem 0;
        border-bottom: 1px solid var(--border);
        font-size: 0.85rem;
    }
    .paper-row:last-child { border-bottom: none; }
    .paper-row-title { color: var(--text); flex: 1; padding-right: 1rem; }
    .paper-row-year {
        font-family: 'DM Mono', monospace;
        font-size: 0.75rem;
        color: var(--ochre);
        background: #fef3e2;
        padding: 0.2rem 0.5rem;
        border-radius: 6px;
    }
    .nav-btn {
        display: block;
        background: #3d5c3a;
        color: #e8d9c0 !important;
        padding: 0.6rem 1rem;
        border-radius: 8px;
        text-decoration: none;
        font-size: 0.85rem;
        text-align: center;
        margin-bottom: 0.4rem;
        transition: background 0.2s;
    }
    .nav-btn:hover { background: #c9831a !important; }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 1.5rem !important; }
</style>
""", unsafe_allow_html=True)


def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]


papers = load_catalog()
df = pd.DataFrame(papers)

# ── Data for maps ──
publisher_countries = {
    "Environmental Science & Policy": ("United Kingdom", "GBR"),
    "Review of International Political Economy": ("United Kingdom", "GBR"),
    "Forest Policy and Economics": ("Netherlands", "NLD"),
    "Economia Politica": ("Italy", "ITA"),
    "Estudios Gerenciales": ("Colombia", "COL"),
    "Sustainability": ("Switzerland", "CHE"),
    "América Crítica": ("Italy", "ITA"),
    "The Extractive Industries and Society": ("United Kingdom", "GBR"),
    "Society & Natural Resources": ("United States", "USA"),
    "Annual Review of Environment and Resources": ("United States", "USA"),
    "Environmental Politics": ("United Kingdom", "GBR"),
    "Global Environmental Politics": ("United States", "USA"),
    "Socio-Environmental Systems Modelling": ("Netherlands", "NLD"),
    "Journal of Management Studies": ("United Kingdom", "GBR"),
    "Land": ("Switzerland", "CHE"),
    "Global Ecology and Conservation": ("Netherlands", "NLD"),
}

study_countries = [
    {"country": "Ecuador", "iso": "ECU", "papers": 2, "titles": "Buchanan 2013, Mestanza-Ramón 2022"},
    {"country": "Peru", "iso": "PER", "papers": 2, "titles": "Cuya et al. 2021, Gamu & Soendergaard 2024"},
    {"country": "Mexico", "iso": "MEX", "papers": 2, "titles": "Camacho-Garza et al. 2022, Nava 2025"},
    {"country": "Brazil", "iso": "BRA", "papers": 1, "titles": "Gamu & Soendergaard 2024"},
    {"country": "Bolivia", "iso": "BOL", "papers": 1, "titles": "Giglio 2021"},
    {"country": "Chile", "iso": "CHL", "papers": 1, "titles": "Giglio 2021"},
    {"country": "Argentina", "iso": "ARG", "papers": 1, "titles": "Giglio 2021"},
    {"country": "Kenya", "iso": "KEN", "papers": 1, "titles": "Muok et al. 2021"},
    {"country": "Indonesia", "iso": "IDN", "papers": 1, "titles": "Blesia et al. 2026"},
    {"country": "United States", "iso": "USA", "papers": 1, "titles": "Lim et al. 2023"},
    {"country": "Colombia", "iso": "COL", "papers": 1, "titles": "Smart 2020"},
]

# Publisher country counts
pub_counts = {}
for paper in papers:
    journal = paper.get("journal", "")
    if journal in publisher_countries:
        country, iso = publisher_countries[journal]
        pub_counts[iso] = pub_counts.get(iso, {"country": country, "count": 0, "journals": []})
        pub_counts[iso]["count"] += 1
        if journal not in pub_counts[iso]["journals"]:
            pub_counts[iso]["journals"].append(journal)

pub_df = pd.DataFrame([
    {"iso": iso, "country": v["country"], "papers": v["count"], "journals": ", ".join(v["journals"])}
    for iso, v in pub_counts.items()
])

study_df = pd.DataFrame(study_countries)

# ── Sidebar ──
with st.sidebar:
    st.markdown("## 🌿 Research Copilot")
    st.markdown("*Socio-Environmental Conflicts*")
    st.markdown("---")
    st.markdown("### 📊 Analytics")
    st.markdown(f"**{len(papers)}** papers analyzed")
    st.markdown(f"**{df['year'].min()}–{df['year'].max()}** coverage")
    st.markdown("---")
    st.markdown("### 🗺 Navigation")
    st.markdown("""
        <a href="/" target="_self" class="nav-btn">🏠 Home</a>
        <a href="/1_Chat" target="_self" class="nav-btn">💬 Chat</a>
        <a href="/2_Papers" target="_self" class="nav-btn">📄 Papers</a>
        <a href="/3_Analytics" target="_self" class="nav-btn">📊 Analytics</a>
    """, unsafe_allow_html=True)

# ── Header ──
st.markdown("""
<div class="page-header">
    <div class="page-header-eyebrow">📊 Collection Analytics</div>
    <div class="page-header-title">Analytics Dashboard</div>
    <div class="page-header-sub">Visual overview — years, journals, topics, and geographic coverage</div>
</div>
""", unsafe_allow_html=True)

# ── Metrics ──
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number">{len(papers)}</div>
        <div class="metric-label">Total Papers</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number">{df['year'].min()}–{df['year'].max()}</div>
        <div class="metric-label">Year Range</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number">{df['journal'].nunique()}</div>
        <div class="metric-label">Unique Journals</div>
    </div>""", unsafe_allow_html=True)
with col4:
    recent = len(df[df["year"] >= 2020])
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number">{recent}</div>
        <div class="metric-label">Papers 2020+</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── MAP 1: Publisher countries ──
st.markdown('<div class="chart-container">', unsafe_allow_html=True)
st.markdown('<div class="chart-title">🌍 Map 1 — Countries where journals are published</div>', unsafe_allow_html=True)
fig1 = px.choropleth(
    pub_df,
    locations="iso",
    color="papers",
    hover_name="country",
    hover_data={"journals": True, "papers": True, "iso": False},
    color_continuous_scale=["#e8d9c0", "#3d5c3a", "#1c3a2a"],
    labels={"papers": "Papers published"},
)
fig1.update_layout(
    paper_bgcolor="white",
    plot_bgcolor="white",
    geo=dict(showframe=False, showcoastlines=True, bgcolor="white"),
    coloraxis_colorbar=dict(title="Papers", tickfont=dict(size=10)),
    margin=dict(l=0, r=0, t=10, b=0),
    height=400,
)
st.plotly_chart(fig1, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── MAP 2: Study countries ──
st.markdown('<div class="chart-container">', unsafe_allow_html=True)
st.markdown('<div class="chart-title">🗺 Map 2 — Countries studied in the papers</div>', unsafe_allow_html=True)
fig2 = px.choropleth(
    study_df,
    locations="iso",
    color="papers",
    hover_name="country",
    hover_data={"titles": True, "papers": True, "iso": False},
    color_continuous_scale=["#fef3e2", "#c9831a", "#7a4a0a"],
    labels={"papers": "Papers about this country"},
)
fig2.update_layout(
    paper_bgcolor="white",
    plot_bgcolor="white",
    geo=dict(showframe=False, showcoastlines=True, bgcolor="white"),
    coloraxis_colorbar=dict(title="Papers", tickfont=dict(size=10)),
    margin=dict(l=0, r=0, t=10, b=0),
    height=400,
)
st.plotly_chart(fig2, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Charts ──
col1, col2 = st.columns(2)
with col1:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">📅 Papers by Year</div>', unsafe_allow_html=True)
    year_counts = df["year"].value_counts().sort_index()
    st.bar_chart(year_counts, color="#1c3a2a")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown('<div class="chart-title">📰 Papers by Journal</div>', unsafe_allow_html=True)
    journal_counts = df["journal"].value_counts()
    st.bar_chart(journal_counts, color="#c9831a")
    st.markdown('</div>', unsafe_allow_html=True)

# ── Keywords ──
st.markdown('<div class="chart-container">', unsafe_allow_html=True)
st.markdown('<div class="chart-title">🏷 Top 15 Keywords</div>', unsafe_allow_html=True)
all_keywords = [kw for p in papers for kw in p.get("keywords", [])]
kw_series = pd.Series(all_keywords).value_counts().head(15)
st.bar_chart(kw_series, color="#3d5c3a")
st.markdown('</div>', unsafe_allow_html=True)

# ── Paper list ──
st.markdown('<div class="chart-container">', unsafe_allow_html=True)
st.markdown('<div class="chart-title">📋 Full Paper List</div>', unsafe_allow_html=True)
for paper in sorted(papers, key=lambda x: x["year"], reverse=True):
    title_short = paper["title"][:75] + "..." if len(paper["title"]) > 75 else paper["title"]
    authors_short = paper["authors"][0] + (" et al." if len(paper["authors"]) > 1 else "")
    st.markdown(f"""
    <div class="paper-row">
        <div class="paper-row-title">
            <strong>{title_short}</strong><br>
            <span style="color:#6b6b5a; font-size:0.78rem;">{authors_short}</span>
        </div>
        <div class="paper-row-year">{paper['year']}</div>
    </div>
    """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)