from app.state import TicketState


RULES = [
    (("password", "login", "accessdenied", "permission", "iam", "mfa"), ("access", "identity-and-access")),
    (("phishing", "malware", "breach", "token leaked", "credential"), ("security", "security-incident")),
    (("invoice", "charge", "billing", "payment"), ("billing", "payment-or-invoice")),
    (("timeout", "latency", "slow", "unavailable", "outage"), ("availability", "performance-or-outage")),
    (("deploy", "pipeline", "github", "jenkins", "terraform"), ("devops", "deployment-or-cicd")),
    (("database", "postgres", "sql", "connection pool"), ("data", "database")),
    (("dns", "vpn", "network", "firewall"), ("network", "connectivity")),
]


def classifier_node(state: TicketState) -> dict:
    text = f"{state.get('title', '')} {state.get('cleaned_description', '')}".lower()
    category, subcategory = "general", "uncategorized"
    for words, result in RULES:
        if any(word in text for word in words):
            category, subcategory = result
            break
    confidence = 0.90 if category != "general" else 0.55
    return {
        "category": category,
        "subcategory": subcategory,
        "classification_confidence": confidence,
        "step_log": [f"Classifier: {category}/{subcategory}"],
    }
