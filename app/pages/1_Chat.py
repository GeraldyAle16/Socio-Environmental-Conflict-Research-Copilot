import streamlit as st
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from src.rag_pipeline import RAGPipeline

st.set_page_config(
    page_title="Chat — Research Copilot",
    page_icon="💬",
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
    .citation-box {
        background: white;
        border: 1px solid var(--border);
        border-left: 4px solid var(--ochre);
        border-radius: 0 8px 8px 0;
        padding: 0.9rem 1.1rem;
        margin: 0.5rem 0;
    }
    .citation-title {
        font-family: 'DM Serif Display', serif;
        font-size: 0.92rem;
        color: var(--forest);
        margin-bottom: 0.2rem;
    }
    .citation-meta {
        font-size: 0.78rem;
        color: var(--muted);
        font-family: 'DM Mono', monospace;
    }
    .citation-score {
        display: inline-block;
        background: var(--ochre);
        color: white;
        border-radius: 10px;
        padding: 0.1rem 0.5rem;
        font-size: 0.7rem;
        font-family: 'DM Mono', monospace;
        margin-top: 0.3rem;
    }
    .citation-text {
        font-size: 0.8rem;
        color: #4a5568;
        margin-top: 0.5rem;
        line-height: 1.5;
        font-style: italic;
        border-top: 1px solid var(--border);
        padding-top: 0.5rem;
    }
    .strategy-info {
        background: white;
        border: 1px solid var(--border);
        border-radius: 8px;
        padding: 0.7rem 1rem;
        font-size: 0.8rem;
        color: var(--muted);
        margin-bottom: 1rem;
        font-family: 'DM Mono', monospace;
    }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 1.5rem !important; }
</style>
""", unsafe_allow_html=True)


def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]


# ── Session state ──
if "messages" not in st.session_state:
    st.session_state.messages = []
if "rag_pipeline" not in st.session_state:
    with st.spinner("⚙️ Loading RAG pipeline..."):
        st.session_state.rag_pipeline = RAGPipeline()
if "query_count" not in st.session_state:
    st.session_state.query_count = 0

papers = load_catalog()

# ── Sidebar ──
with st.sidebar:
    st.markdown("## 🌿 Research Copilot")
    st.markdown("*Socio-Environmental Conflicts*")
    st.markdown("---")

    strategy_map = {
        "V1 — Delimiters": "v1",
        "V2 — JSON Output": "v2",
        "V3 — Few-Shot": "v3",
        "V4 — Chain-of-Thought": "v4"
    }
    selected_label = st.selectbox("🎯 Prompt Strategy:", list(strategy_map.keys()))
    selected_strategy = strategy_map[selected_label]

    n_results = st.slider("📦 Chunks to retrieve:", 2, 10, 5)

    paper_titles = ["All papers"] + [p["title"][:45] + "..." for p in papers]
    selected_paper = st.selectbox("📄 Filter by paper:", paper_titles)

    st.markdown("---")
    st.markdown(f"🔢 **Queries:** {st.session_state.query_count}")

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.query_count = 0
        st.rerun()

    st.markdown("---")
    st.markdown("### 🗺 Navigation")
    st.markdown("""
        <a href="/" target="_self" class="nav-btn">🏠 Home</a>
        <a href="/1_Chat" target="_self" class="nav-btn">💬 Chat with Papers</a>
        <a href="/2_Papers" target="_self" class="nav-btn">📄 Paper Browser</a>
        <a href="/3_Analytics" target="_self" class="nav-btn">📊 Analytics</a>
    """, unsafe_allow_html=True)

# ── Header ──
st.markdown(f"""
<div class="page-header">
    <div class="page-header-eyebrow">💬 Interactive Chat</div>
    <div class="page-header-title">Chat with your Papers</div>
    <div class="page-header-sub">Using strategy: {selected_label} &nbsp;·&nbsp; Retrieving top {n_results} chunks</div>
</div>
""", unsafe_allow_html=True)

# ── Strategy hint ──
strategy_hints = {
    "v1": "📌 V1 Delimiters — Direct, rule-based answers with APA citations.",
    "v2": "📋 V2 JSON Output — Structured response with confidence score and related topics.",
    "v3": "📚 V3 Few-Shot — Consistent academic formatting based on examples.",
    "v4": "🧠 V4 Chain-of-Thought — Step-by-step reasoning for complex questions."
}
st.markdown(f'<div class="strategy-info">{strategy_hints[selected_strategy]}</div>', unsafe_allow_html=True)

# ── Chat history ──
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "chunks" in message and message["chunks"]:
            with st.expander(f"📎 {len(message['chunks'])} sources used"):
                for chunk in message["chunks"]:
                    meta = chunk["metadata"]
                    st.markdown(f"""
                    <div class="citation-box">
                        <div class="citation-title">{meta.get('paper_title', 'Unknown')}</div>
                        <div class="citation-meta">{meta.get('authors', '')} · {meta.get('year', '')}</div>
                        <div class="citation-score">relevance {chunk['similarity_score']:.2%}</div>
                        <div class="citation-text">"{chunk['text'][:220]}..."</div>
                    </div>""", unsafe_allow_html=True)

# ── Input ──
if prompt := st.chat_input("Ask a question about socio-environmental conflicts..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🔍 Searching papers and generating response..."):
            filter_papers = None
            if selected_paper != "All papers":
                paper_obj = next(
                    (p for p in papers if p["title"][:45] + "..." == selected_paper), None
                )
                if paper_obj:
                    filter_papers = [paper_obj["id"]]

            st.session_state.rag_pipeline.n_results = n_results
            answer, chunks = st.session_state.rag_pipeline.query(
                question=prompt,
                strategy=selected_strategy,
                filter_papers=filter_papers
            )

        st.markdown(answer)

        if chunks:
            with st.expander(f"📎 {len(chunks)} sources used"):
                for chunk in chunks:
                    meta = chunk["metadata"]
                    st.markdown(f"""
                    <div class="citation-box">
                        <div class="citation-title">{meta.get('paper_title', 'Unknown')}</div>
                        <div class="citation-meta">{meta.get('authors', '')} · {meta.get('year', '')}</div>
                        <div class="citation-score">relevance {chunk['similarity_score']:.2%}</div>
                        <div class="citation-text">"{chunk['text'][:220]}..."</div>
                    </div>""", unsafe_allow_html=True)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "chunks": chunks
    })
    st.session_state.query_count += 1
    st.rerun()