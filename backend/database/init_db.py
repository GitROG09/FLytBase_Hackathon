from pathlib import Path

from backend.database.connection import get_connection


def main():
    schema_path = (
        Path(__file__).parent / "schema.sql"
    )

    schema = schema_path.read_text(
        encoding="utf-8"
    )

    print("Connecting to PostgreSQL...")

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(schema)

        connection.commit()

    print("✅ Database schema created successfully.")


if __name__ == "__main__":
    main()