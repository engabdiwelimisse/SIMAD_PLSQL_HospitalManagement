import sys, os
sys.path.append(os.path.abspath('.'))
from database.connection.oracle_connection import OracleConnection
conn = OracleConnection.get_connection()
cur = conn.cursor()
cur.execute('ALTER TABLE bills DROP CONSTRAINT CHK_BILL_STATUS')
cur.execute("ALTER TABLE bills ADD CONSTRAINT CHK_BILL_STATUS CHECK (status IN ('Pending','Partially Paid','Paid','Cancelled'))")
print('Constraint updated successfully.')
cur.close()
conn.close()
