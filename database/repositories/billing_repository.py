import oracledb
from database.connection.oracle_connection import OracleConnection

class BillingRepository:

    @staticmethod
    def get_all_bills():
        """Retrieve all bills with patient names, paid amounts, and real balance."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        # CRITICAL FIX: CALCULATE_BILL only returns total_amount (not balance).
        # We must manually calculate: balance = total_amount - SUM(payments)
        query = """
            SELECT b.bill_id,
                   b.patient_id,
                   p.full_name        AS patient_name,
                   b.appointment_id,
                   b.total_amount,
                   b.bill_date,
                   b.status,
                   NVL(SUM(py.amount_paid), 0)                       AS paid_amount,
                   b.total_amount - NVL(SUM(py.amount_paid), 0)      AS balance
            FROM bills b
            JOIN patients p ON b.patient_id = p.patient_id
            LEFT JOIN payments py ON py.bill_id = b.bill_id
            GROUP BY b.bill_id, b.patient_id, p.full_name,
                     b.appointment_id, b.total_amount, b.bill_date, b.status
            ORDER BY b.bill_date DESC, b.bill_id DESC
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    @staticmethod
    def get_payment_history():
        """Retrieve all payment records with patient names."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        query = """
            SELECT py.payment_id,
                   py.bill_id,
                   p.full_name        AS patient_name,
                   py.amount_paid,
                   py.payment_method,
                   py.payment_date
            FROM payments py
            JOIN bills b ON py.bill_id = b.bill_id
            JOIN patients p ON b.patient_id = p.patient_id
            ORDER BY py.payment_date DESC, py.payment_id DESC
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    @staticmethod
    def check_bill_exists_for_appointment(appointment_id):
        """Check if an active (non-cancelled) bill exists for this appointment."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        query = """
            SELECT COUNT(*) FROM bills
            WHERE appointment_id = :appt_id
            AND status != 'Cancelled'
        """
        cursor.execute(query, {"appt_id": appointment_id})
        count = cursor.fetchone()[0]
        cursor.close()
        connection.close()
        return count > 0

    @staticmethod
    def generate_bill(appointment_id):
        """Call the GENERATE_BILL stored procedure."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        bill_amount = cursor.var(oracledb.NUMBER)
        cursor.callproc("GENERATE_BILL", [appointment_id, bill_amount])
        connection.commit()

        cursor.close()
        connection.close()
        return bill_amount.getvalue()

    @staticmethod
    def process_payment(bill_id, amount_paid, method):
        """
        Call the PROCESS_PAYMENT stored procedure.
        CRITICAL FIX: After inserting payment, we manually update the bill status
        because the Oracle PROCESS_PAYMENT procedure does NOT update bill status.
        """
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        # Step 1: Call stored procedure to insert the payment record
        amount_var = cursor.var(oracledb.NUMBER)
        amount_var.setvalue(0, amount_paid)
        cursor.callproc("PROCESS_PAYMENT", [bill_id, amount_var, method])

        # Step 2: Now manually update bill status based on remaining balance
        # Get total bill amount
        cursor.execute(
            "SELECT total_amount FROM bills WHERE bill_id = :bid",
            {"bid": bill_id}
        )
        total = cursor.fetchone()[0]

        # Get total paid so far (including this new payment)
        cursor.execute(
            "SELECT NVL(SUM(amount_paid), 0) FROM payments WHERE bill_id = :bid",
            {"bid": bill_id}
        )
        total_paid = cursor.fetchone()[0]

        # Determine new status
        if total_paid >= total:
            new_status = "Paid"
        else:
            new_status = "Partially Paid"

        cursor.execute(
            "UPDATE bills SET status = :status WHERE bill_id = :bid",
            {"status": new_status, "bid": bill_id}
        )

        connection.commit()
        cursor.close()
        connection.close()
        return float(total_paid)

    @staticmethod
    def calculate_balance(bill_id):
        """
        Calculate real outstanding balance.
        CRITICAL FIX: CALCULATE_BILL just returns total_amount.
        We calculate balance = total_amount - SUM(payments).
        """
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT b.total_amount - NVL(SUM(py.amount_paid), 0)
            FROM bills b
            LEFT JOIN payments py ON py.bill_id = b.bill_id
            WHERE b.bill_id = :bid
            GROUP BY b.total_amount
        """, {"bid": bill_id})

        row = cursor.fetchone()
        cursor.close()
        connection.close()
        return float(row[0]) if row else 0.0

    @staticmethod
    def update_bill_status(bill_id, status):
        """Directly update the status of a bill (e.g., to Cancelled)."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE bills SET status = :status WHERE bill_id = :bill_id",
            {"status": status, "bill_id": bill_id}
        )
        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def get_appointments_for_billing():
        """Retrieve completed appointments that have no active (non-cancelled) bill."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        query = """
            SELECT a.appointment_id, p.full_name, a.appointment_date
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            WHERE a.status = 'Completed'
            AND NOT EXISTS (
                SELECT 1 FROM bills b
                WHERE b.appointment_id = a.appointment_id
                AND b.status != 'Cancelled'
            )
            ORDER BY a.appointment_date DESC
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows

    @staticmethod
    def get_patient_bills(patient_id):
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        query = """
            SELECT b.bill_id,
                   b.patient_id,
                   p.full_name        AS patient_name,
                   b.appointment_id,
                   b.total_amount,
                   b.bill_date,
                   b.status,
                   NVL(SUM(py.amount_paid), 0)                       AS paid_amount,
                   b.total_amount - NVL(SUM(py.amount_paid), 0)      AS balance
            FROM bills b
            JOIN patients p ON b.patient_id = p.patient_id
            LEFT JOIN payments py ON py.bill_id = b.bill_id
            WHERE b.patient_id = :patient_id
            GROUP BY b.bill_id, b.patient_id, p.full_name,
                     b.appointment_id, b.total_amount, b.bill_date, b.status
            ORDER BY b.bill_date DESC, b.bill_id DESC
        """
        cursor.execute(query, {"patient_id": patient_id})
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return rows
