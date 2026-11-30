import base64
import json
import streamlit as st
from supabase import create_client, Client

url = st.secrets["SUPABASE_URL"]
key = st.secrets["SUPABASE_KEY"]

try:
    part = key.split(".")[1]
    part += "=" * (-len(part) % 4)
    payload = json.loads(base64.urlsafe_b64decode(part))
    info = f"ref={payload.get('ref')} | role={payload.get('role')}"
except Exception as e:
    info = f"could not decode key: {type(e).__name__}"

st.warning(f"DEBUG -> {info} | url ref: {url.split('//')[1].split('.')[0]}")

supabase: Client = create_client(url, key)
