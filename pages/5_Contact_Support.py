import streamlit as st
from core.auth import render_auth_sidebar
from core.storage import load_tickets, create_ticket, add_ticket_reply

st.set_page_config(page_title="Raji Support Center", page_icon="🎫", layout="wide")
render_auth_sidebar()

st.title("🎫 Raji: An Ancient Epic — Player Support")

user_role = st.session_state.get("role", "guest")
user_email = st.session_state.get("user_email", "")

tab_labels = ["📝 Submit a Request", "📂 My Tickets (Activities)"]
if user_role == "admin":
    tab_labels.append("🛡️ Admin Triage Queue")

tabs = st.tabs(tab_labels)

# ---------------------------------------------------------
# TAB 1: DISCORD-STYLE DYNAMIC "SUBMIT A REQUEST" FORM
# ---------------------------------------------------------
with tabs[0]:
    st.subheader("Submit a Support Request")
    st.caption("Select a category below. Required fields will update automatically.")

    # Kept OUTSIDE st.form so changing it swaps the fields immediately
    category = st.selectbox(
        "What can we help you with?",
        [
            "Bug Report & Crashes",
            "Gameplay & Puzzle Help",
            "Controls & Accessibility",
            "Localization / Translation Error",
            "Purchases & Platform Issues",
            "Feedback & Suggestions",
        ],
    )

    prefill_subject = st.session_state.pop("ticket_prefill_subject", "")

    with st.form("discord_style_ticket_form", clear_on_submit=True):
        email = st.text_input("Your Email Address*", value=user_email, placeholder="player@example.com")
        subject = st.text_input("Subject*", value=prefill_subject, placeholder="Brief summary of your issue")

        extra_fields = {}
        col1, col2 = st.columns(2)

        if category == "Bug Report & Crashes":
            with col1:
                extra_fields["Platform"] = st.selectbox("Platform*", ["PC (Steam)", "PC (Epic/GOG)", "PlayStation", "Xbox", "Nintendo Switch"])
                extra_fields["Reproducibility"] = st.selectbox("How often does it happen?", ["Always", "Sometimes", "Happened once"])
            with col2:
                extra_fields["Chapter / Area"] = st.text_input("Game Chapter / Area", placeholder="e.g., Fortress of Jaidhar")
                extra_fields["Priority"] = st.selectbox("Severity", ["High", "Medium", "Low"])

        elif category == "Gameplay & Puzzle Help":
            with col1:
                extra_fields["Chapter / Boss"] = st.text_input("Chapter or Boss Encounter", placeholder="e.g., Rangda, Mandala Puzzle")
            with col2:
                extra_fields["Platform"] = st.selectbox("Platform", ["PC", "PlayStation", "Xbox", "Nintendo Switch"])

        elif category == "Controls & Accessibility":
            with col1:
                extra_fields["Input Device"] = st.selectbox("Controller / Input", ["Keyboard & Mouse", "DualSense / DualShock", "Xbox Controller", "Joy-Con / Pro Controller"])
            with col2:
                extra_fields["Feature"] = st.selectbox("Affected Setting", ["Subtitles", "Keybindings", "Camera", "Audio / Voice"])

        elif category == "Localization / Translation Error":
            with col1:
                extra_fields["Language"] = st.selectbox("Game Language", ["Hindi", "English", "Regional / Other"])
            with col2:
                extra_fields["Location"] = st.text_input("Where did it appear?", placeholder="Cutscene, Menu, Subtitle")

        elif category == "Purchases & Platform Issues":
            with col1:
                extra_fields["Storefront"] = st.selectbox("Storefront", ["Steam", "Epic Games", "GOG", "PlayStation Store", "Xbox Store", "Nintendo eShop"])
            with col2:
                extra_fields["Order ID"] = st.text_input("Order / Transaction ID (optional)")

        elif category == "Feedback & Suggestions":
            extra_fields["Area"] = st.selectbox("Feedback Area", ["Combat & Weapons", "Story & Lore", "Art & Audio", "AI Assistant"])

        description = st.text_area(
            "Description*",
            height=140,
            placeholder="Describe what happened, steps to reproduce, or any error messages...",
        )

        attachments = st.file_uploader(
            "Attachments (screenshots, crash logs, save files)",
            type=["png", "jpg", "jpeg", "txt", "log", "pdf"],
            accept_multiple_files=True,
        )

        submitted = st.form_submit_button("Submit Ticket", type="primary")

        if submitted:
            if not email.strip() or not subject.strip() or not description.strip():
                st.error("Please fill in your Email, Subject, and Description.")
            else:
                priority = extra_fields.pop("Priority", "Medium")
                ticket = create_ticket(
                    user_email=email,
                    category=category,
                    subject=subject,
                    description=description,
                    extra_fields=extra_fields,
                    priority=priority,
                    uploaded_files=attachments,
                )
                st.success(f"✅ Ticket **{ticket['ticket_id']}** created! Track it in the **My Tickets** tab.")

