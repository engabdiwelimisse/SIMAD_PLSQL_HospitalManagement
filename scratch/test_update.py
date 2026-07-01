import sys, os
sys.path.append(os.path.abspath('.'))

import oracledb
from database.connection.oracle_connection import OracleConnection

try:
    conn = OracleConnection.get_connection()
    cur = conn.cursor()
    import datetime
    
    dt = datetime.datetime.strptime('2026-06-18 10:00', "%Y-%m-%d %H:%M")
    print("Executing UPDATE_APPOINTMENT directly...")
    cur.callproc("UPDATE_APPOINTMENT", [12, dt, 'Scheduled'])
    print("Update successful")
except oracledb.Error as e:
    error_obj, = e.args
    print("ORACLE ERROR MESSAGE:", error_obj.message)
    print("ORACLE ERROR CODE:", error_obj.code)
    print("ORACLE FULL ERROR:", str(e))
except Exception as e:
    print("OTHER ERROR:", str(e))
