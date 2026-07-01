-- CURSOR 1 – EXPLICIT CURSOR
-- Hospital administrator wants:

-- List all patients
-- Concepts

-- Explicit Cursor requires:

-- DECLARE CURSOR
-- OPEN
-- FETCH
-- CLOSE

-- You control everything manually.

/*
--------------------------------------------------------
Cursor Type : Explicit Cursor

Purpose:
Display all patients.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    CURSOR cur_patients IS
        SELECT patient_id,
               full_name,
               gender
        FROM patients;

    v_patient_id patients.patient_id%TYPE;
    v_full_name  patients.full_name%TYPE;
    v_gender     patients.gender%TYPE;

BEGIN

    OPEN cur_patients;

    LOOP

        FETCH cur_patients
        INTO v_patient_id,
             v_full_name,
             v_gender;

        EXIT WHEN cur_patients%NOTFOUND;

        DBMS_OUTPUT.PUT_LINE
        (
            'ID: ' || v_patient_id ||
            ' Name: ' || v_full_name ||
            ' Gender: ' || v_gender
        );

    END LOOP;

    CLOSE cur_patients;

END;
/

select * from patients;

-- _____________________________________________________________________________________________________________________________________________________



-- CURSOR 2 – PARAMETERIZED CURSOR
-- What is a Parameterized Cursor?
-- A normal cursor always executes the same query.

-- Hospital Scenario

-- The hospital manager wants:

-- Show all appointments for a specific doctor.

/*
--------------------------------------------------------
Cursor Type : Parameterized Cursor

Purpose:
Display appointments for a selected doctor.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    CURSOR cur_doctor_appointments
    (
        p_doctor_id appointments.doctor_id%TYPE
    )
    IS
        SELECT appointment_id,
               patient_id,
               appointment_date,
               status
        FROM appointments
        WHERE doctor_id = p_doctor_id;

    v_appointment_id   appointments.appointment_id%TYPE;
    v_patient_id       appointments.patient_id%TYPE;
    v_appointment_date appointments.appointment_date%TYPE;
    v_status           appointments.status%TYPE;

BEGIN

    OPEN cur_doctor_appointments(1);

    LOOP

        FETCH cur_doctor_appointments
        INTO v_appointment_id,
             v_patient_id,
             v_appointment_date,
             v_status;

        EXIT WHEN cur_doctor_appointments%NOTFOUND;

        DBMS_OUTPUT.PUT_LINE
        (
            'Appointment ID: ' || v_appointment_id ||
            ' Patient ID: ' || v_patient_id ||
            ' Status: ' || v_status
        );

    END LOOP;

    CLOSE cur_doctor_appointments;

END;
/



-- _____________________________________________________________________________________________________________________________________________________
-- CURSOR 3 – CURSOR FOR LOOP

-- Hospital Scenario

-- Management wants a:

-- Doctor Workload Report
-- Showing:

-- Doctor Name
-- Department
-- Specialization

-- for every doctor.


/*
--------------------------------------------------------
Cursor Type : Cursor FOR LOOP

Purpose:
Generate doctor workload report.

Author:
Hospital Management System Team
--------------------------------------------------------
*/
BEGIN

    FOR rec_doctor IN
    (
        SELECT d.doctor_id,
               d.full_name,
               dep.department_name,
               s.specialization_name
        FROM doctors d
        JOIN departments dep
            ON d.department_id = dep.department_id
        JOIN specializations s
            ON d.specialization_id = s.specialization_id
        ORDER BY d.doctor_id
    )
    LOOP

        DBMS_OUTPUT.PUT_LINE
        (
            'Doctor ID: ' || rec_doctor.doctor_id ||
            ' Name: ' || rec_doctor.full_name ||
            ' Department: ' || rec_doctor.department_name ||
            ' Specialization: ' || rec_doctor.specialization_name
        );

    END LOOP;

END;
/

DESC doctors;