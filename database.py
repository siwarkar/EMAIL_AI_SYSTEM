from sqlalchemy import create_engine, Table, Column, String, MetaData, DateTime
from pathlib import Path

DB_PATH = Path(r"D:\VISUAL STUDIO PROJECT\MY PROJECTES\EMAIL_AI_SYSTEM\emails.db")

engine = create_engine(f"sqlite:///{DB_PATH}", echo=False)
meta = MetaData()

emails = Table(
    "emails", meta,
    Column("email_id", String, primary_key=True),
    Column("from_email", String),
    Column("subject", String),
    Column("category", String),
    Column("body", String),
    Column("received_date", DateTime),
    Column("interview_date", String),
)

meta.create_all(engine)
