from functools import lru_cache

from app.config import get_settings


class FakeChatModel:
    """Marker used by deterministic local nodes in offline demo mode."""

    is_fake = True


@lru_cache
def get_chat_model():
    settings = get_settings()
    if settings.monk_model.lower() == "fake":
        return FakeChatModel()

    from langchain_aws import ChatBedrockConverse

    kwargs = {
        "model": settings.bedrock_chat_model_id,
        "region_name": settings.aws_region,
        "temperature": 0,
    }
    if settings.bedrock_guardrail_id:
        kwargs["guardrail_config"] = {
            "guardrailIdentifier": settings.bedrock_guardrail_id,
            "guardrailVersion": settings.bedrock_guardrail_version,
            "trace": "enabled",
        }
    return ChatBedrockConverse(**kwargs)
