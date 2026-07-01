import sys, os
sys.path.append(os.path.abspath('.'))
from database.connection.oracle_connection import OracleConnection

conn = OracleConnection.get_connection()
cur = conn.cursor()
cur.execute("SELECT doctor_id, appointment_date, count(*) FROM appointments WHERE status != 'Cancelled' GROUP BY doctor_id, appointment_date HAVING COUNT(*) > 1")
print('DOUBLE BOOKINGS:', cur.fetchall())
cur.close()
conn.close()
