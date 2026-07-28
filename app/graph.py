import sqlite3
from functools import lru_cache

from langgraph.graph import END, START, StateGraph

from app.nodes.classifier import classifier_node
from app.nodes.escalation import escalation_node
from app.nodes.formatter import formatter_node
from app.nodes.intake import intake_node
from app.nodes.planner import planner_node
from app.nodes.priority import priority_node
from app.nodes.researcher import researcher_node
from app.nodes.router import router_node
from app.nodes.security import security_node
from app.nodes.validator import validator_node
from app.nodes.writer import writer_node
from app.state import TicketState


def route_after_security(state: TicketState) -> str:
    # Security tickets still receive a grounded internal response, but Tavily is disabled by the researcher.
    return "researcher"


@lru_cache
def build_graph():
    builder = StateGraph(TicketState)
    builder.add_node("planner", planner_node)
    builder.add_node("intake", intake_node)
    builder.add_node("classifier", classifier_node)
    builder.add_node("priority", priority_node)
    builder.add_node("security", security_node)
    builder.add_node("researcher", researcher_node)
    builder.add_node("writer", writer_node)
    builder.add_node("escalation", escalation_node)
    builder.add_node("router", router_node)
    builder.add_node("validator", validator_node)
    builder.add_node("formatter", formatter_node)

    builder.add_edge(START, "planner")
    builder.add_edge("planner", "intake")
    builder.add_edge("intake", "classifier")
    builder.add_edge("classifier", "priority")
    builder.add_edge("priority", "security")
    builder.add_conditional_edges("security", route_after_security, {"researcher": "researcher"})
    builder.add_edge("researcher", "writer")
    builder.add_edge("writer", "escalation")
    builder.add_edge("escalation", "router")
    builder.add_edge("router", "validator")
    builder.add_edge("validator", "formatter")
    builder.add_edge("formatter", END)

    try:
        from langgraph.checkpoint.sqlite import SqliteSaver

        connection = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)
        return builder.compile(checkpointer=SqliteSaver(connection))
    except (ImportError, TypeError):
        return builder.compile()


def initial_state(ticket: dict) -> TicketState:
    return {
        **ticket,
        "plan": [],
        "findings": [],
        "validation_errors": [],
        "retry_count": 0,
        "step_log": [],
    }
