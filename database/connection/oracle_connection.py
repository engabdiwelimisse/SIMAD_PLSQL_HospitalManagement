import oracledb

from config.database_config import *


class OracleConnection:

    @staticmethod
    def get_connection():

        try:

            connection = oracledb.connect(
                user=DB_USER,
                password=DB_PASSWORD,
                host=DB_HOST,
                port=DB_PORT,
                service_name=DB_SERVICE
            )

            return connection

        except Exception as e:

            print("Database Connection Error:")
            print(e)

            return None