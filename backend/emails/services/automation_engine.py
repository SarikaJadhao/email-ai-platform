def suggest_action(intent, priority):
    if intent == "complaint" and priority == "high":
        return "Escalate to senior management and schedule follow-up in 1 day."

    if intent == "followup":
        return "Schedule reminder in 2 days."

    if intent == "meeting":
        return "Attach calendar invite."

    if intent == "job":
        return "Track response and follow up in 5 days."

    return "No specific action required."
