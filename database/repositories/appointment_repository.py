import oracledb

from database.connection.oracle_connection import OracleConnection

class AppointmentRepository:

    @staticmethod
    def get_all_appointments():
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT 
                a.appointment_id,
                p.full_name AS patient_name,
                d.full_name AS doctor_name,
                a.appointment_date,
                a.status
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            JOIN doctors d ON a.doctor_id = d.doctor_id
            ORDER BY a.appointment_date DESC, a.appointment_id DESC
        """)

        appointments = cursor.fetchall()
        cursor.close()
        connection.close()

        return appointments

    @staticmethod
    def search_appointments(search_text=None, status=None, role=None, logged_in_user_doctor_id=None):
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        query = """
            SELECT 
                a.appointment_id,
                p.full_name AS patient_name,
                d.full_name AS doctor_name,
                a.appointment_date,
                a.status
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            JOIN doctors d ON a.doctor_id = d.doctor_id
            WHERE 1=1
        """
        params = {}

        if search_text:
            query += " AND (LOWER(p.full_name) LIKE '%' || LOWER(:search_text) || '%' "
            query += " OR LOWER(d.full_name) LIKE '%' || LOWER(:search_text) || '%' "
            query += " OR TO_CHAR(a.appointment_id) LIKE '%' || :search_text || '%')"
            params["search_text"] = search_text

        if status and status != "All":
            query += " AND a.status = :status"
            params["status"] = status

        # Role-based data access (Doctor/Patient sees only their own appointments)
        if role == 'Doctor' and logged_in_user_doctor_id:
            query += " AND a.doctor_id = :doctor_id"
            params["doctor_id"] = logged_in_user_doctor_id
        elif role == 'Patient' and logged_in_user_doctor_id:
            query += " AND a.patient_id = :patient_id"
            params["patient_id"] = logged_in_user_doctor_id

        query += " ORDER BY a.appointment_date DESC, a.appointment_id DESC"

        cursor.execute(query, params)
        appointments = cursor.fetchall()

        cursor.close()
        connection.close()

        return appointments

    @staticmethod
    def get_patients_for_dropdown():
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT patient_id, full_name
            FROM patients
            ORDER BY full_name
        """)

        patients = cursor.fetchall()
        cursor.close()
        connection.close()
        return patients

    @staticmethod
    def get_doctors_for_dropdown():
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT doctor_id, full_name
            FROM doctors
            ORDER BY full_name
        """)

        doctors = cursor.fetchall()
        cursor.close()
        connection.close()
        return doctors

    @staticmethod
    def get_booked_times(doctor_id, date_str, exclude_appointment_id=None):
        """Return a list of HH:MM strings already booked (non-cancelled) for a doctor on a given date."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        
        query = """
            SELECT TO_CHAR(appointment_date, 'HH24:MI')
            FROM appointments
            WHERE doctor_id = :doctor_id
              AND TRUNC(appointment_date) = TO_DATE(:date_str, 'YYYY-MM-DD')
              AND status != 'Cancelled'
        """
        params = {"doctor_id": doctor_id, "date_str": date_str}
        
        if exclude_appointment_id:
            query += " AND appointment_id != :exclude_id"
            params["exclude_id"] = exclude_appointment_id
            
        cursor.execute(query, params)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return [row[0] for row in rows]

    @staticmethod
    def check_patient_availability(patient_id, appointment_date, exclude_appointment_id=None):
        """Check if a patient already has an appointment at the exact given datetime."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        
        query = """
            SELECT COUNT(*)
            FROM appointments
            WHERE patient_id = :patient_id
              AND appointment_date = :appt_date
              AND status != 'Cancelled'
        """
        params = {"patient_id": patient_id, "appt_date": appointment_date}
        
        if exclude_appointment_id:
            query += " AND appointment_id != :exclude_id"
            params["exclude_id"] = exclude_appointment_id
            
        cursor.execute(query, params)
        count = cursor.fetchone()[0]
        cursor.close()
        connection.close()
        return count == 0

    @staticmethod
    def schedule_appointment(patient_id, doctor_id, appointment_date, role=None):
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.callproc(
            "SCHEDULE_APPOINTMENT",
            [patient_id, doctor_id, appointment_date]
        )

        if role == "Patient":
            cursor.execute("""
                UPDATE appointments
                SET status = 'Requested'
                WHERE patient_id = :patient_id
                  AND doctor_id = :doctor_id
                  AND appointment_date = :appt_date
            """, {
                "patient_id": patient_id,
                "doctor_id": doctor_id,
                "appt_date": appointment_date
            })

        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def update_appointment(appointment_id, appointment_date, status):
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.callproc(
            "UPDATE_APPOINTMENT",
            [appointment_id, appointment_date, status]
        )

        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def cancel_appointment(appointment_id):
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()

        cursor.callproc(
            "CANCEL_APPOINTMENT",
            [appointment_id]
        )

        connection.commit()
        cursor.close()
        connection.close()
