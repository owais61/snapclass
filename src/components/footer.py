import streamlit as st

# TODO: apna naam yahan likho
AUTHOR_NAME = "Your Name"


def _footer(color):
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:{color};">Created with ❤️ by {AUTHOR_NAME}</p>
        </div>
    """, unsafe_allow_html=True)


def footer_home():
    _footer("white")


def footer_dashboard():
    _footer("black")
