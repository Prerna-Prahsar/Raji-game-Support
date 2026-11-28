import streamlit as st
from core.auth import render_auth_sidebar
from core.rag import generate_answer
from core.storage import log_query, save_feedback, load_tickets, create_ticket
from core.ticket_ai import (
    should_auto_create_ticket,
    fast_classify_ticket,
    extract_device_info,
    find_similar_ticket,
    generate_ai_solution,
)
from core.voice import text_to_speech, speech_to_text

st.set_page_config(page_title="AI Chat — Raji Assistant", page_icon="💬", layout="wide")
render_auth_sidebar()

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

with st.sidebar:
    st.divider()
    st.markdown("### 🎤 Voice")
    enable_tts = st.checkbox("Read answers aloud (TTS)", value=False)

st.title("💬 Raji AI Chat Assistant")
st.caption("Ask about weapons, lore, bosses, puzzles, or troubleshooting.")

# Render existing messages
for idx, msg in enumerate(st.session_state["chat_history"]):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("audio"):
            st.audio(msg["audio"], format="audio/mp3")
        if msg["role"] == "assistant" and msg.get("sources"):
            st.caption(f"Sources: {', '.join(msg['sources'])}")
        if msg["role"] == "assistant" and msg.get("user_query"):
            if msg.get("feedback"):
                st.caption(f"Feedback recorded: {'👍 Helpful' if msg['feedback'] == 'up' else '👎 Needs improvement'}")
            else:
                c1, c2, c3 = st.columns([1, 1, 4])
                with c1:
                    if st.button("👍", key=f"fb_up_{idx}", help="Helpful"):
                        save_feedback(msg["user_query"], msg["content"], "up")
                        st.session_state["chat_history"][idx]["feedback"] = "up"
                        st.rerun()
                with c2:
                    if st.button("👎", key=f"fb_down_{idx}", help="Not helpful"):
                        save_feedback(msg["user_query"], msg["content"], "down")
                        st.session_state["chat_history"][idx]["feedback"] = "down"
                        st.rerun()
                with c3:
                    if st.button("🎫 Didn't help? Open Support Ticket", key=f"escalate_{idx}"):
                        st.session_state["ticket_prefill_subject"] = msg["user_query"]
                        st.switch_page("pages/5_Contact_Support.py")

# Chat bar with built-in mic icon
user_input = st.chat_input(
    "Ask about Raji: An Ancient Epic...",
    accept_audio=True,
)

prompt = None
if user_input:
    if user_input.audio:
        with st.spinner("Transcribing voice..."):
            prompt = speech_to_text(user_input.audio.getvalue())
        if not prompt:
            st.warning("Couldn't understand audio. Try speaking clearly again.")
    elif user_input.text:
        prompt = user_input.text

if prompt:
    st.session_state["chat_history"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base..."):
            result = generate_answer(prompt)
            final_answer = result["answer"]

            if should_auto_create_ticket(prompt):
                category, priority = fast_classify_ticket(prompt)
                device = extract_device_info(prompt)
                similar = find_similar_ticket(prompt, load_tickets())
                ai_fix, confidence = generate_ai_solution(prompt, similar)

                user_email = st.session_state.get("user_email", "guest@raji.local")
                ticket = create_ticket(
                    user_email=user_email,
                    category=category,
                    subject=prompt[:80],
                    description=prompt,
                    extra_fields={"source": "AI Chat Auto-Ticket"},
                    priority=priority,
                    device=device,
                    ai_suggestion=ai_fix,
                    confidence=confidence,
                    similar_ticket=similar,
                )

                final_answer += (
                    f"\n\n---\n"
                    f"🎫 **Auto-Ticket Created:** `{ticket['ticket_id']}`\n"
                    f"- **Category:** {category} | **Priority:** {priority} | **Device:** {device}\n"
                    f"- **🤖 Suggested Fix:** {ai_fix}\n"
                    f"- **📊 Confidence:** {confidence}"
                )

        st.markdown(final_answer)

        audio_bytes = None
        if enable_tts:
            with st.spinner("Generating audio..."):
                audio_bytes = text_to_speech(final_answer, lang="en")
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