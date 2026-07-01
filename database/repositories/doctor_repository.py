import oracledb

from database.connection.oracle_connection import (
    OracleConnection
)


class DoctorRepository:

    @staticmethod
    def get_all_doctors():

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                d.doctor_id,
                d.full_name,
                d.gender,
                d.phone,
                d.email,
                dep.department_name,
                sp.specialization_name
            FROM doctors d
            JOIN departments dep
                ON d.department_id =
                   dep.department_id
            JOIN specializations sp
                ON d.specialization_id =
                   sp.specialization_id
            ORDER BY d.doctor_id
        """)

        doctors = cursor.fetchall()

        cursor.close()
        connection.close()

        return doctors

    @staticmethod
    def search_doctors(search_text=None, department_id=None, specialization_id=None):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        query = """
            SELECT
                d.doctor_id,
                d.full_name,
                d.gender,
                d.phone,
                d.email,
                dep.department_name,
                sp.specialization_name
            FROM doctors d
            JOIN departments dep
                ON d.department_id =
                   dep.department_id
            JOIN specializations sp
                ON d.specialization_id =
                   sp.specialization_id
            WHERE 1=1
        """
        params = {}

        if search_text:
            query += " AND (LOWER(d.full_name) LIKE '%' || LOWER(:search_text) || '%'"
            query += " OR TO_CHAR(d.doctor_id) LIKE '%' || :search_text || '%')"
            params["search_text"] = search_text

        if department_id is not None:
            query += " AND d.department_id = :department_id"
            params["department_id"] = department_id

        if specialization_id is not None:
            query += " AND d.specialization_id = :specialization_id"
            params["specialization_id"] = specialization_id

        query += " ORDER BY d.doctor_id"

        cursor.execute(query, params)

        doctors = cursor.fetchall()

        cursor.close()
        connection.close()

        return doctors

    @staticmethod
    def get_departments():

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                department_id,
                department_name
            FROM departments
            ORDER BY department_name
        """)

        departments = cursor.fetchall()

        cursor.close()
        connection.close()

        return departments

    @staticmethod
    def get_specializations():

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                specialization_id,
                specialization_name
            FROM specializations
            ORDER BY specialization_name
        """)

        specializations = cursor.fetchall()

        cursor.close()
        connection.close()

        return specializations

    @staticmethod
    def add_doctor(
        full_name,
        gender,
        phone,
        email,
        department_id,
        specialization_id
    ):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.callproc(
            "ADD_DOCTOR",
            [
                full_name,
                gender,
                phone,
                email,
                department_id,
                specialization_id
            ]
        )

        connection.commit()

        cursor.close()
        connection.close()

    @staticmethod
    def update_doctor(
        doctor_id,
        full_name,
        gender,
        phone,
        email,
        department_id,
        specialization_id
    ):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.callproc(
            "UPDATE_DOCTOR",
            [
                doctor_id,
                full_name,
                gender,
                phone,
                email,
                department_id,
                specialization_id
            ]
        )

        connection.commit()

        cursor.close()
        connection.close()

    @staticmethod
    def delete_doctor(
        doctor_id   
    ):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM doctors WHERE doctor_id = :doctor_id",
            {
                "doctor_id": doctor_id
            }
        )

        connection.commit()

        cursor.close()
        connection.close()

    @staticmethod
    def get_doctor_by_id(doctor_id):
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("""
                SELECT doctor_id, full_name, gender, phone, email, department_id, specialization_id
                FROM doctors
                WHERE doctor_id = :doctor_id
            """, {"doctor_id": doctor_id})
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()
