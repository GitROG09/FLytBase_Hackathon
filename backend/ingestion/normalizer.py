import json
from typing import Any


def extract_json(result: Any) -> Any:
    """
    Extract JSON data from an MCP CallToolResult.

    The FlytBase MCP response currently arrives as:
        CallToolResult
        └── content
             └── TextContent
                  └── text = JSON string
    """

    if getattr(result, "is_error", False):
        raise RuntimeError(f"MCP tool returned an error: {result}")

    content = getattr(result, "content", None)

    if not content:
        raise ValueError("MCP response contains no content")

    for item in content:
        text = getattr(item, "text", None)

        if text:
            try:
                return json.loads(text)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    "MCP returned text that is not valid JSON"
                ) from exc

    raise ValueError("No JSON text found in MCP response")


def normalize_account(raw: dict[str, Any]) -> dict[str, Any]:
    """
    Normalize one raw FlytBase account into our internal representation.
    """

    return {
        "id": raw.get("id"),
        "account_id": raw.get("accountId"),
        "name": raw.get("name"),
        "category": raw.get("category"),
        "category_folder": raw.get("categoryFolder"),
        "vertical": raw.get("vertical"),
        "region": raw.get("region"),
        "arr": raw.get("arr"),
        "docks": raw.get("docks"),
        "crm_health": raw.get("health"),
        "crm_sentiment": raw.get("sentiment"),
        "tier": raw.get("tier"),
        "cs_owner": raw.get("csOwner"),
        "se_owner": raw.get("seOwner"),
        "champion_tagged": raw.get("championTagged"),
    }


def normalize_accounts(result: Any) -> list[dict[str, Any]]:
    """
    Convert the MCP list_accounts result into normalized accounts.
    """

    raw_accounts = extract_json(result)

    if not isinstance(raw_accounts, list):
        raise ValueError(
            "Expected list_accounts to return a list"
        )

    normalized = [
        normalize_account(account)
        for account in raw_accounts
    ]

    return normalized


def normalize_document(raw: dict[str, Any]) -> dict[str, Any]:
    """
    Normalize one account document metadata record.
    """

    return {
        "file": raw.get("file"),
        "title": raw.get("title"),
        "type": raw.get("type"),
        "date": raw.get("date"),
    }


def normalize_documents(result: Any) -> list[dict[str, Any]]:
    """
    Normalize the result of list_account_documents.
    """

    raw_documents = extract_json(result)

    if not isinstance(raw_documents, list):
        raise ValueError(
            "Expected list_account_documents to return a list"
        )

    return [
        normalize_document(document)
        for document in raw_documents
    ]


def normalize_usage_record(
    raw: dict[str, Any]
) -> dict[str, Any]:
    """
    Normalize one monthly usage record.
    """

    return {
        "month": raw.get("month"),
        "flight_hours": raw.get("flightHours"),
        "missions": raw.get("missions"),
    }


def normalize_usage(result: Any) -> list[dict[str, Any]]:
    """
    Normalize the result of get_account_usage.
    """

    raw_usage = extract_json(result)

    if not isinstance(raw_usage, list):
        raise ValueError(
            "Expected get_account_usage to return a list"
        )

    return [
        normalize_usage_record(record)
        for record in raw_usage
    ]