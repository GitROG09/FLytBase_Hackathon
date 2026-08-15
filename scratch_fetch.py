import asyncio
from backend.ingestion.mcp_client import FlytBaseMCPClient
from backend.ingestion.content import extract_document_content

async def main():
    client = FlytBaseMCPClient()
    result = await client.get_account_document(
        "northline-grid",
        "09_transcript_security_procurement_signoff.md"
    )
    content = extract_document_content(result)
    print(content)

if __name__ == "__main__":
    asyncio.run(main())
