import re
import uuid

from app.state import TicketState


def intake_node(state: TicketState) -> dict:
    raw = state.get("description", "").strip()
    cleaned = re.sub(r"\s+", " ", raw)
    summary = cleaned[:197] + "..." if len(cleaned) > 200 else cleaned
    return {
        "ticket_id": state.get("ticket_id") or f"TKT-{uuid.uuid4().hex[:8].upper()}",
        "cleaned_description": cleaned,
        "summary": summary,
        "step_log": ["Intake: normalized ticket content"],
    }
