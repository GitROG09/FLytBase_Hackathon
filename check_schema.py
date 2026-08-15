from backend.database.connection import get_connection

connection = get_connection()

with connection.cursor() as cursor:
    cursor.execute("""
        SELECT column_name
        FROM information_schema.columns
        WHERE table_name = 'accounts'
        ORDER BY ordinal_position
    """)

    columns = cursor.fetchall()

print("Accounts table columns:")
for column in columns:
    print("-", column[0])

connection.close()