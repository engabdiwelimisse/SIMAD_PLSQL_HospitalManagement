import sys
import os
sys.path.append(os.path.abspath('.'))

from datetime import datetime
from services.auth_service import AuthService
from database.connection.oracle_connection import OracleConnection

def cleanup_test_users():
    connection = None
    cursor = None
    try:
        connection = OracleConnection.get_connection()
        cursor = connection.cursor()
        
        # Delete test users
        cursor.execute("DELETE FROM users WHERE username IN ('unique_super_admin', 'unique_patient_user', 'unique_doctor_user')")
        # Delete test doctors
        cursor.execute("DELETE FROM doctors WHERE email = 'unique_doc_test_99@hospital.com' OR phone = '0618888088'")
        # Delete test patients
        cursor.execute("DELETE FROM patients WHERE email = 'unique_patient_test_99@gmail.com' OR phone = '0619999099'")
        
        connection.commit()
        print("Cleaned up old test data successfully.")
    except Exception as e:
        print("Cleanup error (safe to ignore if records don't exist):", e)
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

def run_tests():
    cleanup_test_users()
    
    print("\n--- 1. Testing Super Admin Registration ---")
    success, msg = AuthService.register_super_admin("unique_super_admin", "superpass123")
    print(f"Success: {success}, Message: {msg}")
    
    print("\n--- 2. Testing Patient Registration ---")
    dob = datetime.strptime("1990-05-15", "%Y-%m-%d").date()
    success, msg = AuthService.register_patient(
        "unique_patient_user", "patientpass123",
        "Unique Patient Name", "Female", dob,
        "unique_patient_test_99@gmail.com", "0619999099", "Mogadishu"
    )
    print(f"Success: {success}, Message: {msg}")
    
    print("\n--- 3. Testing Doctor Registration ---")
    success, msg = AuthService.register_doctor(
        "unique_doctor_user", "doctorpass123",
        "Unique Doctor Name", "Male", "0618888088",
        "unique_doc_test_99@hospital.com", 1, 1
    )
    print(f"Success: {success}, Message: {msg}")
    
    print("\n--- 4. Testing Login for all roles ---")
    # Test Super Admin Login
    user = AuthService.login("unique_super_admin", "superpass123")
    print(f"Super Admin Login: {user}")
    
    # Test Patient Login
    user = AuthService.login("unique_patient_user", "patientpass123")
    print(f"Patient Login: {user}")
    
    # Test Doctor Login
    user = AuthService.login("unique_doctor_user", "doctorpass123")
    print(f"Doctor Login: {user}")

if __name__ == '__main__':
    run_tests()
