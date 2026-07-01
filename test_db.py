import sys, os
sys.path.append(os.path.abspath('.'))
from database.connection.oracle_connection import OracleConnection
conn = OracleConnection.get_connection()
cur = conn.cursor()
cur.execute("SELECT constraint_name, search_condition FROM user_constraints WHERE table_name = 'APPOINTMENTS' AND constraint_type = 'C'")
print(cur.fetchall())
