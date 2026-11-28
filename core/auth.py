from core.theme import render_theme_sidebar
import streamlit as st

ADMIN_CREDENTIALS = {
    "admin@raji.com": "admin123",
}


def init_auth():
    if "role" not in st.session_state:
        st.session_state["role"] = "guest"
    if "user_email" not in st.session_state:
        st.session_state["user_email"] = ""


def render_auth_sidebar():
    init_auth()
    with st.sidebar:
        st.markdown("### 🔐 Account")
        if st.session_state["role"] == "admin":
            st.success(f"Admin: {st.session_state['user_email']}")
            if st.button("Logout", key="sidebar_logout"):
                st.session_state["role"] = "guest"
                st.session_state["user_email"] = ""
                st.rerun()
        else:
            st.caption("Browsing as **Guest / Player**")
            with st.expander("Admin Login"):
                email = st.text_input("Admin Email", key="login_email")
                pwd = st.text_input("Password", type="password", key="login_pwd")
                if st.button("Login", key="sidebar_login"):
                    if ADMIN_CREDENTIALS.get(email.strip().lower()) == pwd:
                        st.session_state["role"] = "admin"
                        st.session_state["user_email"] = email.strip().lower()
                        st.rerun()
                    else:
                        st.error("Invalid credentials")
                        
    render_theme_sidebar()