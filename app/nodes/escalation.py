from app.state import TicketState


def escalation_node(state: TicketState) -> dict:
    reasons: list[str] = []
    if state.get("security_risk"):
        reasons.append("suspected security incident")
    if state.get("priority") in {"P1", "P2"}:
        reasons.append(f"high priority {state.get('priority')}")
    if state.get("resolution_confidence", 0.0) < 0.5:
        reasons.append("low resolution confidence")
    if state.get("retrieval_confidence", 0.0) < 0.15:
        reasons.append("insufficient internal evidence")
    required = bool(reasons)
    return {
        "escalation_required": required,
        "escalation_reason": "; ".join(reasons) if reasons else "Automated response is sufficiently grounded",
        "step_log": ["Escalation: required" if required else "Escalation: not required"],
    }
