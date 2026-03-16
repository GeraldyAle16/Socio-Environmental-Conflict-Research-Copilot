import streamlit as st
import json

st.set_page_config(page_title="Papers", layout="wide")

def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]

papers = load_catalog()

with st.sidebar:
    st.title("Filters")
    search_query = st.text_input("Search title or author:", "")
    
    all_years = sorted(set(p["year"] for p in papers))
    selected_years = st.multiselect("Year:", all_years)
    
    all_keywords = sorted(set(kw for p in papers for kw in p.get("keywords", [])))
    selected_keywords = st.multiselect("Topic:", all_keywords)
    
    all_journals = sorted(set(p.get("journal", "") for p in papers))
    selected_journals = st.multiselect("Journal:", all_journals)
    
    st.markdown("---")
    st.page_link("main.py", label="Home")
    st.page_link("pages/1_Chat.py", label="Chat with Papers")
    st.page_link("pages/2_Papers.py", label="Paper Browser")
    st.page_link("pages/3_Analytics.py", label="Analytics")

filtered = papers
if search_query:
    q = search_query.lower()
    filtered = [p for p in filtered if q in p["title"].lower() or any(q in a.lower() for a in p["authors"])]
if selected_years:
    filtered = [p for p in filtered if p["year"] in selected_years]
if selected_keywords:
    filtered = [p for p in filtered if any(kw in p.get("keywords", []) for kw in selected_keywords)]
if selected_journals:
    filtered = [p for p in filtered if p.get("journal", "") in selected_journals]

st.header("Paper Browser")
st.text(f"Showing {len(filtered)} out of {len(papers)} papers")
st.divider()

for paper in filtered:
    with st.container():
        st.markdown(f"**{paper['title']}**")
        st.caption(f"Authors: {', '.join(paper['authors'])} | Year: {paper['year']} | Journal: {paper.get('journal', 'N/A')}")
        kws = ", ".join(paper.get("keywords", []))
        if kws:
            st.write(f"Tags: {kws}")
        with st.expander("View Abstract"):
            st.write(paper.get("abstract", "No abstract."))
        st.markdown("---")
