from app.state import TicketState


def formatter_node(state: TicketState) -> dict:
    keys = (
        "ticket_id", "summary", "category", "subcategory", "priority", "security_risk",
        "assigned_team", "escalation_required", "escalation_reason", "proposed_resolution",
        "customer_response", "internal_notes", "validation_passed", "validation_errors",
    )
    final = {key: state.get(key) for key in keys}
    final["evidence"] = [
        {
            "source": finding.get("evidence_source"),
            "type": finding.get("source_type"),
            "score": finding.get("relevance_score"),
        }
        for finding in state.get("findings", [])
    ]
    return {"final_response": final, "step_log": ["Formatter: final response assembled"]}
