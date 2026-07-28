from app.state import TicketState


INDICATORS = (
    "phishing", "malware", "ransomware", "credential leaked", "token leaked",
    "unauthorized access", "data breach", "secret exposed",
)


def security_node(state: TicketState) -> dict:
    text = f"{state.get('title', '')} {state.get('cleaned_description', '')}".lower()
    matches = [item for item in INDICATORS if item in text]
    risk = bool(matches) or state.get("category") == "security"
    reason = ", ".join(matches) if matches else ("Security category detected" if risk else "No explicit security indicators")
    return {
        "security_risk": risk,
        "security_reason": reason,
        "step_log": ["Security: incident indicators detected" if risk else "Security: no incident indicators detected"],
    }
