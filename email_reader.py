import imaplib
import email
import os
from email.utils import parsedate_to_datetime
from dotenv import load_dotenv

load_dotenv("config.env")

EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

def fetch_emails(limit=50):
    mail = imaplib.IMAP4_SSL(EMAIL_HOST)
    mail.login(EMAIL_USER, EMAIL_PASS)
    mail.select("INBOX")

    _, messages = mail.search(None, "ALL")
    messages = messages[0].split()[-limit:]

    results = []

    for num in messages:
        _, data = mail.fetch(num, "(RFC822)")
        msg = email.message_from_bytes(data[0][1])

        subject = msg.get("Subject", "")
        sender = msg.get("From", "")
        date = msg.get("Date")

        message_id = msg.get("Message-ID")
        if not message_id:
            message_id = f"{date}_{sender}_{subject}"

        body = ""
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    body += part.get_payload(decode=True).decode(errors="ignore")
        else:
            body = msg.get_payload(decode=True).decode(errors="ignore")

        results.append({
            "email_id": message_id,
            "from": sender,
            "subject": subject,
            "body": body,
            "received_date": parsedate_to_datetime(date) if date else None
        })

    mail.logout()
    return results
