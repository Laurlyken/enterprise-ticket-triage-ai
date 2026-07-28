from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    log_level: str = "INFO"
    monk_model: str = "fake"
    monk_embeddings: str = "fake"

    aws_region: str = "us-east-1"
    aws_profile: str = ""
    bedrock_chat_model_id: str = "amazon.nova-lite-v1:0"
    bedrock_embedding_model_id: str = "amazon.titan-embed-text-v2:0"
    bedrock_guardrail_id: str = ""
    bedrock_guardrail_version: str = "DRAFT"
    bedrock_knowledge_base_id: str = ""

    tavily_api_key: str = ""
    enable_external_search: bool = False
    langsmith_project: str = "ticket-triage-multi-agent"

    vector_store_provider: str = "local"
    vector_store_path: Path = Path("data/vector_store")
    documents_path: Path = Path("data/knowledge_base")
    previous_tickets_path: Path = Path("data/previous_tickets")
    chunk_size: int = 700
    chunk_overlap: int = 100
    retrieval_top_k: int = 4
    retrieval_confidence_threshold: float = 0.40

    postgres_dsn: str = ""
    host: str = "0.0.0.0"
    port: int = 8000


@lru_cache
def get_settings() -> Settings:
    return Settings()
