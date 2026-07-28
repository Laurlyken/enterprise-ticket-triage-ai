from app.config import get_settings


def tavily_search(query: str) -> list[dict]:
    settings = get_settings()
    if not settings.enable_external_search or not settings.tavily_api_key:
        return []
    from tavily import TavilyClient

    response = TavilyClient(api_key=settings.tavily_api_key).search(query=query, max_results=3)
    return [
        {
            "source": item.get("url", ""),
            "source_type": "web",
            "text": item.get("content", ""),
            "score": float(item.get("score", 0.0)),
        }
        for item in response.get("results", [])
    ]
