from typing import Literal

from pydantic import BaseModel, Field


EvidenceType = Literal[
    "stakeholder",
    "sentiment",
    "renewal",
    "risk",
    "opportunity",
    "usage",
    "product",
    "support",
    "relationship",
    "commitment",
    "competitive",
    "commercial",
]

Signal = Literal[
    "positive",
    "negative",
    "neutral",
    "mixed",
]

Severity = Literal[
    "low",
    "medium",
    "high",
]


class ExtractedEvidence(BaseModel):
    evidence_type: EvidenceType

    claim: str = Field(min_length=10)

    signal: Signal

    severity: Severity | None = None

    supporting_text: str = Field(min_length=5)

    confidence: float = Field(
        ge=0.0,
        le=1.0
    )


class Evidence(BaseModel):
    account_id: str

    evidence_type: EvidenceType

    claim: str

    signal: Signal

    severity: Severity | None = None

    source_file: str

    source_date: str | None = None

    source_type: str

    supporting_text: str

    confidence: float


class EvidenceExtraction(BaseModel):
    evidence: list[ExtractedEvidence]


class DocumentExtraction(BaseModel):
    account_id: str
    source_file: str
    evidence: list[Evidence]