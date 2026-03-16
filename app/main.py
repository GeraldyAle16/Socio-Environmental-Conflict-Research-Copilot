import streamlit as st
import json

st.set_page_config(
    page_title="Research Copilot",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]

papers = load_catalog()
years = [p["year"] for p in papers]

# Sidebar
with st.sidebar:
    st.title("Research Copilot")
    st.subheader("Socio-Environmental Conflicts")
    st.markdown("---")
    st.markdown(f"**{len(papers)} papers** indexed")
    st.markdown(f"**752 chunks** in ChromaDB")
    st.markdown(f"**{min(years)} - {max(years)}** coverage")
    st.markdown("---")
    st.markdown("### Navigation")
    st.page_link("main.py", label="Home")
    st.page_link("pages/1_Chat.py", label="Chat with Papers")
    st.page_link("pages/2_Papers.py", label="Paper Browser")
    st.page_link("pages/3_Analytics.py", label="Analytics")
    st.markdown("---")
    st.markdown("### Technical Stack")
    st.markdown("- `gpt-4o-mini`")
    st.markdown("- `text-embedding-3-small`")
    st.markdown("- `ChromaDB`")

# Main Page
st.title("Socio-Environmental Conflict Research Copilot")
st.markdown("Welcome to your AI-powered research assistant. This system helps you navigate, question, and synthesize academic literature on socio-environmental conflicts.")

st.divider()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Papers", "20")
col2.metric("Vector Chunks", "752")
col3.metric("Strategies", "4")
col4.metric("Year Coverage", f"{min(years)}-{max(years)}")

st.divider()

st.header("Capabilities")

row1_col1, row1_col2 = st.columns(2)
with row1_col1:
    st.subheader("Chat")
    st.markdown("Ask complex questions and receive grounded answers with APA-format citations.")

with row1_col2:
    st.subheader("Browse")
    st.markdown("Search and filter your paper collection by title, author, year, journal, or topic.")

row2_col1, row2_col2 = st.columns(2)
with row2_col1:
    st.subheader("Analytics")
    st.markdown("Visualize your collection with interactive charts and maps.")

with row2_col2:
    st.subheader("4 Strategies")
    st.markdown("Compare Delimiters, JSON Output, Few-Shot, and Chain-of-Thought prompts.")

st.divider()
st.info("This Research Copilot implements a full Retrieval-Augmented Generation (RAG) pipeline.")
