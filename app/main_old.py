import streamlit as st
import json

st.set_page_config(
    page_title="Socio-Environmental Conflict Research Copilot",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');

    :root {
        --forest:   #1c3a2a;
        --earth:    #2d1f14;
        --moss:     #3d5c3a;
        --ochre:    #c9831a;
        --sand:     #e8d9c0;
        --cream:    #f5f0e8;
        --text:     #1a1a14;
        --muted:    #6b6b5a;
        --border:   #d4c9b0;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        background-color: var(--cream) !important;
        color: var(--text);
    }
    [data-testid="stSidebar"] {
        background: var(--forest) !important;
        border-right: 1px solid var(--moss);
    }
    [data-testid="stSidebar"] * { color: var(--sand) !important; }
    [data-testid="stSidebar"] .stMarkdown h2 {
        font-family: 'DM Serif Display', serif !important;
        color: var(--sand) !important;
        font-size: 1.1rem !important;
        letter-spacing: 0.02em;
    }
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
    .hero {
        background: linear-gradient(135deg, var(--forest) 0%, #0f2318 60%, var(--earth) 100%);
        border-radius: 16px;
        padding: 3rem 3.5rem;
        margin-bottom: 2.5rem;
        position: relative;
        overflow: hidden;
    }
    .hero::before {
        content: '';
        position: absolute;
        top: -40px; right: -40px;
        width: 300px; height: 300px;
        background: radial-gradient(circle, rgba(201,131,26,0.15) 0%, transparent 70%);
        border-radius: 50%;
    }
    .hero::after {
        content: '';
        position: absolute;
        bottom: -60px; left: 20%;
        width: 400px; height: 200px;
        background: radial-gradient(ellipse, rgba(61,92,58,0.3) 0%, transparent 70%);
    }
    .hero-eyebrow {
        font-family: 'DM Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: var(--ochre);
        margin-bottom: 0.8rem;
    }
    .hero-title {
        font-family: 'DM Serif Display', serif;
        font-size: 3.2rem;
        line-height: 1.15;
        color: var(--sand);
        margin-bottom: 0.5rem;
    }
    .hero-title em { font-style: italic; color: var(--ochre); }
    .hero-subtitle {
        font-family: 'DM Sans', sans-serif;
        font-size: 1rem;
        color: rgba(232,217,192,0.7);
        font-weight: 300;
        max-width: 540px;
        line-height: 1.6;
        margin-top: 0.8rem;
    }
    .hero-badges {
        display: flex;
        gap: 0.6rem;
        margin-top: 1.8rem;
        flex-wrap: wrap;
    }
    .badge {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 20px;
        padding: 0.3rem 0.9rem;
        font-size: 0.78rem;
        color: var(--sand);
        font-family: 'DM Mono', monospace;
        letter-spacing: 0.05em;
    }
    .stats-row {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin-bottom: 2.5rem;
    }
    .stat-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1.4rem 1.2rem;
        text-align: center;
        border-top: 3px solid var(--ochre);
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }
    .stat-number {
        font-family: 'DM Serif Display', serif;
        font-size: 2.4rem;
        color: var(--forest);
        line-height: 1;
    }
    .stat-label {
        font-size: 0.75rem;
        color: var(--muted);
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-top: 0.4rem;
        font-family: 'DM Mono', monospace;
    }
    .section-title {
        font-family: 'DM Serif Display', serif;
        font-size: 1.5rem;
        color: var(--text);
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid var(--border);
    }
    .features-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1rem;
        margin-bottom: 2.5rem;
    }
    .feature-card {
        background: white;
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 1.4rem 1.6rem;
        border-left: 4px solid var(--forest);
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .feature-icon { font-size: 1.5rem; margin-bottom: 0.5rem; }
    .feature-title {
        font-family: 'DM Serif Display', serif;
        font-size: 1rem;
        color: var(--forest);
        margin-bottom: 0.3rem;
    }
    .feature-desc { color: var(--muted); font-size: 0.85rem; line-height: 1.5; }
    .about-box {
        background: var(--forest);
        border-radius: 12px;
        padding: 2rem 2.5rem;
        color: var(--sand);
    }
    .about-box h3 {
        font-family: 'DM Serif Display', serif;
        font-size: 1.3rem;
        color: var(--ochre);
        margin-bottom: 0.8rem;
    }
    .about-box p {
        font-size: 0.9rem;
        line-height: 1.7;
        color: rgba(232,217,192,0.85);
    }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 2rem !important; }
