import streamlit as st
import json
import pandas as pd

st.set_page_config(page_title="Analytics", layout="wide")

def load_catalog():
    with open("papers/paper_catalog.json", "r", encoding="utf-8") as f:
        return json.load(f)["papers"]

papers_all = load_catalog()
df_all = pd.DataFrame(papers_all)

with st.sidebar:
    st.title("Filters")
    year_range = st.slider(
        "Select Year Range",
        int(df_all['year'].min()),
        int(df_all['year'].max()),
        (int(df_all['year'].min()), int(df_all['year'].max()))
    )
    
    journals_list = ["All"] + sorted(df_all['journal'].unique().tolist())
    selected_journal = st.selectbox("Select Journal", journals_list)
    
    st.markdown("---")
    st.page_link("main.py", label="Home")
    st.page_link("pages/1_Chat.py", label="Chat with Papers")
    st.page_link("pages/2_Papers.py", label="Paper Browser")
    st.page_link("pages/3_Analytics.py", label="Analytics")

df = df_all[(df_all['year'] >= year_range[0]) & (df_all['year'] <= year_range[1])]
if selected_journal != "All":
    df = df[df['journal'] == selected_journal]

papers = df.to_dict('records')

st.header("Analytics Dashboard")
st.text(f"Visual overview based on {len(df)} filtered papers")
st.divider()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Filtered Papers", len(df))
if not df.empty:
    c2.metric("Year Range", f"{df['year'].min()} - {df['year'].max()}")
c3.metric("Active Journals", df['journal'].nunique())
c4.metric("Recent (2020+)", len(df[df["year"] >= 2020]))

st.divider()

if df.empty:
    st.warning("No papers match the current filters.")
else:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Papers by Year")
        st.bar_chart(df["year"].value_counts().sort_index())
    
    with col2:
        st.subheader("Papers by Journal")
        st.bar_chart(df["journal"].value_counts())

    st.divider()
    
    st.subheader("Top Keywords")
    all_keywords = [kw for p in papers for kw in p.get("keywords", [])]
    if all_keywords:
        kw_series = pd.Series(all_keywords).value_counts().head(15)
        st.bar_chart(kw_series)

st.divider()
st.subheader("Session Activity Statistics")
st.caption("Tracker for queries and estimated token usage during this live session.")

if "query_count" not in st.session_state:
    st.session_state.query_count = 0
if "total_tokens" not in st.session_state:
    st.session_state.total_tokens = 0

sc1, sc2 = st.columns(2)
sc1.metric("Queries Executed (This Session)", st.session_state.query_count)
sc2.metric("Estimated Tokens Used", f"{st.session_state.total_tokens:,}")

st.divider()
st.subheader("Filtered Papers List")
for paper in sorted(papers, key=lambda x: x["year"], reverse=True):
    st.markdown(f"- **{paper['year']}**: {paper['title']} (*{paper['authors'][0]}*)")
