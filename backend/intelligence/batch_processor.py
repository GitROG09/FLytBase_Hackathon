import asyncio
import json
from pathlib import Path

from backend.database.connection import get_connection
from backend.intelligence.account_reasoner import (
    reason_about_account,
)
from backend.intelligence.evidence_extractor import (
    EvidenceExtractor,
)
from backend.intelligence.evidence_schema import (
    EvidenceExtraction,
    Evidence,
)
from backend.intelligence.gemini_provider import (
    GeminiProvider,
)


OUTPUT_FILE = Path(
    "data/account_intelligence.json"
)


def get_accounts():

    query = """
        SELECT
            id,
            account_id,
            name,
            arr,
            category,
            vertical,
            crm_health,
            crm_sentiment,
            tier,
            cs_owner,
            se_owner
        FROM accounts
        ORDER BY id;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()


def get_documents(account_id):

    query = """
        SELECT
            file,
            type,
            document_date,
            content
        FROM documents
        WHERE account_id = %s
          AND is_available = TRUE
        ORDER BY file;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (account_id,))
            return cursor.fetchall()


def build_document_bundle(documents):

    parts = []

    for file_name, source_type, source_date, content in documents:

        parts.append(
            f"""
===== SOURCE DOCUMENT =====

FILE: {file_name}
TYPE: {source_type}
DATE: {source_date}

CONTENT:
{content}

===== END SOURCE DOCUMENT =====
"""
        )

    return "\n".join(parts)


def attach_source_metadata(
    extraction,
    documents,
    account_id,
):

    source_map = {
        file_name: {
            "type": source_type,
            "date": (
                str(source_date)
                if source_date
                else None
            ),
            "content": content,
        }
        for (
            file_name,
            source_type,
            source_date,
            content,
        ) in documents
    }

    final_evidence = []

    for item in extraction.evidence:

        matched_file = None

        # Gemini does NOT determine the source filename.
        # We locate the exact supporting text ourselves.
        supporting_text = (
            item.supporting_text.strip().lower()
        )

        for file_name, info in source_map.items():

            document_text = (
                info["content"].lower()
            )

            if supporting_text in document_text:
                matched_file = file_name
                break

        if matched_file is None:

            print(
                f"⚠️ Could not ground evidence: "
                f"{item.claim[:100]}"
            )

            continue

        info = source_map[matched_file]

        final_evidence.append(
            Evidence(
                account_id=account_id,
                evidence_type=item.evidence_type,
                claim=item.claim,
                signal=item.signal,
                severity=item.severity,
                source_file=matched_file,
                source_date=info["date"],
                source_type=info["type"],
                supporting_text=item.supporting_text,
                confidence=item.confidence,
            )
        )

    return final_evidence


async def process_account(
    account,
    extractor,
):

    (
        account_id,
        crm_account_id,
        name,
        arr,
        category,
        vertical,
        crm_health,
        sentiment,
        tier,
        cs_owner,
        se_owner,
    ) = account

    print()
    print("=" * 70)
    print(f"Processing: {name}")
    print(f"Account: {account_id}")
    print("=" * 70)

    documents = get_documents(account_id)

    if not documents:
        print("⚠️ No documents found")
        return None

    print(
        f"Documents: {len(documents)}"
    )

    bundle = build_document_bundle(
        documents
    )

    prompt = f"""
Analyze the following customer account documents.

Account:
- ID: {account_id}
- Name: {name}
- ARR: {arr}
- Lifecycle: {category}
- Vertical: {vertical}
- CRM Health: {crm_health}
- CRM Sentiment: {sentiment}
- Tier: {tier}
- CS Owner: {cs_owner}
- SE Owner: {se_owner}

Extract only factual, decision-relevant evidence.

IMPORTANT:
- Do not produce an overall account health conclusion.
- Do not predict churn.
- Do not invent facts.
- Use only the allowed evidence_type values.
- supporting_text MUST be copied exactly from one of the
  supplied documents.
- supporting_text must directly support the claim.
- Keep claims concise.
- Include meaningful positive AND negative signals.
- Include renewal, risk, opportunity, stakeholder,
  relationship, product, support, commercial and commitment
  evidence when actually supported.
- Ignore generic meeting chatter.
- source_file must be one of the exact FILE values provided.

Allowed evidence types:

stakeholder
sentiment
renewal
risk
opportunity
usage
product
support
relationship
commitment
competitive
commercial

SOURCE DOCUMENTS:

{bundle}
"""

    # We use the existing EvidenceExtractor because it already
    # handles Gemini + Pydantic validation.
    #
    # The account metadata in the prompt gives Gemini portfolio
    # context, while the source documents provide evidence.

    original_system = None

    try:

        # Reuse the existing extractor.
        result = await extractor.extract(
            account_id=account_id,
            source_file="account_document_bundle",
            document_content=bundle,
            source_type="portfolio",
            source_date=None,
            custom_prompt=prompt,
            validate_grounding=False,
        )

    except Exception as exc:

        print(
            f"❌ Gemini extraction failed: {exc}"
        )
        return None

    evidence = attach_source_metadata(
        result,
        documents,
        account_id,
    )

    print(
        f"Evidence accepted: {len(evidence)}"
    )

    intelligence = reason_about_account(
        account_id=account_id,
        evidence=evidence,
    )

    # Add useful portfolio metadata for the dashboard.
    output = intelligence.model_dump()

    output["account_name"] = name
    output["crm_account_id"] = crm_account_id
    output["arr"] = float(arr or 0)
    output["category"] = category
    output["vertical"] = vertical
    output["crm_health"] = crm_health
    output["crm_sentiment"] = sentiment
    output["tier"] = tier
    output["cs_owner"] = cs_owner
    output["se_owner"] = se_owner

    output["evidence"] = [
        evidence_item.model_dump()
        for evidence_item in evidence
    ]

    print(
        f"AI Health: {intelligence.health}"
    )

    return output


async def main():

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    accounts = get_accounts()

    print(
        f"Found {len(accounts)} accounts"
    )

    provider = GeminiProvider()

    extractor = EvidenceExtractor(
        provider
    )

    results = []

    for account in accounts:

        result = await process_account(
            account,
            extractor,
        )

        if result:
            results.append(result)

        # Small delay to avoid hammering the API.
        await asyncio.sleep(1)

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print()
    print("=" * 70)
    print("BATCH COMPLETE")
    print("=" * 70)
    print(
        f"Accounts processed: {len(results)}"
    )
    print(
        f"Output: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    asyncio.run(main())