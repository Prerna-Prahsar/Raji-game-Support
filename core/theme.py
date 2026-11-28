import streamlit as st


def render_theme_sidebar():
    if "theme_mode" not in st.session_state:
        st.session_state["theme_mode"] = "Dark"

    with st.sidebar:
        st.divider()
        st.markdown("### 🎨 Theme")
        mode = st.radio(
            "Appearance",
            ["Dark", "Light"],
            index=0 if st.session_state["theme_mode"] == "Dark" else 1,
            horizontal=True,
            label_visibility="collapsed",
        )
        st.session_state["theme_mode"] = mode

    if mode == "Light":
        st.markdown(
            """
            <style>
            .stApp { background-color: #FAF6F0; color: #1E1B18; }
            section[data-testid="stSidebar"] { background-color: #F0E6D8; }
            h1, h2, h3 { color: #8C4A1C !important; }
            </style>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <style>
            .stApp { background-color: #0F1117; color: #F5EFE6; }
            h1, h2, h3 { color: #E5A93C !important; }
            </style>
            """,
            unsafe_allow_html=True,
        )