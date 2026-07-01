import sys, os
sys.path.append(os.path.abspath('.'))
from database.connection.oracle_connection import OracleConnection

conn = OracleConnection.get_connection()
cur = conn.cursor()
cur.execute("SELECT object_name, status FROM user_objects WHERE object_name IN ('UPDATE_APPOINTMENT', 'CANCEL_APPOINTMENT')")
print(cur.fetchall())
cur.close()
conn.close()
