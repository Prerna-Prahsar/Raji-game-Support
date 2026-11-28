from pathlib import Path
import streamlit as st
from core.auth import render_auth_sidebar
from core.rag import KB_DIR, build_index

st.set_page_config(page_title="Knowledge Base — Raji Assistant", page_icon="📚", layout="wide")
render_auth_sidebar()

st.title("📚 Knowledge Base Management")
KB_DIR.mkdir(parents=True, exist_ok=True)

is_admin = st.session_state.get("role") == "admin"

# Show current documents
st.subheader("Indexed Documents")
files = sorted(f for f in KB_DIR.iterdir() if f.is_file())

if not files:
    st.info("No documents in the knowledge base yet.")
else:
    for f in files:
        col1, col2 = st.columns([5, 1])
        col1.write(f"📄 **{f.name}** ({f.stat().st_size // 1024 or 1} KB)")
        if is_admin:
            if col2.button("Delete", key=f"del_{f.name}"):
                f.unlink()
                chunks = build_index()
                st.success(f"Deleted {f.name}. Rebuilt index ({chunks} chunks).")
                st.rerun()

st.divider()

# Admin upload & rebuild controls
if not is_admin:
    st.warning("Log in as **Admin** in the sidebar to upload documents or rebuild the index.")
else:
    st.subheader("Upload New Game Guides")
    uploaded = st.file_uploader(
        "Upload TXT, PDF, or DOCX files",
        type=["txt", "pdf", "docx"],
        accept_multiple_files=True,
    )

    if uploaded and st.button("Save & Rebuild Index", type="primary"):
        for file in uploaded:
            dest = KB_DIR / file.name
            dest.write_bytes(file.getvalue())
        chunk_count = build_index()
        st.success(f"Saved {len(uploaded)} file(s) and indexed **{chunk_count}** chunks.")
        st.rerun()

    if st.button("🔄 Rebuild TF-IDF Index Manually"):
        chunk_count = build_index()
        st.success(f"Index rebuilt with **{chunk_count}** chunks.")