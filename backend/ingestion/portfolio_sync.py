from backend.ingestion.mcp_client import FlytBaseMCPClient
from backend.ingestion.normalizer import normalize_accounts
from backend.database.repository import Repository
from backend.ingestion.sync import AccountSyncService


class PortfolioSyncService:

    def __init__(
        self,
        client: FlytBaseMCPClient,
        repository: Repository,
    ):
        self.client = client
        self.repository = repository

        self.account_sync = AccountSyncService(
            client,
            repository,
        )

    async def sync_portfolio(self):

        print("=" * 60)
        print("STARTING PORTFOLIO SYNC")
        print("=" * 60)

        # Discover current accounts from MCP
        result = await self.client.list_accounts()

        accounts = normalize_accounts(result)

        print(
            f"\nAccounts discovered: {len(accounts)}"
        )

        # Persist account metadata
        self.repository.upsert_accounts(accounts)

        summaries = []

        # Sync each account
        for index, account in enumerate(accounts, start=1):

            account_id = account["id"]

            print(
                f"\n[{index}/{len(accounts)}] "
                f"{account['name']}"
            )

            summary = await self.account_sync.sync_account(
                account_id
            )

            summaries.append(summary)

        print("\n")
        print("=" * 60)
        print("PORTFOLIO SYNC COMPLETE")
        print("=" * 60)

        return summaries