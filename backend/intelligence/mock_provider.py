import json

from backend.intelligence.llm_client import LLMProvider


class MockLLMProvider(LLMProvider):

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        response = {
            "account_id": "northline-grid",
            "source_file": (
                "09_transcript_security_procurement_signoff.md"
            ),
            "evidence": [
                {
                    "account_id": "northline-grid",
                    "evidence_type": "renewal",
                    "claim": (
                        "Procurement approval remains a "
                        "dependency for the renewal process."
                    ),
                    "signal": "negative",
                    "severity": "medium",
                    "source_file": (
                        "09_transcript_security_procurement_signoff.md"
                    ),
                    "source_date": "2026-08-06",
                    "source_type": "transcript",
                    "supporting_text": (
                        "I wanted a dedicated session on the hardware-sourcing "
                        "question rather than picking it up as a side item on "
                        "other calls, given where things stand internally."
                    ),
                    "confidence": 0.92,
                }
            ],
        }

        return json.dumps(response)