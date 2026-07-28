from app.state import TicketState


def planner_node(state: TicketState) -> dict:
    text = f"{state.get('title', '')} {state.get('description', '')}".lower()
    technical = any(
        word in text
        for word in ("error", "login", "access", "api", "database", "timeout", "aws", "deploy")
    )
    tasks = [
        {"name": "intake", "required": True, "reason": "Normalize the ticket."},
        {"name": "classification", "required": True, "reason": "Identify issue type."},
        {"name": "priority", "required": True, "reason": "Assess impact and urgency."},
        {"name": "security", "required": True, "reason": "Screen for incident indicators."},
        {"name": "research", "required": technical, "reason": "Retrieve grounded guidance."},
        {"name": "writing", "required": True, "reason": "Draft a safe response."},
        {"name": "escalation", "required": True, "reason": "Decide human handoff."},
        {"name": "routing", "required": True, "reason": "Assign an owning team."},
    ]
    return {"plan": tasks, "step_log": [f"Planner: created {len(tasks)} triage tasks"]}
