import streamlit as st
from core.auth import render_auth_sidebar
from core.rag import retrieve

st.set_page_config(page_title="Semantic Search — Raji Assistant", page_icon="🔎", layout="wide")
render_auth_sidebar()

st.title("🔎 Knowledge Base Semantic Search")
st.caption("Search indexed *Raji: An Ancient Epic* documents using TF-IDF + Cosine Similarity.")

col1, col2, col3 = st.columns([4, 1, 1])
with col1:
    query = st.text_input("Search query", placeholder="e.g., Mandala puzzle, Trishul, controller issue...")
with col2:
    top_k = st.number_input("Top Results", min_value=1, max_value=10, value=3)
with col3:
    threshold = st.slider("Min Score", min_value=0.0, max_value=1.0, value=0.05, step=0.05)

if query.strip():
    results = retrieve(query, top_k=int(top_k), threshold=float(threshold))

    if not results:
        st.warning("No matching chunks found above the selected similarity threshold.")
    else:
        st.success(f"Found {len(results)} matching chunk(s).")
        for i, res in enumerate(results, start=1):
            with st.expander(f"#{i} — {res['source']} (Similarity: {res['score']:.2%})", expanded=(i == 1)):
                st.write(res["text"])