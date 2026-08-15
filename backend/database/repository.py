from typing import Any

from backend.database.connection import get_connection


class Repository:
    """Persistence layer for normalized FlytBase source data."""

    def upsert_accounts(
        self,
        accounts: list[dict[str, Any]],
    ) -> int:
        query = """
            INSERT INTO accounts (
                id,
                account_id,
                name,
                category,
                category_folder,
                vertical,
                region,
                arr,
                docks,
                crm_health,
                crm_sentiment,
                tier,
                cs_owner,
                se_owner,
                champion_tagged,
                updated_at
            )
            VALUES (
                %(id)s,
                %(account_id)s,
                %(name)s,
                %(category)s,
                %(category_folder)s,
                %(vertical)s,
                %(region)s,
                %(arr)s,
                %(docks)s,
                %(crm_health)s,
                %(crm_sentiment)s,
                %(tier)s,
                %(cs_owner)s,
                %(se_owner)s,
                %(champion_tagged)s,
                NOW()
            )
            ON CONFLICT (id)
            DO UPDATE SET
                account_id = EXCLUDED.account_id,
                name = EXCLUDED.name,
                category = EXCLUDED.category,
                category_folder = EXCLUDED.category_folder,
                vertical = EXCLUDED.vertical,
                region = EXCLUDED.region,
                arr = EXCLUDED.arr,
                docks = EXCLUDED.docks,
                crm_health = EXCLUDED.crm_health,
                crm_sentiment = EXCLUDED.crm_sentiment,
                tier = EXCLUDED.tier,
                cs_owner = EXCLUDED.cs_owner,
                se_owner = EXCLUDED.se_owner,
                champion_tagged = EXCLUDED.champion_tagged,
                updated_at = NOW()
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.executemany(query, accounts)

            connection.commit()

        return len(accounts)

    def upsert_documents(
        self,
        account_id: str,
        documents: list[dict[str, Any]],
    ) -> int:
        query = """
            INSERT INTO documents (
                account_id,
                file,
                title,
                type,
                document_date,
                updated_at
            )
            VALUES (
                %(account_id)s,
                %(file)s,
                %(title)s,
                %(type)s,
                %(date)s,
                NOW()
            )
            ON CONFLICT (account_id, file)
            DO UPDATE SET
                title = EXCLUDED.title,
                type = EXCLUDED.type,
                document_date = EXCLUDED.document_date,
                is_available = TRUE,
                updated_at = NOW()
        """

        records = [
            {
                "account_id": account_id,
                **document,
            }
            for document in documents
        ]

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.executemany(query, records)

            connection.commit()

        return len(documents)

    def upsert_usage(
        self,
        account_id: str,
        usage: list[dict[str, Any]],
    ) -> int:
        query = """
            INSERT INTO usage (
                account_id,
                month,
                flight_hours,
                missions,
                updated_at
            )
            VALUES (
                %(account_id)s,
                %(month)s,
                %(flight_hours)s,
                %(missions)s,
                NOW()
            )
            ON CONFLICT (account_id, month)
            DO UPDATE SET
                flight_hours = EXCLUDED.flight_hours,
                missions = EXCLUDED.missions,
                updated_at = NOW()
        """

        records = [
            {
                "account_id": account_id,
                **record,
                "month": record["month"] + "-01",
            }
            for record in usage
        ]

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.executemany(query, records)

            connection.commit()

        return len(usage)


    def update_document_content(
        self,
        account_id: str,
        file_name: str,
        content: str,
        content_hash: str,
    ) -> None:

        query = """
            UPDATE documents
            SET
                content = %s,
                content_hash = %s,
                is_available = TRUE,
                updated_at = NOW()
            WHERE account_id = %s
            AND file = %s
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    query,
                    (
                        content,
                        content_hash,
                        account_id,
                        file_name,
                    ),
                )

            connection.commit()


    def get_document(
        self,
        account_id: str,
        file_name: str,
    ):
        query = """
            SELECT
                id,
                account_id,
                file,
                content_hash,
                is_available
            FROM documents
            WHERE account_id = %s
            AND file = %s
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    query,
                    (account_id, file_name),
                )

                row = cursor.fetchone()

        if not row:
            return None

        return {
            "id": row[0],
            "account_id": row[1],
            "file": row[2],
            "content_hash": row[3],
            "is_available": row[4],
        }


    def mark_document_unavailable(
        self,
        account_id: str,
        file_name: str,
    ):
        query = """
            UPDATE documents
            SET
                is_available = FALSE,
                updated_at = NOW()
            WHERE account_id = %s
            AND file = %s
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    query,
                    (account_id, file_name),
                )

            connection.commit()


    def mark_document_available(
        self,
        account_id: str,
        file_name: str,
    ):
        query = """
            UPDATE documents
            SET
                is_available = TRUE,
                updated_at = NOW()
            WHERE account_id = %s
            AND file = %s
        """

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    query,
                    (account_id, file_name),
                )

            connection.commit()