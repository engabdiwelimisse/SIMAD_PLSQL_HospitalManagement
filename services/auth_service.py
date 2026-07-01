import oracledb
from database.connection.oracle_connection import OracleConnection
from database.repositories.user_repository import UserRepository

class AuthService:

    @staticmethod
    def login(username, password):
        try:
            connection = OracleConnection.get_connection()
            cursor = connection.cursor()
            cursor.execute(
                """
                SELECT
                    u.user_id,
                    u.username,
                    r.role_name
                FROM users u
                JOIN roles r
                    ON u.role_id = r.role_id
                WHERE u.username = :1
                AND u.password_hash = :2
                """,
                [username, password]
            )
            user = cursor.fetchone()
            cursor.close()
            connection.close()
            return user
        except Exception as e:
            print("Login error:", e)
            return None

    @staticmethod
    def register_super_admin(username, password):
        try:
            if UserRepository.username_exists(username):
                return (False, "Username already exists.")
            
            UserRepository.register_super_admin(username, password)
            return (True, "Super Admin registered successfully!")
        except oracledb.DatabaseError as e:
            error_obj, = e.args
            return (False, f"Database Error: {error_obj.message}")
        except Exception as e:
            return (False, str(e))

    @staticmethod
    def register_patient(username, password, full_name, gender, dob, email, phone, address):
        try:
            if UserRepository.username_exists(username):
                return (False, "Username already exists.")
            
            if UserRepository.email_or_phone_exists_patient(email, phone):
                return (False, "A patient with this email or phone number is already registered.")

            UserRepository.register_patient(username, password, full_name, gender, dob, email, phone, address)
            return (True, "Patient registered successfully!")
        except oracledb.DatabaseError as e:
            error_obj, = e.args
            return (False, f"Database Error: {error_obj.message}")
        except Exception as e:
            return (False, str(e))

    @staticmethod
    def register_doctor(username, password, full_name, gender, phone, email, department_id, specialization_id):
        try:
            if UserRepository.username_exists(username):
                return (False, "Username already exists.")
            
            if UserRepository.email_or_phone_exists_doctor(email, phone):
                return (False, "A doctor with this email or phone number is already registered.")

            UserRepository.register_doctor(username, password, full_name, gender, phone, email, department_id, specialization_id)
            return (True, "Doctor registered successfully!")
        except oracledb.DatabaseError as e:
            error_obj, = e.args
            return (False, f"Database Error: {error_obj.message}")
        except Exception as e:
            return (False, str(e))