# Ticket Triage Multi-Agent

An enterprise-style support-ticket triage project built with **LangGraph, LangChain, AWS Bedrock, RAG, Tavily, FastAPI, LangSmith, PostgreSQL, and pgvector**.

## What it does

The system plans a triage workflow, normalizes a ticket, classifies it, assigns priority, detects security risk, retrieves relevant internal knowledge, drafts a resolution, decides escalation, routes ownership, validates the result, and returns a structured response.

```text
Planner → Intake → Classifier → Priority → Security → Researcher
        → Writer → Escalation → Router → Validator → Formatter
```

## Repository map

```text
app/
  graph.py                 LangGraph assembly
  state.py                 shared TicketState
  nodes/                   one module per agent or deterministic node
  prompts/                 reusable agent prompts
  rag/                     chunking, ingestion, local retrieval
  tools/                   internal docs, ticket history, Tavily
  ui/                      browser interface
data/
  knowledge_base/          fake enterprise runbooks
  previous_tickets/        fake resolved tickets
docs/
  prompt_library.md        Cursor classroom prompt library
  architecture.md
evals/                     golden set and end-to-end evaluation
tests/                     unit and API tests
.github/workflows/ci.yml    GitHub Actions
```

## Run locally in fake mode

1. Install `uv` and Python 3.11.
2. Copy `.env.example` to `.env` if needed. The included local `.env` already uses `MONK_MODEL=fake`.
3. Install dependencies:

```bash
uv sync --extra dev
```

4. Build the local RAG index:

```bash
uv run python -m app.rag.ingest
```

5. Run a CLI ticket:

```bash
uv run python -m app.cli --title "AWS access denied" --ticket "I cannot assume the production role. AccessDenied is blocking work."
```

6. Start the web app:

```bash
uv run uvicorn app.main:app --reload
```

Open `http://localhost:8000`.

## Connect AWS Bedrock

Set `MONK_MODEL` to a non-fake value, configure AWS credentials through the AWS CLI or an IAM role, and provide `BEDROCK_CHAT_MODEL_ID`. Guardrails are optional through `BEDROCK_GUARDRAIL_ID` and `BEDROCK_GUARDRAIL_VERSION`.

## Prompt library

The complete step-by-step Cursor prompt library is included at:

```text
docs/prompt_library.md
```

## Safety

Never commit `.env`. Do not paste passwords, API keys, tokens, customer secrets, or regulated personal data into test tickets.
