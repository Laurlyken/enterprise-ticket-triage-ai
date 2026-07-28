from operator import add
from typing import Annotated, TypedDict


class TicketState(TypedDict, total=False):
    """Shared state passed through every LangGraph node."""

    ticket_id: str
    title: str
    description: str
    cleaned_description: str
    summary: str
    requester_name: str
    requester_email: str
    customer_tier: str
    product: str
    environment: str

    plan: list[dict]
    category: str
    subcategory: str
    classification_confidence: float
    impact: str
    urgency: str
    severity: str
    priority: str
    priority_confidence: float
    security_risk: bool
    security_reason: str

    findings: list[dict]
    retrieval_confidence: float
    proposed_resolution: str
    customer_response: str
    internal_notes: str
    resolution_confidence: float

    escalation_required: bool
    escalation_reason: str
    assigned_team: str
    validation_passed: bool
    validation_errors: list[str]
    final_response: dict
    retry_count: int

    step_log: Annotated[list[str], add]
