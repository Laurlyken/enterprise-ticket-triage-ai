from app.state import TicketState


TEAM_MAP = {
    "security": "Security Operations",
    "access": "IAM Support",
    "billing": "Billing Operations",
    "availability": "Site Reliability Engineering",
    "devops": "Platform Engineering",
    "data": "Database Engineering",
    "network": "Network Operations",
    "application": "Application Support",
    "general": "Service Desk",
}


def router_node(state: TicketState) -> dict:
    team = TEAM_MAP.get(state.get("category", "general"), "Service Desk")
    if state.get("security_risk"):
        team = "Security Operations"
    return {"assigned_team": team, "step_log": [f"Router: assigned {team}"]}
