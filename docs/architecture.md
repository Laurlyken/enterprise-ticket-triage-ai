# Architecture

```text
START
  -> Planner
  -> Intake
  -> Classifier
  -> Priority
  -> Security
  -> Researcher (local RAG + ticket history + optional Tavily)
  -> Writer
  -> Escalation
  -> Router
  -> Validator
  -> Formatter
  -> END
```

`app/state.py` is the single source of truth for shared workflow state. Every node returns a partial state update. Deterministic fake mode keeps local development reproducible; AWS Bedrock can replace deterministic behavior incrementally.
