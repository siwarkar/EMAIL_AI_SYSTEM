import streamlit as st
import sqlite3
import pandas as pd
from pathlib import Path

st.set_page_config("Email AI Dashboard", layout="wide")
st.title("📩 Email AI Dashboard")

DB_PATH = Path(r"D:\VISUAL STUDIO PROJECT\MY PROJECTES\EMAIL_AI_SYSTEM\emails.db")
conn = sqlite3.connect(DB_PATH)

df = pd.read_sql("SELECT * FROM emails", conn)
df = df.fillna("")

st.success(f"Loaded {len(df)} emails")

st.dataframe(
    df[["received_date", "from_email", "subject", "body","category"]]
    .sort_values("received_date", ascending=False),
    use_container_width=True
)
