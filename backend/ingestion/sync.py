from backend.database.repository import Repository
from backend.ingestion.change_detector import (
    DocumentChangeDetector,
)
from backend.ingestion.content import (
    calculate_content_hash,
    extract_document_content,
)
from backend.ingestion.mcp_client import (
    FlytBaseMCPClient,
)
from backend.ingestion.normalizer import (
    normalize_documents,
    normalize_usage,
)


class AccountSyncService:

    def __init__(
        self,
        client: FlytBaseMCPClient,
        repository: Repository,
    ):
        self.client = client
        self.repository = repository
        self.detector = DocumentChangeDetector(
            repository
        )

    async def sync_account(
        self,
        account_id: str,
    ) -> dict:

        print(
            f"\n{'=' * 60}"
        )
        print(
            f"Syncing account: {account_id}"
        )
        print(
            f"{'=' * 60}"
        )

        # --------------------------------------------------
        # 1. Document inventory
        # --------------------------------------------------

        inventory_result = (
            await self.client.list_account_documents(
                account_id
            )
        )

        documents = normalize_documents(
            inventory_result
        )

        print(
            f"Documents discovered: "
            f"{len(documents)}"
        )

        new_documents = []
        changed_documents = []
        unchanged_documents = []

        # --------------------------------------------------
        # 2. Process documents
        # --------------------------------------------------

        for document in documents:

            file_name = document["file"]

            print(
                f"\nChecking: {file_name}"
            )

            result = (
                await self.client.get_account_document(
                    account_id,
                    file_name,
                )
            )

            content = extract_document_content(
                result
            )

            content_hash = (
                calculate_content_hash(
                    content
                )
            )

            status = self.detector.classify(
                account_id,
                document,
                content_hash,
            )

            print(
                f"Status: {status}"
            )

            if status == "new":
                new_documents.append(
                    file_name
                )

            elif status == "changed":
                changed_documents.append(
                    file_name
                )

            else:
                unchanged_documents.append(
                    file_name
                )

            # --------------------------------------------------
            # Persist metadata + content
            # --------------------------------------------------

            self.repository.upsert_documents(
                account_id,
                [document],
            )

            self.repository.update_document_content(
                account_id,
                file_name,
                content,
                content_hash,
            )

        # --------------------------------------------------
        # 3. Detect removed documents
        # --------------------------------------------------

        removed_documents = (
            self.detector.detect_removed(
                account_id,
                documents,
            )
        )

        for file_name in removed_documents:
            self.repository.mark_document_unavailable(
                account_id,
                file_name,
            )

        # --------------------------------------------------
        # 4. Usage
        # --------------------------------------------------

        usage_result = (
            await self.client.get_account_usage(
                account_id
            )
        )

        usage = normalize_usage(
            usage_result
        )

        self.repository.upsert_usage(
            account_id,
            usage,
        )

        print(
            f"\nUsage records synced: "
            f"{len(usage)}"
        )

        # --------------------------------------------------
        # 5. Summary
        # --------------------------------------------------

        summary = {
            "account_id": account_id,
            "documents": len(documents),
            "new": len(new_documents),
            "changed": len(changed_documents),
            "unchanged": len(
                unchanged_documents
            ),
            "removed": len(
                removed_documents
            ),
            "usage_records": len(usage),
        }

        print("\nSync summary:")
        print(summary)

        return summary