# ---------------------------------------------------------
# TAB 2: MY TICKETS (DISCORD "MY ACTIVITIES" EQUIVALENT)
# ---------------------------------------------------------
with tabs[1]:
    st.subheader("My Support Requests")
    lookup_email = st.text_input("Enter your email to view your tickets", value=user_email).strip().lower()
    lookup_id = st.text_input("Or search by Ticket ID (e.g., RAJI-1001)").strip().upper()

    tickets = load_tickets()
    my_tickets = [
        t for t in tickets
        if (lookup_email and t["user_email"] == lookup_email)
        or (lookup_id and t["ticket_id"] == lookup_id)
    ]

    if not my_tickets:
        st.info("No matching tickets found.")
    else:
        for t in reversed(my_tickets):
            status_icon = {"Open": "🟢", "In Progress": "🟡", "Awaiting Player": "🔵", "Solved": "✅"}.get(t["status"], "⚪")
            with st.expander(f"{status_icon} {t['ticket_id']} — {t['subject']} [{t['status']}]"):
                st.caption(f"**Category:** {t['category']} | **Priority:** {t['priority']} | **Updated:** {t['updated_at']}")
                if t["extra_fields"]:
                    st.json(t["extra_fields"])

                for msg in t["messages"]:
                    speaker = "🛡️ Support Agent" if msg["role"] == "admin" else "🎮 Player"
                    st.markdown(f"**{speaker}** *({msg['timestamp']})*: {msg['text']}")

                if t["attachments"]:
                    st.caption(f"📎 Attachments: {', '.join(t['attachments'])}")

                if t["status"] != "Solved":
                    reply_text = st.text_input("Add a follow-up reply", key=f"player_reply_{t['ticket_id']}")
                    if st.button("Send Reply", key=f"player_btn_{t['ticket_id']}"):
                        if reply_text.strip():
                            add_ticket_reply(t["ticket_id"], t["user_email"], "player", reply_text, new_status="Open")
                            st.rerun()

# ---------------------------------------------------------
# TAB 3: ADMIN TRIAGE QUEUE (ROLE-BASED)
# ---------------------------------------------------------
if user_role == "admin":
    with tabs[2]:
        st.subheader("Admin Ticket Management")
        all_tickets = load_tickets()

        f_col1, f_col2 = st.columns(2)
        with f_col1:
            status_filter = st.multiselect(
                "Filter by Status",
                ["Open", "In Progress", "Awaiting Player", "Solved"],
                default=["Open", "In Progress"],
            )
        with f_col2:
            cat_filter = st.selectbox("Filter by Category", ["All"] + sorted({t["category"] for t in all_tickets}))

        filtered = [
            t for t in all_tickets
            if t["status"] in status_filter and (cat_filter == "All" or t["category"] == cat_filter)
        ]

        st.metric("Matching Tickets", len(filtered))

        for t in reversed(filtered):
            with st.expander(f"[{t['priority']}] {t['ticket_id']} | {t['subject']} ({t['user_email']}) — {t['status']}"):
                st.write(f"**Category:** {t['category']} | **Created:** {t['created_at']}")
                if t["extra_fields"]:
                    st.write(t["extra_fields"])

                for msg in t["messages"]:
                    speaker = "🛡️ Admin" if msg["role"] == "admin" else f"🎮 {msg['sender']}"
                    st.markdown(f"**{speaker}** *({msg['timestamp']})*: {msg['text']}")

                new_status = st.selectbox(
                    "Update Status",
                    ["Open", "In Progress", "Awaiting Player", "Solved"],
                    index=["Open", "In Progress", "Awaiting Player", "Solved"].index(t["status"]),
                    key=f"status_{t['ticket_id']}",
                )
                admin_reply = st.text_area("Admin Response", key=f"admin_reply_{t['ticket_id']}")
                if st.button("Send & Update Status", key=f"admin_btn_{t['ticket_id']}", type="primary"):
                    reply_body = admin_reply.strip() or f"Status changed to {new_status}."
                    add_ticket_reply(t["ticket_id"], "Admin", "admin", reply_body, new_status=new_status)
                    st.success(f"Updated {t['ticket_id']}")
                    st.rerun()