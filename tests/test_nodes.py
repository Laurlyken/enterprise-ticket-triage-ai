from app.nodes.classifier import classifier_node
from app.nodes.priority import priority_node
from app.nodes.security import security_node


def test_security_ticket_classification_and_priority():
    state = {"title": "Leaked token", "cleaned_description": "A token leaked in production", "customer_tier": "enterprise"}
    state.update(classifier_node(state))
    state.update(priority_node(state))
    state.update(security_node(state))
    assert state["category"] == "security"
    assert state["priority"] == "P1"
    assert state["security_risk"] is True
