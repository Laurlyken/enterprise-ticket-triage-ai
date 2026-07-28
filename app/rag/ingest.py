import json
from pathlib import Path

from app.config import get_settings
from app.rag.chunking import chunk_text


def build_local_index() -> Path:
    settings = get_settings()
    rows: list[dict] = []
    sources = ((settings.documents_path, "knowledge_base"), (settings.previous_tickets_path, "ticket_history"))
    for base, source_type in sources:
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            for index, chunk in enumerate(chunk_text(text, settings.chunk_size, settings.chunk_overlap)):
                rows.append({
                    "id": f"{path.stem}-{index}",
                    "source": str(path),
                    "source_type": source_type,
                    "text": chunk,
                })
    settings.vector_store_path.mkdir(parents=True, exist_ok=True)
    output = settings.vector_store_path / "index.json"
    output.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return output


if __name__ == "__main__":
    print(build_local_index())
