from database.connection.oracle_connection import OracleConnection


class ReportRepository:
    """Data access layer for the Reports & Analytics module."""

    # ------------------------------------------------------------------
    # 1. Patient Report
    # ------------------------------------------------------------------
    @staticmethod
    def get_patient_report(start_date=None, end_date=None):
        """Return all patients.

        Dates are accepted for API consistency but patients have no
        registration date, so every patient is always returned.
        """
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT p.patient_id,
                       p.full_name,
                       p.gender,
                       p.date_of_birth,
                       p.phone,
                       p.address,
                       p.email
                  FROM PATIENTS p
                 ORDER BY p.patient_id
            """

            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching patient report: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 2. Doctor Report
    # ------------------------------------------------------------------
    @staticmethod
    def get_doctor_report(department=None):
        """Return doctors with department and specialization names.

        If *department* is provided and is not 'All', filter by that
        department name.
        """
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT d.doctor_id,
                       d.full_name,
                       d.gender,
                       d.phone,
                       d.email,
                       dep.department_name,
                       sp.specialization_name
                  FROM DOCTORS d
                  JOIN DEPARTMENTS dep ON d.department_id = dep.department_id
                  JOIN SPECIALIZATIONS sp ON d.specialization_id = sp.specialization_id
            """

            params = {}
            conditions = []

            if department and department != "All":
                conditions.append("dep.department_name = :department")
                params["department"] = department

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += " ORDER BY d.doctor_id"

            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching doctor report: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 3. Appointment Report
    # ------------------------------------------------------------------
    @staticmethod
    def get_appointment_report(start_date=None, end_date=None, department=None):
        """Return appointments with patient name, doctor name, department,
        date and status.
        """
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT a.appointment_id,
                       p.full_name   AS patient_name,
                       d.full_name   AS doctor_name,
                       dep.department_name,
                       a.appointment_date,
                       a.status
                  FROM APPOINTMENTS a
                  JOIN PATIENTS p    ON a.patient_id   = p.patient_id
                  JOIN DOCTORS d     ON a.doctor_id    = d.doctor_id
                  JOIN DEPARTMENTS dep ON d.department_id = dep.department_id
            """

            params = {}
            conditions = []

            if start_date:
                conditions.append("TRUNC(a.appointment_date) >= TRUNC(:start_date)")
                params["start_date"] = start_date

            if end_date:
                conditions.append("TRUNC(a.appointment_date) <= TRUNC(:end_date)")
                params["end_date"] = end_date

            if department and department != "All":
                conditions.append("dep.department_name = :department")
                params["department"] = department

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += " ORDER BY a.appointment_date DESC"

            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching appointment report: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 4. Billing Report
    # ------------------------------------------------------------------
    @staticmethod
    def get_billing_report(start_date=None, end_date=None):
        """Return bills with patient name, total amount, paid amount,
        balance, status and bill date.
        """
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT b.bill_id,
                       p.full_name        AS patient_name,
                       b.total_amount,
                       NVL(SUM(pay.amount_paid), 0) AS paid_amount,
                       b.total_amount - NVL(SUM(pay.amount_paid), 0) AS balance,
                       b.status,
                       b.bill_date
                  FROM BILLS b
                  JOIN PATIENTS p   ON b.patient_id = p.patient_id
                  LEFT JOIN PAYMENTS pay ON b.bill_id = pay.bill_id
            """

            params = {}
            conditions = []

            if start_date:
                conditions.append("TRUNC(b.bill_date) >= TRUNC(:start_date)")
                params["start_date"] = start_date

            if end_date:
                conditions.append("TRUNC(b.bill_date) <= TRUNC(:end_date)")
                params["end_date"] = end_date

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += """
                 GROUP BY b.bill_id,
                          p.full_name,
                          b.total_amount,
                          b.status,
                          b.bill_date
                 ORDER BY b.bill_date DESC
            """

            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching billing report: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 5. Revenue Report
    # ------------------------------------------------------------------
    @staticmethod
    def get_revenue_report(start_date=None, end_date=None):
        """Return individual payments with bill id, patient name,
        amount paid, payment method and payment date.
        """
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT pay.payment_id,
                       pay.bill_id,
                       p.full_name    AS patient_name,
                       pay.amount_paid,
                       pay.payment_method,
                       pay.payment_date
                  FROM PAYMENTS pay
                  JOIN BILLS b    ON pay.bill_id    = b.bill_id
                  JOIN PATIENTS p ON b.patient_id   = p.patient_id
            """

            params = {}
            conditions = []

            if start_date:
                conditions.append("TRUNC(pay.payment_date) >= TRUNC(:start_date)")
                params["start_date"] = start_date

            if end_date:
                conditions.append("TRUNC(pay.payment_date) <= TRUNC(:end_date)")
                params["end_date"] = end_date

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += " ORDER BY pay.payment_date DESC"

            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching revenue report: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 6. Department List (for filter dropdowns)
    # ------------------------------------------------------------------
    @staticmethod
    def get_departments():
        """Return a list of department names."""
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT department_name
                  FROM DEPARTMENTS
                 ORDER BY department_name
            """

            cursor.execute(sql)
            rows = cursor.fetchall()
            return [row[0] for row in rows]
        except Exception as e:
            print(f"Error fetching departments: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 7. Overview / Dashboard Statistics
    # ------------------------------------------------------------------
    @staticmethod
    def get_overview_stats(start_date=None, end_date=None):
        """Return a dictionary of high-level statistics.

        Date filters apply to appointments (appointment_date),
        bills (bill_date) and payments (payment_date) where relevant.
        Patient and doctor totals are always unfiltered.
        """
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            stats = {
                "total_patients": 0,
                "total_doctors": 0,
                "total_appointments": 0,
                "total_bills": 0,
                "total_revenue": 0,
                "pending_bills": 0,
                "paid_bills": 0,
                "cancelled_appointments": 0,
                "completed_appointments": 0,
                "scheduled_appointments": 0,
            }

            # --- Total patients (always all) ---
            cursor.execute("SELECT COUNT(*) FROM PATIENTS")
            stats["total_patients"] = cursor.fetchone()[0]

            # --- Total doctors (always all) ---
            cursor.execute("SELECT COUNT(*) FROM DOCTORS")
            stats["total_doctors"] = cursor.fetchone()[0]

            # --- Appointment counts ---
            appt_params = {}
            appt_where = []

            if start_date:
                appt_where.append("TRUNC(appointment_date) >= TRUNC(:start_date)")
                appt_params["start_date"] = start_date
            if end_date:
                appt_where.append("TRUNC(appointment_date) <= TRUNC(:end_date)")
                appt_params["end_date"] = end_date

            appt_filter = (" WHERE " + " AND ".join(appt_where)) if appt_where else ""

            cursor.execute(
                f"SELECT COUNT(*) FROM APPOINTMENTS{appt_filter}", appt_params
            )
            stats["total_appointments"] = cursor.fetchone()[0]

            cursor.execute(
                f"SELECT COUNT(*) FROM APPOINTMENTS{appt_filter}"
                + (" AND " if appt_where else " WHERE ")
                + "UPPER(status) = 'CANCELLED'",
                appt_params,
            )
            stats["cancelled_appointments"] = cursor.fetchone()[0]

            cursor.execute(
                f"SELECT COUNT(*) FROM APPOINTMENTS{appt_filter}"
                + (" AND " if appt_where else " WHERE ")
                + "UPPER(status) = 'COMPLETED'",
                appt_params,
            )
            stats["completed_appointments"] = cursor.fetchone()[0]

            cursor.execute(
                f"SELECT COUNT(*) FROM APPOINTMENTS{appt_filter}"
                + (" AND " if appt_where else " WHERE ")
                + "UPPER(status) = 'SCHEDULED'",
                appt_params,
            )
            stats["scheduled_appointments"] = cursor.fetchone()[0]

            # --- Bill counts ---
            bill_params = {}
            bill_where = []

            if start_date:
                bill_where.append("TRUNC(bill_date) >= TRUNC(:start_date)")
                bill_params["start_date"] = start_date
            if end_date:
                bill_where.append("TRUNC(bill_date) <= TRUNC(:end_date)")
                bill_params["end_date"] = end_date

            bill_filter = (" WHERE " + " AND ".join(bill_where)) if bill_where else ""

            cursor.execute(
                f"SELECT COUNT(*) FROM BILLS{bill_filter}", bill_params
            )
            stats["total_bills"] = cursor.fetchone()[0]

            cursor.execute(
                f"SELECT COUNT(*) FROM BILLS{bill_filter}"
                + (" AND " if bill_where else " WHERE ")
                + "UPPER(status) = 'PENDING'",
                bill_params,
            )
            stats["pending_bills"] = cursor.fetchone()[0]

            cursor.execute(
                f"SELECT COUNT(*) FROM BILLS{bill_filter}"
                + (" AND " if bill_where else " WHERE ")
                + "UPPER(status) = 'PAID'",
                bill_params,
            )
            stats["paid_bills"] = cursor.fetchone()[0]

            # --- Total revenue ---
            rev_params = {}
            rev_where = []

            if start_date:
                rev_where.append("TRUNC(payment_date) >= TRUNC(:start_date)")
                rev_params["start_date"] = start_date
            if end_date:
                rev_where.append("TRUNC(payment_date) <= TRUNC(:end_date)")
                rev_params["end_date"] = end_date

            rev_filter = (" WHERE " + " AND ".join(rev_where)) if rev_where else ""

            cursor.execute(
                f"SELECT NVL(SUM(amount_paid), 0) FROM PAYMENTS{rev_filter}",
                rev_params,
            )
            stats["total_revenue"] = cursor.fetchone()[0]

            return stats
        except Exception as e:
            print(f"Error fetching overview stats: {e}")
            return {
                "total_patients": 0,
                "total_doctors": 0,
                "total_appointments": 0,
                "total_bills": 0,
                "total_revenue": 0,
                "pending_bills": 0,
                "paid_bills": 0,
                "cancelled_appointments": 0,
                "completed_appointments": 0,
                "scheduled_appointments": 0,
            }
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 8. Revenue by Department
    # ------------------------------------------------------------------
    @staticmethod
    def get_revenue_by_department(start_date=None, end_date=None):
        """Return total revenue grouped by department name."""
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT dep.department_name,
                       NVL(SUM(pay.amount_paid), 0) AS total_revenue
                  FROM PAYMENTS pay
                  JOIN BILLS b          ON pay.bill_id        = b.bill_id
                  JOIN APPOINTMENTS a   ON b.appointment_id   = a.appointment_id
                  JOIN DOCTORS d        ON a.doctor_id        = d.doctor_id
                  JOIN DEPARTMENTS dep  ON d.department_id    = dep.department_id
            """

            params = {}
            conditions = []

            if start_date:
                conditions.append("TRUNC(pay.payment_date) >= TRUNC(:start_date)")
                params["start_date"] = start_date

            if end_date:
                conditions.append("TRUNC(pay.payment_date) <= TRUNC(:end_date)")
                params["end_date"] = end_date

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += """
                 GROUP BY dep.department_name
                 ORDER BY total_revenue DESC
            """

            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching revenue by department: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 9. Appointments by Status
    # ------------------------------------------------------------------
    @staticmethod
    def get_appointments_by_status(start_date=None, end_date=None):
        """Return count of appointments grouped by status."""
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT status,
                       COUNT(*) AS total
                  FROM APPOINTMENTS
            """

            params = {}
            conditions = []

            if start_date:
                conditions.append("TRUNC(appointment_date) >= TRUNC(:start_date)")
                params["start_date"] = start_date

            if end_date:
                conditions.append("TRUNC(appointment_date) <= TRUNC(:end_date)")
                params["end_date"] = end_date

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += """
                 GROUP BY status
                 ORDER BY status
            """

            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching appointments by status: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    # ------------------------------------------------------------------
    # 10. Revenue Trend (daily)
    # ------------------------------------------------------------------
    @staticmethod
    def get_revenue_trend(start_date=None, end_date=None):
        """Return daily revenue totals (date, total_amount)."""
        connection = None
        cursor = None
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()

            sql = """
                SELECT TRUNC(pay.payment_date) AS payment_day,
                       NVL(SUM(pay.amount_paid), 0) AS total_amount
                  FROM PAYMENTS pay
            """

            params = {}
            conditions = []

            if start_date:
                conditions.append("TRUNC(pay.payment_date) >= TRUNC(:start_date)")
                params["start_date"] = start_date

            if end_date:
                conditions.append("TRUNC(pay.payment_date) <= TRUNC(:end_date)")
                params["end_date"] = end_date

            if conditions:
                sql += " WHERE " + " AND ".join(conditions)

            sql += """
                 GROUP BY TRUNC(pay.payment_date)
                 ORDER BY payment_day
            """

            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching revenue trend: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
