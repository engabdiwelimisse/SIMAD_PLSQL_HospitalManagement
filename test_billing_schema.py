import sys, os
sys.path.append(os.path.abspath('.'))
from database.connection.oracle_connection import OracleConnection
conn = OracleConnection.get_connection()
cur = conn.cursor()

def get_table_info(table_name):
    cur.execute(f"SELECT column_name, data_type FROM user_tab_columns WHERE table_name = '{table_name}'")
    cols = cur.fetchall()
    try:
        cur.execute(f"SELECT constraint_name, constraint_type, search_condition FROM user_constraints WHERE table_name = '{table_name}'")
        cons = cur.fetchall()
    except Exception:
        cons = []
    return cols, cons

print('BILLS:', get_table_info('BILLS'))
print('PAYMENTS:', get_table_info('PAYMENTS'))
print('PATIENTS:', get_table_info('PATIENTS'))
print('APPOINTMENTS:', get_table_info('APPOINTMENTS'))

cur.execute("SELECT object_name, object_type FROM user_objects WHERE object_name IN ('GENERATE_BILL', 'PROCESS_PAYMENT', 'CALCULATE_BILL')")
print('PROCEDURES:', cur.fetchall())

cur.close()
conn.close()
