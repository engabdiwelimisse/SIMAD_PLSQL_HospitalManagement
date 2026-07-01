from database.connection.oracle_connection import OracleConnection


class DashboardAnalyticsRepository:

    @staticmethod
    def get_appointment_status_data():

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                status,
                COUNT(*)
            FROM appointments
            GROUP BY status
        """)

        data = cursor.fetchall()

        cursor.close()
        connection.close()

        return data

    @staticmethod
    def get_revenue_trend():

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                TRUNC(payment_date),
                SUM(amount_paid)
            FROM payments
            GROUP BY TRUNC(payment_date)
            ORDER BY TRUNC(payment_date)
        """)

        data = cursor.fetchall()

        cursor.close()
        connection.close()

        return data


    @staticmethod
    def get_recent_patients():

        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT full_name
            FROM patients
            ORDER BY patient_id DESC
            FETCH FIRST 5 ROWS ONLY
        """)

        data = cursor.fetchall()

        cursor.close()
        connection.close()

        return data

    @staticmethod
    def get_recent_appointments():

        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                appointment_id,
                status
            FROM appointments
            ORDER BY appointment_id DESC
            FETCH FIRST 5 ROWS ONLY
        """)

        data = cursor.fetchall()

        cursor.close()
        connection.close()

        return data
    
    