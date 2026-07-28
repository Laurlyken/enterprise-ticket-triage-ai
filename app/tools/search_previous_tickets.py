from app.rag.retriever import search_local


def search_previous_tickets(query: str) -> list[dict]:
    return search_local(query, source_type="ticket_history")
