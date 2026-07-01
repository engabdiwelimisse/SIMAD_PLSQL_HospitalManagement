import sys
import os
sys.path.append(os.path.abspath('.'))

from database.connection.oracle_connection import OracleConnection

def insert_roles():
    connection = None
    cursor = None
    try:
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        
        # Check and insert Super Admin
        cursor.execute("SELECT COUNT(*) FROM roles WHERE role_name = 'Super Admin'")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO roles (role_id, role_name) VALUES (11, 'Super Admin')")
            print("Super Admin role inserted.")
        
        # Check and insert Patient
        cursor.execute("SELECT COUNT(*) FROM roles WHERE role_name = 'Patient'")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO roles (role_id, role_name) VALUES (12, 'Patient')")
            print("Patient role inserted.")
            
        connection.commit()
    except Exception as e:
        print("Error inserting roles:", e)
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

if __name__ == '__main__':
    insert_roles()
