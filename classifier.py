def classify(text: str) -> str:
    text = text.lower()

    if any(k in text for k in ["interview", "schedule", "zoom", "meet"]):
        return "INTERVIEW"
    if "thank you for applying" in text:
        return "JOB_APPLICATION"
    if "offer" in text:
        return "OFFER"
    if any(k in text for k in ["regret", "unfortunately"]):
        return "REJECTION"
    if any(k in text for k in ["project", "deadline", "task"]):
        return "WORK"

    return "OTHER"
