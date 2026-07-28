from app.state import TicketState


def validator_node(state: TicketState) -> dict:
    errors: list[str] = []
    for key in ("ticket_id", "category", "priority", "assigned_team", "proposed_resolution"):
        if not state.get(key):
            errors.append(f"Missing required field: {key}")
    if state.get("security_risk") and state.get("assigned_team") != "Security Operations":
        errors.append("Security ticket must route to Security Operations")
    if state.get("resolution_confidence", 0.0) < 0.5 and not state.get("escalation_required"):
        errors.append("Low-confidence resolution must be escalated")
    return {
        "validation_passed": not errors,
        "validation_errors": errors,
        "step_log": ["Validator: passed" if not errors else f"Validator: {len(errors)} issue(s)"],
    }
