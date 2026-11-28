import streamlit as st
from core.auth import render_auth_sidebar
from core.rag import generate_answer
from core.storage import log_query
from core.voice import text_to_speech, speech_to_text

st.set_page_config(page_title="AI Chat — Raji Assistant", page_icon="💬", layout="wide")
render_auth_sidebar()

with st.sidebar:
    st.divider()
    st.markdown("### 🎤 Voice")
    enable_tts = st.checkbox("Read answers aloud (TTS)", value=False)

st.title("💬 Raji AI Chat Assistant")
st.caption("Ask about weapons, lore, bosses, puzzles, or troubleshooting.")

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []
if "audio_key" not in st.session_state:
    st.session_state["audio_key"] = 0

# Render existing messages
for idx, msg in enumerate(st.session_state["chat_history"]):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("audio"):
            st.audio(msg["audio"], format="audio/mp3")
        if msg["role"] == "assistant" and msg.get("sources"):
            st.caption(f"Sources: {', '.join(msg['sources'])}")
        if msg["role"] == "assistant" and msg.get("user_query"):
            if st.button("🎫 Didn't help? Open Support Ticket", key=f"escalate_{idx}"):
                st.session_state["ticket_prefill_subject"] = msg["user_query"]
                st.switch_page("pages/5_Contact_Support.py")

# Voice input with auto-reset key
voice_clip = st.audio_input("🎤 Or ask with your voice", key=f"voice_input_{st.session_state['audio_key']}")
voice_prompt = None
if voice_clip is not None:
    with st.spinner("Transcribing voice..."):
        voice_prompt = speech_to_text(voice_clip.getvalue())
    st.session_state["audio_key"] += 1  # Resets the recorder widget
    if not voice_prompt:
        st.warning("Couldn't understand audio. Try speaking clearly again.")
        st.rerun()

# Chat input (text or voice)
prompt = st.chat_input("Ask a question about Raji: An Ancient Epic...") or voice_prompt
if prompt:
    st.session_state["chat_history"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base..."):
            result = generate_answer(prompt)
            final_answer = result["answer"]
            audio_bytes = text_to_speech(final_answer, lang="en") if enable_tts else None

        st.markdown(final_answer)
        if audio_bytes:
            st.audio(audio_bytes, format="audio/mp3")

        sources = sorted({m["source"] for m in result["matches"]})
        if sources:
            st.caption(f"Sources: {', '.join(sources)}")

        log_query(
            query=prompt,
            matched=bool(result["matches"]),
            score=result["top_score"],
            used_llm=result["used_llm"],
        )

        st.session_state["chat_history"].append({
            "role": "assistant",
            "content": final_answer,
            "sources": sources,
            "user_query": prompt,
            "audio": audio_bytes,
        })
        st.rerun()