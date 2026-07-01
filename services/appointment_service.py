import oracledb
from datetime import datetime, date
from database.repositories.appointment_repository import AppointmentRepository

ALL_TIME_SLOTS = [
    "08:00", "08:30", "09:00", "09:30", "10:00", "10:30",
    "11:00", "11:30", "12:00", "12:30", "13:00", "13:30",
    "14:00", "14:30", "15:00", "15:30", "16:00", "16:30",
    "17:00", "17:30", "18:00"
]

class AppointmentService:

    @staticmethod
    def get_all_appointments(role=None, logged_in_user_doctor_id=None):
        try:
            appointments = AppointmentRepository.search_appointments(
                role=role,
                logged_in_user_doctor_id=logged_in_user_doctor_id
            )
            return True, "Appointments retrieved successfully", appointments
        except oracledb.Error as e:
            error_obj, = e.args
            return False, f"Database Error: {error_obj.message}", None
        except Exception as e:
            return False, f"System Error: {str(e)}", None

    @staticmethod
    def search_appointments(search_text, status, role=None, logged_in_user_doctor_id=None):
        try:
            appointments = AppointmentRepository.search_appointments(
                search_text, status, role, logged_in_user_doctor_id
            )
            return True, "Search completed", appointments
        except oracledb.Error as e:
            error_obj, = e.args
            return False, f"Database Error: {error_obj.message}", None
        except Exception as e:
            return False, f"System Error: {str(e)}", None

    @staticmethod
    def get_dropdown_data():
        try:
            patients = AppointmentRepository.get_patients_for_dropdown()
            doctors = AppointmentRepository.get_doctors_for_dropdown()
            data = {
                "patients": patients,
                "doctors": doctors
            }
            return True, "Data retrieved", data
        except oracledb.Error as e:
            error_obj, = e.args
            return False, f"Database Error: {error_obj.message}", None
        except Exception as e:
            return False, f"System Error: {str(e)}", None

    @staticmethod
    def get_available_times(doctor_id, date_str, exclude_appointment_id=None):
        """Return (available_slots, booked_slots) for the given doctor and date."""
        try:
            # Check for weekend
            appt_date = datetime.strptime(date_str, "%Y-%m-%d")
            if appt_date.weekday() >= 5: # 5=Saturday, 6=Sunday
                return False, [], []

            booked = AppointmentRepository.get_booked_times(doctor_id, date_str, exclude_appointment_id)
            
            # Check for past times if today
            now = datetime.now()
            is_today = (appt_date.date() == now.date())
            
            available = []
            for t in ALL_TIME_SLOTS:
                if t in booked:
                    continue
                
                if is_today:
                    slot_time = datetime.strptime(t, "%H:%M").time()
                    if slot_time <= now.time():
                        continue
                
                available.append(t)
                
            return True, available, booked
        except Exception as e:
            return False, ALL_TIME_SLOTS, []

    @staticmethod
    def schedule_appointment(patient_id, doctor_id, date_str, time_str, role=None):
        # --- UI Validations ---
        if not patient_id:
            return False, "Please select a patient."
        if not doctor_id:
            return False, "Please select a doctor."
        if not date_str or not time_str:
            return False, "Please provide both date and time."

        # --- Past date check ---
        try:
            appt_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            if appt_date < date.today():
                return False, "Cannot schedule an appointment in the past. Please select today or a future date."
        except ValueError:
            return False, "Invalid date format."

        # --- Time slot check ---
        if time_str == "Fully Booked":
            return False, "This doctor is fully booked on the selected date. Please choose another date or doctor."
        if time_str == "Weekend Closed":
            return False, "Appointments cannot be scheduled on weekends."

        try:
            combined_datetime_str = f"{date_str} {time_str}"
            appointment_date = datetime.strptime(combined_datetime_str, "%Y-%m-%d %H:%M")
        except ValueError:
            return False, "Invalid date or time format."
            
        # --- Patient double booking check ---
        if not AppointmentRepository.check_patient_availability(patient_id, appointment_date):
            return False, "This patient already has another appointment scheduled at this exact date and time."

        try:
            AppointmentRepository.schedule_appointment(patient_id, doctor_id, appointment_date, role)
            if role == "Patient":
                return True, "Appointment requested successfully. Pending administrator approval."
            return True, "Appointment scheduled successfully."
        except oracledb.Error as e:
            error_obj, = e.args
            if 'ORA-20' in error_obj.message:
                error_msg = error_obj.message.split('\n')[0].split(':', 1)[-1].strip()
            else:
                error_msg = error_obj.message
            return False, error_msg
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def update_appointment(appointment_id, patient_id, date_str, time_str, status):
        if not appointment_id:
            return False, "Please select an appointment to update."
        if not date_str or not time_str:
            return False, "Please provide both date and time."
        if status == "Cancelled":
            return False, "To cancel an appointment, use the Cancel button."
        if time_str == "Weekend Closed":
            return False, "Appointments cannot be scheduled on weekends."

        try:
            combined_datetime_str = f"{date_str} {time_str}"
            appointment_date = datetime.strptime(combined_datetime_str, "%Y-%m-%d %H:%M")
        except ValueError:
            return False, "Invalid date or time format."
            
        # --- Patient double booking check ---
        if patient_id and not AppointmentRepository.check_patient_availability(patient_id, appointment_date, appointment_id):
            return False, "This patient already has another appointment scheduled at this exact date and time."

        try:
            AppointmentRepository.update_appointment(appointment_id, appointment_date, status)
            return True, "Appointment updated successfully."
        except oracledb.Error as e:
            error_obj, = e.args
            if 'ORA-20' in error_obj.message:
                error_msg = error_obj.message.split('\n')[0].split(':', 1)[-1].strip()
            else:
                error_msg = error_obj.message
            return False, error_msg
        except Exception as e:
            return False, f"System Error: {str(e)}"

    @staticmethod
    def cancel_appointment(appointment_id):
        if not appointment_id:
            return False, "Please select an appointment to cancel."

        try:
            AppointmentRepository.cancel_appointment(appointment_id)
            return True, "Appointment cancelled successfully."
        except oracledb.Error as e:
            error_obj, = e.args
            if 'ORA-20' in error_obj.message:
                error_msg = error_obj.message.split('\n')[0].split(':', 1)[-1].strip()
            else:
                error_msg = error_obj.message
            return False, error_msg
        except Exception as e:
            return False, f"System Error: {str(e)}"


