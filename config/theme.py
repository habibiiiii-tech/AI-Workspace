import streamlit as st


def apply_design():

    if st.session_state.theme == "Dunkel":
        bg = "#10141d"
        sidebar = "#171d29"
        card = "#1c2432"
        text = "#edf2fa"
        muted = "#9ca9bb"
        border = "#303b4d"
    else:
        bg = "#f4f6fa"
        sidebar = "#ffffff"
        card = "#ffffff"
        text = "#192338"
        muted = "#758197"
        border = "#e3e8f0"

    st.markdown(
        f"""
    <style>

    .stApp {{
        background-color: {bg};
        color: {text};
    }}

    [data-testid="stSidebar"] {{
        background-color: {sidebar};
        border-right: 1px solid {border};
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 4rem;
        max-width: 1500px;
    }}

    h1, h2, h3, h4, p, label {{
        color: {text};
    }}

    .workspace-card {{
        background: {card};
        border: 1px solid {border};
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 12px;
        min-height: 120px;
    }}

    .workspace-card h3 {{
        font-size: 19px;
        margin-bottom: 8px;
    }}

    .workspace-muted {{
        color: {muted};
        font-size: 13px;
    }}

    .workspace-label {{
        color: {muted};
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}

    .workspace-number {{
        font-size: 29px;
        font-weight: 700;
        margin-top: 8px;
    }}

    .workspace-logo {{
        font-size: 24px;
        font-weight: 800;
        letter-spacing: -1px;
    }}

    div.stButton > button {{
        border-radius: 9px;
        min-height: 40px;
        font-weight: 500;
    }}

    div[data-testid="stMetric"] {{
        background: {card};
        border: 1px solid {border};
        border-radius: 12px;
        padding: 16px;
    }}

    [data-testid="stExpander"] {{
        border: 1px solid {border};
        border-radius: 10px;
    }}

    .stTextInput input,
    .stTextArea textarea {{
        border-radius: 9px;
    }}

    </style>
    """,
        unsafe_allow_html=True,
    )
