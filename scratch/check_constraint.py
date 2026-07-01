import sys
import os
sys.path.append(os.path.abspath('.'))

from database.connection.oracle_connection import OracleConnection

def check():
    connection = None
    cursor = None
    try:
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        
        cursor.execute("""
            SELECT table_name, constraint_name, constraint_type 
            FROM user_constraints 
            WHERE constraint_name = 'SYS_C008325'
        """)
        print('Constraint info:', cursor.fetchall())
        
        # Also print user columns for that constraint
        cursor.execute("""
            SELECT column_name 
            FROM user_cons_columns 
            WHERE constraint_name = 'SYS_C008325'
        """)
        print('Columns in constraint:', cursor.fetchall())
    except Exception as e:
        print(e)
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

if __name__ == '__main__':
    check()
