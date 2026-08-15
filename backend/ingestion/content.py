import hashlib
from typing import Any

from backend.ingestion.normalizer import extract_json


def extract_document_content(result: Any) -> str:
    """
    Extract raw markdown content from get_account_document.
    """

    if getattr(result, "is_error", False):
        raise RuntimeError(f"MCP tool returned an error: {result}")

    content = getattr(result, "content", None)

    if not content:
        raise ValueError("MCP response contains no content")

    for item in content:
        text = getattr(item, "text", None)
        if text:
            return text

    raise ValueError(
        "Could not find document content in MCP response"
    )


def calculate_content_hash(content: str) -> str:
    """
    Generate a stable SHA-256 hash for document content.
    """

    return hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()