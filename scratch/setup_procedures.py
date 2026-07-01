import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from database.connection.oracle_connection import OracleConnection

update_proc = """
CREATE OR REPLACE PROCEDURE update_appointment
(
    p_appointment_id   IN appointments.appointment_id%TYPE,
    p_appointment_date IN appointments.appointment_date%TYPE,
    p_status           IN appointments.status%TYPE
)
IS
    v_current_status appointments.status%TYPE;
    v_doctor_id      appointments.doctor_id%TYPE;
    v_conflict_count NUMBER;

    e_immutable_appointment EXCEPTION;
    e_doctor_conflict      EXCEPTION;
BEGIN
    SELECT status, doctor_id
    INTO v_current_status, v_doctor_id
    FROM appointments
    WHERE appointment_id = p_appointment_id;

    IF v_current_status IN ('Completed', 'Cancelled') THEN
        RAISE e_immutable_appointment;
    END IF;

    SELECT COUNT(*)
    INTO v_conflict_count
    FROM appointments
    WHERE doctor_id = v_doctor_id
      AND appointment_date = p_appointment_date
      AND status <> 'Cancelled'
      AND appointment_id <> p_appointment_id;

    IF v_conflict_count > 0 THEN
        RAISE e_doctor_conflict;
    END IF;

    UPDATE appointments
    SET appointment_date = p_appointment_date,
        status = p_status
    WHERE appointment_id = p_appointment_id;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20002, 'Appointment does not exist.');
    WHEN e_immutable_appointment THEN
        RAISE_APPLICATION_ERROR(-20004, 'Cannot modify a Completed or Cancelled appointment.');
    WHEN e_doctor_conflict THEN
        RAISE_APPLICATION_ERROR(-20001, 'Doctor is not available at the selected time.');
    WHEN OTHERS THEN
        RAISE_APPLICATION_ERROR(-20000, 'Unexpected Error: ' || SQLERRM);
END update_appointment;
"""

cancel_proc = """
CREATE OR REPLACE PROCEDURE cancel_appointment
(
    p_appointment_id IN appointments.appointment_id%TYPE
)
IS
    v_current_status appointments.status%TYPE;

    e_cannot_cancel_completed EXCEPTION;
    e_already_cancelled       EXCEPTION;
BEGIN
    SELECT status
    INTO v_current_status
    FROM appointments
    WHERE appointment_id = p_appointment_id;

    IF v_current_status = 'Completed' THEN
        RAISE e_cannot_cancel_completed;
    ELSIF v_current_status = 'Cancelled' THEN
        RAISE e_already_cancelled;
    END IF;

    UPDATE appointments
    SET status = 'Cancelled'
    WHERE appointment_id = p_appointment_id;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20002, 'Appointment does not exist.');
    WHEN e_cannot_cancel_completed THEN
        RAISE_APPLICATION_ERROR(-20005, 'Cannot cancel a Completed appointment.');
    WHEN e_already_cancelled THEN
        RAISE_APPLICATION_ERROR(-20006, 'Appointment is already cancelled.');
    WHEN OTHERS THEN
        RAISE_APPLICATION_ERROR(-20000, 'Unexpected Error: ' || SQLERRM);
END cancel_appointment;
"""

if __name__ == "__main__":
    try:
        conn = OracleConnection.get_connection()
        cursor = conn.cursor()
        
        print("Creating UPDATE_APPOINTMENT...")
        cursor.execute(update_proc)
        
        print("Creating CANCEL_APPOINTMENT...")
        cursor.execute(cancel_proc)
        
        conn.commit()
        cursor.close()
        conn.close()
        print("Success!")
    except Exception as e:
        print("Error:", e)
