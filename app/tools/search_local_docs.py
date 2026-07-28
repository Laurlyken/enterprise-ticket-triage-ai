from app.rag.retriever import search_local


def search_local_docs(query: str) -> list[dict]:
    return search_local(query, source_type="knowledge_base")
