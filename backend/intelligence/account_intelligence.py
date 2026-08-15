from pydantic import BaseModel, Field
from typing import Literal


class AccountIntelligence(BaseModel):

    account_id: str

    health: Literal[
        "Healthy",
        "Watch",
        "At Risk",
        "Churned",
    ]

    health_reason: str

    renewal_status: str

    top_risks: list[str] = Field(
        default_factory=list
    )

    opportunities: list[str] = Field(
        default_factory=list
    )

    next_actions: list[str] = Field(
        default_factory=list
    )

    stakeholder_summary: str = ""

    usage_summary: str = ""

    evidence_ids: list[str] = Field(
        default_factory=list
    )