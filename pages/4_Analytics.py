import pandas as pd
import streamlit as st
from core.auth import render_auth_sidebar
from core.storage import load_query_logs, load_tickets

st.set_page_config(page_title="Analytics — Raji Assistant", page_icon="📊", layout="wide")
render_auth_sidebar()

st.title("📊 Admin Analytics Dashboard")

if st.session_state.get("role") != "admin":
    st.warning("Log in as **Admin** (`admin@raji.com`) in the sidebar to view analytics.")
    st.stop()

logs = load_query_logs()
tickets = load_tickets()

# ---------------- TOP KPI METRICS ----------------
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total AI Queries", len(logs))
k2.metric(
    "KB Match Rate",
    f"{(sum(1 for l in logs if l['matched']) / len(logs) * 100):.1f}%" if logs else "0%",
)
k3.metric("Total Support Tickets", len(tickets))
k4.metric("Open Tickets", sum(1 for t in tickets if t["status"] != "Solved"))

st.divider()

# ---------------- TICKET ANALYTICS ----------------
st.subheader("🎫 Support Ticket Breakdown")
if not tickets:
    st.info("No tickets submitted yet.")
else:
    t_df = pd.DataFrame(tickets)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Tickets by Category**")
        st.bar_chart(t_df["category"].value_counts())
    with c2:
        st.markdown("**Tickets by Status**")
        st.bar_chart(t_df["status"].value_counts())

    st.markdown("**Recent Tickets**")
    st.dataframe(
        t_df[["ticket_id", "category", "subject", "priority", "status", "created_at"]].iloc[::-1],
        use_container_width=True,
        hide_index=True,
    )

st.divider()

# ---------------- QUERY ANALYTICS ----------------
st.subheader("💬 AI Chat Query Logs")
if not logs:
    st.info("No chat queries logged yet.")
else:
    q_df = pd.DataFrame(logs)
    c3, c4 = st.columns(2)
    with c3:
        st.markdown("**LLM vs. Offline Fallback**")
        mode_counts = q_df["used_llm"].map({True: "Groq LLM", False: "Offline Fallback"}).value_counts()
        st.bar_chart(mode_counts)
    with c4:
        st.markdown("**Average Similarity Score**")
        st.metric("Mean Cosine Similarity", f"{q_df['score'].mean():.3f}")

    st.dataframe(q_df.iloc[::-1], use_container_width=True, hide_index=True)
    st.divider()
st.subheader("🎫 Ticket Triage & Export")
tickets = load_tickets()
if not tickets:
    st.info("No support tickets yet.")
else:
    t_df = pd.DataFrame(tickets)
    c1, c2, c3 = st.columns(3)
    cat_f = c1.selectbox("Category", ["All"] + sorted(t_df["category"].dropna().unique().tolist()))
    pri_f = c2.selectbox("Priority", ["All"] + sorted(t_df["priority"].dropna().unique().tolist()))
    sta_f = c3.selectbox("Status", ["All"] + sorted(t_df["status"].dropna().unique().tolist()))

    filtered = t_df.copy()
    if cat_f != "All":
        filtered = filtered[filtered["category"] == cat_f]
    if pri_f != "All":
        filtered = filtered[filtered["priority"] == pri_f]
    if sta_f != "All":
        filtered = filtered[filtered["status"] == sta_f]

    display_cols = [c for c in ["ticket_id", "category", "priority", "status", "device", "confidence", "subject", "created_at"] if c in filtered.columns]
    st.dataframe(filtered[display_cols].iloc[::-1], use_container_width=True, hide_index=True)

    st.bar_chart(t_df["category"].value_counts())

    st.download_button(
        "📥 Export Filtered Tickets (CSV)",
        data=filtered[display_cols].to_csv(index=False).encode("utf-8"),
        file_name="raji_tickets_export.csv",
        mime="text/csv",
    )