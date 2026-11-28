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
            key="theme_radio",
        )
        st.session_state["theme_mode"] = mode

    if mode == "Light":
        st.markdown(
            """
            <style>
            :root {
                --primary-color: #8C4A1C !important;
                --background-color: #FAF6F0 !important;
                --secondary-background-color: #EFE5D5 !important;
                --text-color: #1E1B18 !important;
                color-scheme: light !important;
            }
            .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"], [data-testid="stBottom"], [data-testid="stBottom"] > div {
                background-color: #FAF6F0 !important;
                color: #1E1B18 !important;
            }
            [data-testid="stSidebar"], [data-testid="stSidebar"] > div {
                background-color: #EFE5D5 !important;
                color: #1E1B18 !important;
            }
            .stApp *, [data-testid="stSidebar"] * {
                color: #1E1B18 !important;
            }
            h1, h2, h3, h4 {
                color: #8C4A1C !important;
            }
            input, textarea, [data-baseweb="select"] > div {
                background-color: #FFFFFF !important;
                color: #1E1B18 !important;
            }
            [data-testid="stAlert"],
            [data-testid="stAlert"] > div,
            [data-testid="stAlertContainer"],
            div[role="alert"] {
                background-color: #E8DFD1 !important;
                border: 1px solid #C9B9A3 !important;
                color: #1E1B18 !important;
            }

            button[kind="primary"] {
                background-color: #8C4A1C !important;
                border-color: #8C4A1C !important;
            }
            button[kind="primary"] * {
                color: #FFFFFF !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <style>
            :root {
                --primary-color: #E5A93C !important;
                --background-color: #0F1117 !important;
                --secondary-background-color: #161A23 !important;
                --text-color: #F5EFE6 !important;
                color-scheme: dark !important;
            }
            .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
                background-color: #0F1117 !important;
                color: #F5EFE6 !important;
            }
            [data-testid="stSidebar"], [data-testid="stSidebar"] > div {
                background-color: #161A23 !important;
                color: #F5EFE6 !important;
            }
            h1, h2, h3, h4 {
                color: #E5A93C !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )