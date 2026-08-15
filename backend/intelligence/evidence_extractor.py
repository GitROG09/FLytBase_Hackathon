import json

from backend.intelligence.evidence_schema import (
    EvidenceExtraction,
    Evidence,
    DocumentExtraction,
)
from backend.intelligence.llm_client import (
    LLMProvider,
)
from backend.intelligence.evidence_validator import (
    validate_evidence_grounding,
)


SYSTEM_PROMPT = """
You are a factual evidence extraction system for a Customer Success
intelligence platform.

Extract only decision-relevant facts explicitly supported by the
provided customer document.

IMPORTANT RULES:

1. Do not determine overall account health.
2. Do not predict churn.
3. Do not recommend actions.
4. Do not invent facts.
5. Do not introduce new evidence categories.
6. Use only the allowed evidence_type values.
7. signal must be positive, negative, neutral, or mixed.
8. severity must be low, medium, high, or null.
9. confidence must be a numeric value from 0.0 to 1.0.
10. supporting_text MUST be copied exactly from the document.
11. The supporting_text must directly support the claim.
12. Do not make a claim broader than the supporting text.
13. Prefer short, highly specific claims.
14. If a fact cannot be directly supported by the document,
    do not extract it.
15. Do not generate account_id, source_file, source_type,
    or source_date. Those are supplied by the application.

Allowed evidence types:

- stakeholder
- sentiment
- renewal
- risk
- opportunity
- usage
- product
- support
- relationship
- commitment
- competitive
- commercial

For every evidence item, ask yourself:

"Could a human reviewer read the supporting_text and reasonably
verify the claim without needing additional information?"

If the answer is no, do not extract the evidence.
"""


class EvidenceExtractor:

    def __init__(self, provider: LLMProvider):
        self.provider = provider

    async def extract(
        self,
        account_id: str,
        source_file: str,
        document_content: str,
        source_type: str,
        source_date: str | None,
        custom_prompt: str | None = None,
        validate_grounding: bool = True,
    ) -> EvidenceExtraction:

        if custom_prompt:
            user_prompt = custom_prompt
        else:
            user_prompt = f"""
Account ID:
{account_id}

Source file:
{source_file}

Source type:
{source_type}

Source date:
{source_date}

Document:
--------------------
{document_content}
--------------------

Extract evidence from this document.
"""

        response = await self.provider.generate(
            SYSTEM_PROMPT,
            user_prompt,
        )

        try:
            data = json.loads(response)
        except json.JSONDecodeError as exc:
            raise ValueError(
                "LLM returned invalid JSON"
            ) from exc

        extraction = EvidenceExtraction.model_validate(
            data
        )

        if validate_grounding:
            validate_evidence_grounding(
                extraction,
                document_content,
            )

        return extraction