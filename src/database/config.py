import streamlit as st
from supabase import create_client, Client

url = st.secrets["SUPABASE_URL"]
key = st.secrets["SUPABASE_KEY"]

st.warning(
    f"DEBUG -> url: {url} | key starts: {key[:6]} | length: {len(key)} | "
    f"extra spaces: {key != key.strip()}"
)

supabase: Client = create_client(url, key)
