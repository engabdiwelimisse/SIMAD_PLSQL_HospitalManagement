from database.connection.oracle_connection import OracleConnection

connection = OracleConnection.get_connection()

cursor = connection.cursor()

cursor.execute(
    """
    SELECT table_name
    FROM user_tables
    ORDER BY table_name
    """
)

for row in cursor:

    print(row[0])

cursor.close()

connection.close()