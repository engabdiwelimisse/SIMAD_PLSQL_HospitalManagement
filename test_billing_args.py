import sys, os
sys.path.append(os.path.abspath('.'))
from database.connection.oracle_connection import OracleConnection
conn = OracleConnection.get_connection()
cur = conn.cursor()
cur.execute("SELECT object_name, argument_name, data_type, in_out FROM user_arguments WHERE object_name IN ('GENERATE_BILL', 'PROCESS_PAYMENT', 'CALCULATE_BILL') ORDER BY object_name, position")
for row in cur.fetchall(): print(row)
cur.close()
conn.close()
