import oracledb
from database.connection.oracle_connection import OracleConnection

class UserRepository:
    """Repository layer for User and Authentication actions."""

    @staticmethod
    def username_exists(username):
        """Check if username exists in the users table."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT COUNT(*) FROM users WHERE LOWER(username) = LOWER(:username)", {"username": username})
            count = cursor.fetchone()[0]
            return count > 0
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def email_or_phone_exists_patient(email, phone):
        """Check if patient email or phone exists."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT COUNT(*) FROM patients WHERE LOWER(email) = LOWER(:email) OR phone = :phone", 
                           {"email": email, "phone": phone})
            return cursor.fetchone()[0] > 0
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def email_or_phone_exists_doctor(email, phone):
        """Check if doctor email or phone exists."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT COUNT(*) FROM doctors WHERE LOWER(email) = LOWER(:email) OR phone = :phone", 
                           {"email": email, "phone": phone})
            return cursor.fetchone()[0] > 0
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def register_super_admin(username, password_hash):
        """Register a new Super Admin."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            # Generate user_id
            cursor.execute("SELECT NVL(MAX(user_id), 0) + 1 FROM users")
            user_id = cursor.fetchone()[0]

            cursor.execute("""
                INSERT INTO users (user_id, username, password_hash, role_id)
                VALUES (:user_id, :username, :password_hash, 11)
            """, {
                "user_id": user_id,
                "username": username,
                "password_hash": password_hash
            })
            connection.commit()
            return True
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def register_patient(username, password_hash, full_name, gender, dob, email, phone, address):
        """Register a Patient - creates PATIENTS row first, then USERS row."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            # Step 1: Call ADD_PATIENT stored procedure
            cursor.callproc("ADD_PATIENT", [
                full_name,
                gender,
                dob,
                email,
                phone,
                address
            ])
            
            # Step 2: Retrieve the newly generated patient_id
            cursor.execute("SELECT patient_id FROM patients WHERE LOWER(email) = LOWER(:email)", {"email": email})
            patient_id = cursor.fetchone()[0]
            
            # Step 3: Insert user linked with patient_id
            cursor.execute("""
                INSERT INTO users (user_id, username, password_hash, role_id)
                VALUES (:user_id, :username, :password_hash, 12)
            """, {
                "user_id": patient_id,
                "username": username,
                "password_hash": password_hash
            })
            
            connection.commit()
            return True
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def register_doctor(username, password_hash, full_name, gender, phone, email, department_id, specialization_id):
        """Register a Doctor - creates DOCTORS row first, then USERS row."""
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        try:
            # Step 1: Call ADD_DOCTOR stored procedure
            cursor.callproc("ADD_DOCTOR", [
                full_name,
                gender,
                phone,
                email,
                department_id,
                specialization_id
            ])
            
            # Step 2: Retrieve the newly generated doctor_id
            cursor.execute("SELECT doctor_id FROM doctors WHERE LOWER(email) = LOWER(:email)", {"email": email})
            doctor_id = cursor.fetchone()[0]
            
            # Step 3: Insert user linked with doctor_id
            cursor.execute("""
                INSERT INTO users (user_id, username, password_hash, role_id)
                VALUES (:user_id, :username, :password_hash, 2)
            """, {
                "user_id": doctor_id,
                "username": username,
                "password_hash": password_hash
            })
            
            connection.commit()
            return True
        finally:
            cursor.close()
            connection.close()
