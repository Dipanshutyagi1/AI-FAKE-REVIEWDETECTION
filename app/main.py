import streamlit as st

st.set_page_config(
    page_title="AI Fake Review Detector",
    page_icon="🛒",
    layout="wide"
)

pages = {
    "": [
        st.Page("Home.py", title="Home", icon="🏠"),
        st.Page("pages/About.py", title="About", icon="ℹ️"),
    ]
}

page = st.navigation(
    pages,
    position="top"
)

page.run()