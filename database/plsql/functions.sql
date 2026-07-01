/*
--------------------------------------------------------
Function Name : calculate_bill

Purpose:
Return the total amount of a bill.

Parameters:
p_bill_id

Returns:
Bill total amount

Author:
Hospital Management System Team
--------------------------------------------------------
*/

CREATE OR REPLACE FUNCTION calculate_bill
(
    p_bill_id IN bills.bill_id%TYPE
)
RETURN NUMBER
IS

    v_total_amount bills.total_amount%TYPE;

BEGIN

    SELECT total_amount
    INTO v_total_amount
    FROM bills
    WHERE bill_id = p_bill_id;

    RETURN v_total_amount;

EXCEPTION

    WHEN NO_DATA_FOUND THEN
        RETURN 0;

END calculate_bill;
/

-- Test Function 1

select * from bills;

DECLARE
    v_amount NUMBER;
BEGIN

    v_amount := calculate_bill(9999);

    DBMS_OUTPUT.PUT_LINE
    (
        'Bill Amount = '
        || v_amount
    );

END;
/






-- _____________________________________________________________________________________________________________________________________________________


-- FUNCTION 2 – get_patient_visit_count

-- Now we create a function that returns:

-- How many appointments a patient has.

-- This is a very realistic hospital report function.

-- Purpose

-- Example:

-- Patient ID = 1

-- Appointments:

-- Appointment 1
-- Appointment 11
-- Appointment 15

-- Result:

-- 3



/*
--------------------------------------------------------
Function Name : get_patient_visit_count

Purpose:
Return total number of appointments
for a specific patient.

Parameters:
p_patient_id

Returns:
Number of visits

Author:
Hospital Management System Team
--------------------------------------------------------
*/

CREATE OR REPLACE FUNCTION get_patient_visit_count
(
    p_patient_id IN patients.patient_id%TYPE
)
RETURN NUMBER
IS

    v_visit_count NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO v_visit_count
    FROM appointments
    WHERE patient_id = p_patient_id;

    RETURN v_visit_count;

EXCEPTION

    WHEN OTHERS THEN
        RETURN 0;

END get_patient_visit_count;
/


-- Test Function

SET SERVEROUTPUT ON;

DECLARE
    v_visits NUMBER;
BEGIN

    v_visits := get_patient_visit_count(1);

    DBMS_OUTPUT.PUT_LINE
    (
        'Patient Visits = '
        || v_visits
    );

END;
/


-- Another Test Non-existing patient:


DECLARE
    v_visits NUMBER;
BEGIN

    v_visits := get_patient_visit_count(999);

    DBMS_OUTPUT.PUT_LINE
    (
        'Patient Visits = '
        || v_visits
    );

END;
/



-- _____________________________________________________________________________________________________________________________________________________

-- FUNCTION 3 – get_doctor_appointment_count

-- Purpose

-- Return the number of appointments assigned to a doctor.

-- Example:

-- Doctor ID = 1

-- Appointments:

-- 1
-- 11
-- 13

-- Result:

-- 3





/*
--------------------------------------------------------
Function Name : get_doctor_appointment_count

Purpose:
Return total number of appointments
assigned to a specific doctor.

Parameters:
p_doctor_id

Returns:
Number of appointments

Author:
Hospital Management System Team
--------------------------------------------------------
*/

CREATE OR REPLACE FUNCTION get_doctor_appointment_count
(
    p_doctor_id IN doctors.doctor_id%TYPE
)
RETURN NUMBER
IS

    v_appointment_count NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO v_appointment_count
    FROM appointments
    WHERE doctor_id = p_doctor_id;

    RETURN v_appointment_count;

EXCEPTION

    WHEN OTHERS THEN
        RETURN 0;

END get_doctor_appointment_count;
/

-- Test Function

SET SERVEROUTPUT ON;

DECLARE
    v_count NUMBER;
BEGIN

    v_count := get_doctor_appointment_count(1);

    DBMS_OUTPUT.PUT_LINE
    (
        'Doctor Appointment Count = '
        || v_count
    );

END;
/


-- Another Test
DECLARE
    v_count NUMBER;
BEGIN

    v_count := get_doctor_appointment_count(999);

    DBMS_OUTPUT.PUT_LINE
    (
        'Doctor Appointment Count = '
        || v_count
    );

END;
/


SELECT * FROM APPOINTMENTS;