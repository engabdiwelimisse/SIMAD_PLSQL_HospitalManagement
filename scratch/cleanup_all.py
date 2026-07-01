import sys
import os
sys.path.append(os.path.abspath('.'))

from database.connection.oracle_connection import OracleConnection

def cleanup_all():
    connection = None
    cursor = None
    try:
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        
        cursor.execute("DELETE FROM users WHERE username LIKE 'test_%' OR username LIKE 'unique_%'")
        cursor.execute("DELETE FROM doctors WHERE email LIKE 'test_%' OR email LIKE 'unique_%'")
        cursor.execute("DELETE FROM patients WHERE email LIKE 'test_%' OR email LIKE 'unique_%'")
        
        connection.commit()
        print("All stale test users deleted.")
    except Exception as e:
        print(e)
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

if __name__ == '__main__':
    cleanup_all()
