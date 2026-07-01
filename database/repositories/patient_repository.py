import oracledb

from database.connection.oracle_connection import (
    OracleConnection
)


class PatientRepository:

    @staticmethod
    def get_all_patients():

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                patient_id,
                full_name,
                gender,
                date_of_birth,
                phone,
                address,
                email
            FROM patients
            ORDER BY patient_id
        """)

        patients = cursor.fetchall()

        cursor.close()
        connection.close()

        return patients

    @staticmethod
    def search_patients(search_text):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                patient_id,
                full_name,
                gender,
                date_of_birth,
                phone,
                address,
                email
            FROM patients
            WHERE LOWER(full_name) LIKE LOWER(:search_text)
               OR TO_CHAR(patient_id) LIKE :search_text
            ORDER BY patient_id
        """,
        {
            "search_text": f"%{search_text}%"
        })

        patients = cursor.fetchall()

        cursor.close()
        connection.close()

        return patients

    @staticmethod
    def add_patient(
        full_name,
        gender,
        date_of_birth,
        email,
        phone,
        address
    ):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.callproc(
            "ADD_PATIENT",
            [
                full_name,
                gender,
                date_of_birth,
                email,
                phone,
                address
            ]
        )

        connection.commit()

        cursor.close()
        connection.close()

        return True

    @staticmethod
    def update_patient(
        patient_id,
        full_name,
        gender,
        date_of_birth,
        email,
        phone,
        address
    ):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.callproc(
            "UPDATE_PATIENT",
            [
                patient_id,
                full_name,
                gender,
                date_of_birth,
                email,
                phone,
                address
            ]
        )

        connection.commit()

        cursor.close()

        connection.close()

    @staticmethod
    def delete_patient(patient_id):

        connection = OracleConnection.get_connection()

        cursor = connection.cursor()

        cursor.callproc(
            "DELETE_PATIENT",
            [patient_id]
        )

        connection.commit()

        cursor.close()

        connection.close()

    @staticmethod
    def get_patient_by_id(patient_id):
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("""
                SELECT patient_id, full_name, gender, date_of_birth, phone, address, email
                FROM patients
                WHERE patient_id = :patient_id
            """, {"patient_id": patient_id})
            return cursor.fetchone()
        finally:
            cursor.close()
            connection.close()