import sys, os
sys.path.append(os.path.abspath('.'))
from database.connection.oracle_connection import OracleConnection

try:
    conn = OracleConnection.get_connection()
    cur = conn.cursor()
    print("Disabling faulty mutating trigger...")
    cur.execute("ALTER TRIGGER trg_prevent_double_booking DISABLE")
    conn.commit()
    cur.close()
    conn.close()
    print("Trigger disabled successfully.")
except Exception as e:
    print("Error:", e)
