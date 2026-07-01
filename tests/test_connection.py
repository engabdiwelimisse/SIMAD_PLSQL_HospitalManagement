from database.connection.oracle_connection import OracleConnection

connection = OracleConnection.get_connection()

if connection:

    print("SUCCESS")
    print("Connected To Oracle")

    connection.close()

else:

    print("FAILED")