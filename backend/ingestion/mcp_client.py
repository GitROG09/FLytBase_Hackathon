import os
from typing import Any

import httpx
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


load_dotenv()


class FlytBaseMCPClient:
    """Client for the FlytBase Customer Success MCP server."""

    def __init__(self):
        self.url = os.getenv("FLYTBASE_MCP_URL")
        self.token = os.getenv("FLYTBASE_MCP_TOKEN")

        if not self.url:
            raise RuntimeError("FLYTBASE_MCP_URL is missing")

        if not self.token:
            raise RuntimeError("FLYTBASE_MCP_TOKEN is missing")

    async def _call(
        self,
        tool_name: str,
        arguments: dict[str, Any] | None = None,
    ):
        headers = {
            "Authorization": f"Bearer {self.token}"
        }

        async with httpx.AsyncClient(
            headers=headers,
            follow_redirects=True,
            timeout=60.0,
        ) as http_client:

            async with streamable_http_client(
                self.url,
                http_client=http_client,
            ) as (read_stream, write_stream):

                async with ClientSession(
                    read_stream,
                    write_stream
                ) as session:

                    await session.initialize()

                    result = await session.call_tool(
                        tool_name,
                        arguments or {}
                    )

                    return result

    # --------------------------------------------------
    # Customer Success tools
    # --------------------------------------------------

    async def list_accounts(self):
        return await self._call("list_accounts")

    async def get_account(self, account_id: str):
        return await self._call(
            "get_account",
            {"id": account_id}
        )

    async def list_account_documents(self, account_id: str):
        return await self._call(
            "list_account_documents",
            {"id": account_id}
        )

    async def get_account_document(
        self,
        account_id: str,
        file_name: str,
    ):
        return await self._call(
            "get_account_document",
            {
                "id": account_id,
                "file": file_name,
            }
        )

    async def search_documents(self, query: str):
        return await self._call(
            "search_documents",
            {"query": query}
        )

    async def get_account_usage(self, account_id: str):
        return await self._call(
            "get_account_usage",
            {"id": account_id}
        )