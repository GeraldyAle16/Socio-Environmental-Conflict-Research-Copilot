import streamlit as st
import json

st.set_page_config(
    page_title="Papers — Research Copilot",
    page_icon="📄",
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
    }
    .nav-btn:hover { background: #c9831a !important; }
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
    .paper-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1.3rem 1.6rem;
        margin-bottom: 1rem;
        border-left: 5px solid var(--forest);
        box-shadow: 0 1px 4px rgba(0,0,0,0.05);
        transition: box-shadow 0.2s;
    }
    .paper-card:hover { box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
    .paper-id {
        font-family: 'DM Mono', monospace;
        font-size: 0.68rem;
        color: var(--ochre);
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 0.3rem;
    }
    .paper-title {
        font-family: 'DM Serif Display', serif;
        font-size: 1.05rem;
        color: var(--forest);
        line-height: 1.3;
        margin-bottom: 0.3rem;
    }
    .paper-authors {
        font-size: 0.83rem;
        color: var(--muted);
        margin-bottom: 0.2rem;
    }
    .paper-meta {
        font-family: 'DM Mono', monospace;
        font-size: 0.75rem;
        color: #a0998a;
        margin-bottom: 0.6rem;
    }
    .keyword-tag {
        display: inline-block;
        background: #eef2ee;
        color: var(--forest);
        border: 1px solid #c8d8c8;
        border-radius: 20px;
        padding: 0.15rem 0.6rem;
        font-size: 0.72rem;
        margin: 0.15rem;
        font-family: 'DM Sans', sans-serif;
    }
    .abstract-text {
        font-size: 0.85rem;
        color: #4a5568;
        line-height: 1.65;
        margin-top: 0.5rem;
    }
    .results-count {
        font-family: 'DM Mono', monospace;
        font-size: 0.8rem;
        color: var(--muted);
        margin-bottom: 1.2rem;
        padding: 0.5rem 1rem;
        background: white;
        border: 1px solid var(--border);
        border-radius: 8px;
        display: inline-block;
    }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 1.5rem !important; }
</style>
""", unsafe_allow_html=True)


def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]


papers = load_catalog()

# ── Sidebar filters ──
with st.sidebar:
    st.markdown("## 🌿 Research Copilot")
    st.markdown("*Socio-Environmental Conflicts*")
    st.markdown("---")
    st.markdown("### 🔍 Filters")

    search_query = st.text_input("Search title or author:", "")

    all_years = sorted(set(p["year"] for p in papers))
    selected_years = st.multiselect("📅 Year:", all_years)

    all_keywords = sorted(set(kw for p in papers for kw in p.get("keywords", [])))
    selected_keywords = st.multiselect("🏷 Topic:", all_keywords)

    all_journals = sorted(set(p.get("journal", "") for p in papers))
    selected_journals = st.multiselect("📰 Journal:", all_journals)

    st.markdown("---")
    st.markdown("### 🗺 Navigation")
    st.markdown("""
        <a href="/" target="_self" class="nav-btn">🏠 Home</a>
        <a href="/1_Chat" target="_self" class="nav-btn">💬 Chat with Papers</a>
        <a href="/2_Papers" target="_self" class="nav-btn">📄 Paper Browser</a>
        <a href="/3_Analytics" target="_self" class="nav-btn">📊 Analytics</a>
    """, unsafe_allow_html=True)

# ── Filter logic ──
filtered = papers
if search_query:
    q = search_query.lower()
    filtered = [p for p in filtered if
                q in p["title"].lower() or
                any(q in a.lower() for a in p["authors"])]
if selected_years:
    filtered = [p for p in filtered if p["year"] in selected_years]
if selected_keywords:
    filtered = [p for p in filtered if
                any(kw in p.get("keywords", []) for kw in selected_keywords)]
if selected_journals:
    filtered = [p for p in filtered if p.get("journal", "") in selected_journals]

# ── Header ──
st.markdown(f"""
<div class="page-header">
    <div class="page-header-eyebrow">📄 Paper Collection</div>
    <div class="page-header-title">Browse the Papers</div>
    <div class="page-header-sub">{len(papers)} papers indexed · Search, filter, and explore your collection</div>
</div>
""", unsafe_allow_html=True)

st.markdown(f'<div class="results-count">📋 Showing {len(filtered)} of {len(papers)} papers</div>', unsafe_allow_html=True)

# ── Paper cards ──
for paper in filtered:
    keywords_html = "".join([
        f'<span class="keyword-tag">{kw}</span>'
        for kw in paper.get("keywords", [])
    ])

    st.markdown(f"""
    <div class="paper-card">
        <div class="paper-id">{paper['id']}</div>
        <div class="paper-title">{paper['title']}</div>
        <div class="paper-authors">👤 {', '.join(paper['authors'])}</div>
        <div class="paper-meta">📅 {paper['year']} &nbsp;·&nbsp; 📰 {paper.get('journal', 'N/A')} &nbsp;·&nbsp; DOI: {paper.get('doi', 'N/A')}</div>
        <div>{keywords_html}</div>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("📖 View abstract"):
        st.markdown(f'<div class="abstract-text">{paper.get("abstract", "No abstract available.")}</div>',
                    unsafe_allow_html=True)