from app.state import TicketState


def priority_node(state: TicketState) -> dict:
    text = f"{state.get('title', '')} {state.get('cleaned_description', '')}".lower()
    high_impact = ("all users", "company-wide", "production down", "outage", "data loss")
    medium_impact = ("multiple users", "production", "customer blocked")
    impact = "high" if any(x in text for x in high_impact) else "medium" if any(x in text for x in medium_impact) else "low"
    urgency = "high" if any(x in text for x in ("urgent", "immediately", "down", "breach", "cannot work")) else "medium"
    tier = state.get("customer_tier", "standard").lower()
    if state.get("category") == "security" or impact == "high":
        priority = "P1"
    elif impact == "medium" or (urgency == "high" and tier in {"premium", "enterprise"}):
        priority = "P2"
    elif urgency == "medium":
        priority = "P3"
    else:
        priority = "P4"
    return {
        "impact": impact,
        "urgency": urgency,
        "severity": priority,
        "priority": priority,
        "priority_confidence": 0.85,
        "step_log": [f"Priority: {priority} ({impact} impact, {urgency} urgency)"],
    }
