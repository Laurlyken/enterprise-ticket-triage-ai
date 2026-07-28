import pytest

from app.rag.chunking import chunk_text


def test_chunk_text_overlaps():
    chunks = chunk_text("x" * 1000, chunk_size=300, overlap=50)
    assert len(chunks) > 3
    assert chunks[0][-50:] == chunks[1][:50]


def test_invalid_chunk_settings():
    with pytest.raises(ValueError):
        chunk_text("hello", chunk_size=100, overlap=100)
