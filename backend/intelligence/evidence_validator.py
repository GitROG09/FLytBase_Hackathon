from backend.intelligence.evidence_schema import (
    EvidenceExtraction,
)


class EvidenceGroundingError(Exception):
    pass


def validate_evidence_grounding(
    extraction: EvidenceExtraction,
    document_content: str,
) -> None:

    normalized_document = document_content.lower()

    for evidence in extraction.evidence:

        supporting_text = (
            evidence.supporting_text
            .strip()
            .lower()
        )

        if not supporting_text:
            raise EvidenceGroundingError(
                "Evidence has empty supporting text"
            )

        if supporting_text not in normalized_document:
            raise EvidenceGroundingError(
                "Supporting text was not found "
                "in source document."
            )