.PHONY: install ingest demo run test lint
install:
	uv sync --extra dev
ingest:
	uv run python -m app.rag.ingest
demo:
	uv run python -m app.cli --ticket "I cannot log in to AWS. AccessDenied is blocking production work."
run:
	uv run uvicorn app.main:app --reload
test:
	uv run pytest
lint:
	uv run ruff check app tests evals
