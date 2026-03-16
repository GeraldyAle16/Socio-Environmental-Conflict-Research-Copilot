import streamlit as st
import json
import sys
from pathlib import Path
import os

pipe_path = str(Path(__file__).parent.parent.parent)
if pipe_path not in sys.path:
    sys.path.insert(0, pipe_path)
from src.rag_pipeline import RAGPipeline

st.set_page_config(page_title="Chat", layout="wide")

def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]

if "messages" not in st.session_state:
    st.session_state.messages = []
if "rag_pipeline" not in st.session_state:
    with st.spinner("Loading RAG pipeline..."):
        st.session_state.rag_pipeline = RAGPipeline()
if "query_count" not in st.session_state:
    st.session_state.query_count = 0
if "total_tokens" not in st.session_state:
    st.session_state.total_tokens = 0

papers = load_catalog()

with st.sidebar:
    st.title("Settings")
    
    strategy_map = {
        "V1 - Delimiters": "v1",
        "V2 - JSON Output": "v2",
        "V3 - Few-Shot": "v3",
        "V4 - Chain-of-Thought": "v4"
    }
    selected_label = st.selectbox("Prompt Strategy:", list(strategy_map.keys()))
    selected_strategy = strategy_map[selected_label]
    
    n_results = st.slider("Chunks to retrieve:", 2, 10, 5)
    
    paper_titles = ["All papers"] + [p["title"][:45] + "..." for p in papers]
    selected_paper = st.selectbox("Filter by paper:", paper_titles)
    
    st.markdown("---")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
        
    st.markdown("---")
    st.page_link("main.py", label="Home")
    st.page_link("pages/1_Chat.py", label="Chat with Papers")
    st.page_link("pages/2_Papers.py", label="Paper Browser")
    st.page_link("pages/3_Analytics.py", label="Analytics")

st.header("Interactive Chat")
st.text(f"Using strategy: {selected_label} | Retrieving top {n_results} chunks")

# Strategy hint
strategy_hints = {
    "v1": "V1 Delimiters - Direct, rule-based answers with APA citations.",
    "v2": "V2 JSON Output - Structured response with confidence score and related topics.",
    "v3": "V3 Few-Shot - Consistent academic formatting based on examples.",
    "v4": "V4 Chain-of-Thought - Step-by-step reasoning for complex questions."
}
st.info(strategy_hints[selected_strategy])

# Chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "chunks" in message and message["chunks"]:
            with st.expander(f"Sources used ({len(message['chunks'])})"):
                for chunk in message['chunks']:
                    meta = chunk["metadata"]
                    page = meta.get("page", meta.get("page_num", "N/A"))
                    st.markdown(f"**{meta.get('paper_title', 'Unknown')}** (Page {page})")
                    st.caption(f"{meta.get('authors', '')} ({meta.get('year', '')}) | Relevance: {chunk.get('similarity_score', 0):.2f}")
                    st.write(f"> \"{chunk['text'][:300]}...\"")
                    # Generic filename representation serving as link ref
                    st.markdown(f"📄 `papers/{meta.get('pdf_filename', 'Document')}`")
                    st.divider()

# Input
if prompt := st.chat_input("Ask a question about socio-environmental conflicts..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching papers and generating response..."):
            filter_papers = None
            if selected_paper != "All papers":
                paper_obj = next((p for p in papers if p["title"][:45] + "..." == selected_paper), None)
                if paper_obj:
                    filter_papers = [paper_obj["id"]]

            st.session_state.rag_pipeline.n_results = n_results
            try:
                answer, chunks = st.session_state.rag_pipeline.query(
                    question=prompt,
                    strategy=selected_strategy,
                    filter_papers=filter_papers
                )
                
                # Update Session Metrics
                st.session_state.query_count = st.session_state.get("query_count", 0) + 1
                # Rough token usage estimation (Prompt + Context + Generation)
                estimated_tokens = 150 + (n_results * 500) + 300
                st.session_state.total_tokens = st.session_state.get("total_tokens", 0) + estimated_tokens
                
                st.markdown(answer)
                
                if chunks:
                    with st.expander(f"Sources used ({len(chunks)})"):
                        for chunk in chunks:
                            meta = chunk["metadata"]
                            page = meta.get("page", meta.get("page_num", "N/A"))
                            st.markdown(f"**{meta.get('paper_title', 'Unknown')}** (Page {page})")
                            st.caption(f"{meta.get('authors', '')} ({meta.get('year', '')}) | Relevance: {chunk.get('similarity_score', 0):.2f}")
                            st.write(f"> \"{chunk['text'][:300]}...\"")
                            st.markdown(f"📄 `papers/{meta.get('pdf_filename', 'Document')}`")
                            st.divider()
                            
                st.session_state.messages.append({"role": "assistant", "content": answer, "chunks": chunks})
            
            except Exception as e:
                st.error(f"Something went wrong processing your request: {e}")
