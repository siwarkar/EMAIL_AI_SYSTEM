import streamlit as st
import sqlite3
import pandas as pd

# Page config
st.set_page_config(
    page_title="Email Intelligence Dashboard",
    layout="wide"
)

st.title("📩 Email Intelligence Dashboard")
st.caption("Automatically classified job, interview, and work emails")

# Connect to database
conn = sqlite3.connect("emails.db")
df = pd.read_sql("SELECT * FROM emails", conn)

# Sidebar filters
st.sidebar.header("🔍 Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["category"].unique(),
    default=df["category"].unique()
)

search_text = st.sidebar.text_input("Search (Subject / Sender)")

# Apply filters
filtered_df = df[df["category"].isin(category_filter)]

if search_text:
    filtered_df = filtered_df[
        filtered_df["subject"].str.contains(search_text, case=False, na=False) |
        filtered_df["from_email"].str.contains(search_text, case=False, na=False)
    ]

# Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Emails", len(df))
col2.metric("Interviews", len(df[df["category"] == "INTERVIEW"]))
col3.metric("Jobs", len(df[df["category"] == "JOB"]))
col4.metric("Offers", len(df[df["category"] == "OFFER"]))

st.divider()

# Data table
st.subheader("📬 Email Records")

st.dataframe(
    filtered_df.sort_values("interview_date", ascending=False),
    use_container_width=True
)

# Interview focus
st.divider()
st.subheader("📅 Upcoming Interviews")

interviews = df[df["category"] == "INTERVIEW"].dropna(subset=["interview_date"])

if interviews.empty:
    st.info("No upcoming interviews found.")
else:
    st.table(
        interviews[["from_email", "subject", "interview_date"]]
        .sort_values("interview_date")
    )
