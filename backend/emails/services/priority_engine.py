def detect_priority(text, intent):
    text_lower = text.lower()

    high_keywords = ["urgent", "asap", "immediately", "critical", "escalate"]
    medium_keywords = ["soon", "important", "follow up"]

    if any(word in text_lower for word in high_keywords):
        return "high"

    if any(word in text_lower for word in medium_keywords):
        return "medium"

    if intent == "complaint":
        return "high"

    return "low"
