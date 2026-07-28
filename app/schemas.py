from pydantic import BaseModel, Field


class TicketRequest(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5, max_length=10_000)
    requester_name: str = ""
    requester_email: str = ""
    customer_tier: str = "standard"
    product: str = ""
    environment: str = ""


class TriageResponse(BaseModel):
    result: dict
    step_log: list[str]
