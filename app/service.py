import uuid

from app.graph import build_graph, initial_state


async def triage_ticket(ticket: dict) -> dict:
    graph = build_graph()
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    return await graph.ainvoke(initial_state(ticket), config=config)
