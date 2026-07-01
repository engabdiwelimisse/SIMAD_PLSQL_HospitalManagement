from database.connection.oracle_connection import OracleConnection


class DashboardRepository:

    @staticmethod
    def get_total_patients():

        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM patients
        """)

        result = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return result

    @staticmethod
    def get_total_doctors():

        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM doctors
        """)

        result = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return result

    @staticmethod
    def get_total_appointments():

        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM appointments
        """)

        result = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return result

    @staticmethod
    def get_total_bills():

        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM bills
        """)

        result = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return result

    @staticmethod
    def get_today_revenue():

        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT NVL(SUM(amount_paid),0)
            FROM payments
            WHERE TRUNC(payment_date)=TRUNC(SYSDATE)
        """)

        result = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return result