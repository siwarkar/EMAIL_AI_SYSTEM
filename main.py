from email_reader import fetch_emails
from classifier import classify
from extractor import extract_info
from database import engine, emails

emails_fetched = fetch_emails(limit=20)
print("Fetched:", len(emails_fetched))

# 🔥 THIS IS THE FIX — begin() AUTO-COMMITS
with engine.begin() as conn:
    for mail in emails_fetched:
        category = classify(mail["body"])
        info = extract_info(mail["body"])

        conn.execute(emails.insert().values(
            email_id=mail["email_id"],
            from_email=mail["from"],
            subject=mail["subject"],
            category=category,
            body=mail["body"],
            received_date=mail["received_date"],
            interview_date=info["interview_date"]
        ))

print("✅ COMMITTED TO DATABASE")