</style>
""", unsafe_allow_html=True)


def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]


papers = load_catalog()
years = [p["year"] for p in papers]

# â”€â”€ Sidebar â”€â”€
with st.sidebar:
    st.markdown("## 🌿 Research Copilot")
    st.markdown("*Socio-Environmental Conflicts*")
    st.markdown("---")
    st.markdown(f"📊 **{len(papers)} papers** indexed")
    st.markdown(f"🔢 **752 chunks** in ChromaDB")
    st.markdown(f"📅 **{min(years)}–{max(years)}** coverage")
    st.markdown("---")
    st.markdown("### 🧭 Navigation")
    st.markdown("""
        <a href="/" target="_self" class="nav-btn">ðŸ  Home</a>
        <a href="/Chat" target="_self" class="nav-btn">💬 Chat with Papers</a>
        <a href="/Papers" target="_self" class="nav-btn">📄 Paper Browser</a>
        <a href="/Analytics" target="_self" class="nav-btn">📊 Analytics</a>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🤖 Model")
    st.markdown("`gpt-4o-mini`")
    st.markdown("`text-embedding-3-small`")
    st.markdown("`ChromaDB` vector store")

# â”€â”€ Hero â”€â”€
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">🌿 AI Research Assistant &nbsp;·&nbsp; RAG Pipeline &nbsp;·&nbsp; GPT-4</div>
    <div class="hero-title">Socio-Environmental<br>Conflict <em>Research Copilot</em></div>
    <div class="hero-subtitle">
        An AI-powered assistant that helps you navigate, question, and synthesize
        academic literature on socio-environmental conflicts across Latin America and beyond.
    </div>
    <div class="hero-badges">
        <span class="badge">20 Papers</span>
        <span class="badge">752 Chunks</span>
        <span class="badge">4 Prompt Strategies</span>
        <span class="badge">APA Citations</span>
        <span class="badge">Vector Search</span>
    </div>
</div>
""", unsafe_allow_html=True)

# â”€â”€ Stats â”€â”€
st.markdown("""
<div class="stats-row">
    <div class="stat-card">
        <div class="stat-number">20</div>
        <div class="stat-label">Papers Indexed</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">752</div>
        <div class="stat-label">Vector Chunks</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">4</div>
        <div class="stat-label">Prompt Strategies</div>
    </div>
    <div class="stat-card">
        <div class="stat-number">2013–26</div>
        <div class="stat-label">Year Coverage</div>
    </div>
</div>
""", unsafe_allow_html=True)

# â”€â”€ Features â”€â”€
st.markdown('<div class="section-title">What can you do?</div>', unsafe_allow_html=True)
st.markdown("""
<div class="features-grid">
    <div class="feature-card">
        <div class="feature-icon">💬</div>
        <div class="feature-title">Chat with your Papers</div>
        <div class="feature-desc">Ask complex questions and receive grounded answers with APA-format citations drawn directly from your 20 indexed papers.</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">📄</div>
        <div class="feature-title">Browse the Collection</div>
        <div class="feature-desc">Search and filter your paper collection by title, author, year, journal, or topic keyword.</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Analytics Dashboard</div>
        <div class="feature-desc">Visualize your collection — papers by year, topic distributions, journal coverage, and keyword frequency.</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🎯</div>
        <div class="feature-title">4 Prompt Strategies</div>
        <div class="feature-desc">Switch between Delimiters, JSON Output, Few-Shot, and Chain-of-Thought to compare how each strategy affects response quality.</div>
    </div>
</div>
""", unsafe_allow_html=True)

# â”€â”€ About â”€â”€
st.markdown("""
<div class="about-box">
    <h3>About this Project</h3>
    <p>
        This Research Copilot was built as part of an academic AI systems project. It implements a full
        Retrieval-Augmented Generation (RAG) pipeline: 20 peer-reviewed papers on socio-environmental conflicts
        were ingested, chunked into 752 semantic units, embedded using OpenAI's
        <code>text-embedding-3-small</code> model, and stored in a ChromaDB vector database.
        When you ask a question, the system retrieves the most relevant chunks and passes them to
        GPT-4 alongside one of four carefully engineered prompt strategies to generate a grounded,
        cited academic response.
    </p>
</div>
""", unsafe_allow_html=True) 
