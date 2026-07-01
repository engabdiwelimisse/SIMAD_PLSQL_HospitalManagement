from database.connection.oracle_connection import OracleConnection

connection = OracleConnection.get_connection()

cursor = connection.cursor()

cursor.execute("""
SELECT 'DATABASE OK'
FROM dual
""")

result = cursor.fetchone()

print(result[0])

cursor.close()
connection.close()