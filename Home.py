import streamlit as st
from core.auth import render_auth_sidebar

st.set_page_config(
    page_title="Raji — AI Game & Support Assistant",
    page_icon="🗡️",
    layout="wide",
)

render_auth_sidebar()

st.title("🗡️ Raji: An Ancient Epic — AI Game & Support Assistant")
st.markdown(
    "Explore game lore, puzzles, weapons, and troubleshooting—or submit a Discord-style support ticket."
)

col1, col2, col3 = st.columns(3)
with col1:
    st.info("**💬 AI Chat Assistant**\n\nAsk anything about *Raji* powered by TF-IDF RAG + Groq.")
with col2:
    st.info("**🎫 Player Support**\n\nSubmit categorized bug reports, track ticket status, and reply in-thread.")
with col3:
    st.info("**📚 Knowledge Base**\n\nAdmins can upload game guides (PDF, DOCX, TXT) to update the AI.")