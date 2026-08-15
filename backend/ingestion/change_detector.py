from typing import Any

from backend.database.repository import Repository


class DocumentChangeDetector:

    def __init__(self, repository: Repository):
        self.repository = repository

    def classify(
        self,
        account_id: str,
        document: dict[str, Any],
        current_hash: str,
    ) -> str:
        """
        Determine whether a document is new, changed,
        or unchanged.
        """

        file_name = document["file"]

        existing = self.repository.get_document(
            account_id,
            file_name,
        )

        if existing is None:
            return "new"

        old_hash = existing["content_hash"]

        if old_hash != current_hash:
            return "changed"

        return "unchanged"

    def detect_removed(
        self,
        account_id: str,
        current_documents: list[dict[str, Any]],
    ) -> list[str]:
        """
        Detect documents that exist in our database but
        are no longer present in the current MCP inventory.
        """

        current_files = {
            document["file"]
            for document in current_documents
        }

        existing_files = self._get_existing_files(
            account_id
        )

        return sorted(
            existing_files - current_files
        )

    def _get_existing_files(
        self,
        account_id: str,
    ) -> set[str]:

        query = """
            SELECT file
            FROM documents
            WHERE account_id = %s
              AND is_available = TRUE
        """

        from backend.database.connection import get_connection

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    query,
                    (account_id,),
                )

                rows = cursor.fetchall()

        return {
            row[0]
            for row in rows
        }