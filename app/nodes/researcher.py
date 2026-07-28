from app.config import get_settings
from app.state import TicketState
from app.tools.search_local_docs import search_local_docs
from app.tools.search_previous_tickets import search_previous_tickets
from app.tools.tavily_search import tavily_search


def researcher_node(state: TicketState) -> dict:
    query = " ".join((state.get("title", ""), state.get("cleaned_description", ""), state.get("category", "")))
    results = search_local_docs(query) + search_previous_tickets(query)
    results = sorted(results, key=lambda item: item.get("score", 0.0), reverse=True)[:4]
    confidence = max((item.get("score", 0.0) for item in results), default=0.0)

    settings = get_settings()
    external_allowed = (
        settings.enable_external_search
        and confidence < settings.retrieval_confidence_threshold
        and not state.get("security_risk", False)
    )
    if external_allowed:
        results.extend(tavily_search(query))

    findings = [
        {
            "claim": item["text"][:220],
            "evidence_source": item["source"],
            "evidence_text": item["text"],
            "source_type": item["source_type"],
            "relevance_score": item.get("score", 0.0),
        }
        for item in results
    ]
    return {
        "findings": findings,
        "retrieval_confidence": confidence,
        "step_log": [f"Researcher: collected {len(findings)} grounded findings"],
    }
