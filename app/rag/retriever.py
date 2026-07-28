import json
import math
import re
from collections import Counter

from app.config import get_settings
from app.rag.ingest import build_local_index


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_-]+", text.lower())


def _cosine(query: str, document: str) -> float:
    q = Counter(_tokens(query))
    d = Counter(_tokens(document))
    if not q or not d:
        return 0.0
    numerator = sum(q[token] * d[token] for token in q.keys() & d.keys())
    denominator = math.sqrt(sum(v * v for v in q.values())) * math.sqrt(sum(v * v for v in d.values()))
    return numerator / denominator if denominator else 0.0


def search_local(query: str, top_k: int | None = None, source_type: str | None = None) -> list[dict]:
    settings = get_settings()
    index_path = settings.vector_store_path / "index.json"
    if not index_path.exists():
        build_local_index()
    rows = json.loads(index_path.read_text(encoding="utf-8"))
    scored: list[dict] = []
    for row in rows:
        if source_type and row["source_type"] != source_type:
            continue
        score = _cosine(query, row["text"])
        if score > 0:
            scored.append({**row, "score": round(score, 3)})
    return sorted(scored, key=lambda item: item["score"], reverse=True)[: top_k or settings.retrieval_top_k]
