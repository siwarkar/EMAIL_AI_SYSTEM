import dateparser

def extract_info(text):
    dt = dateparser.parse(text)
    return {
        "interview_date": str(dt) if dt else None
    }
