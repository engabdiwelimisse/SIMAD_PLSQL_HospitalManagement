-- Why Exception Handling?

-- Without exception handling:

-- Error Occurs
--       ↓
-- Program Crashes

-- With exception handling:

-- Error Occurs
--       ↓
-- Catch Error
--       ↓
-- Display Meaningful Message
--       ↓
-- Continue Safely

-- This is professional PL/SQL programming.



-- Exception Categories

-- We need to demonstrate:

-- 1. Predefined Exceptions

-- Built into Oracle.

-- NO_DATA_FOUND
-- TOO_MANY_ROWS
-- ZERO_DIVIDE
-- 2. User Defined Exceptions

-- Created by us.

-- e_duplicate_email
-- e_payment_exceeded
-- e_room_occupied


-- _____________________________________________________________________________________________________________________________________________________

-- 1. Predefined Exceptions


-- EXCEPTION 1 – NO_DATA_FOUND
-- Hospital Scenario

-- Search for a patient.

-- Patient does not exist.

/*
--------------------------------------------------------
Exception : NO_DATA_FOUND

Purpose:
Handle missing patient.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    v_patient_name patients.full_name%TYPE;

BEGIN

    SELECT full_name
    INTO v_patient_name
    FROM patients
    WHERE patient_id = 999;

    DBMS_OUTPUT.PUT_LINE
    (
        v_patient_name
    );

EXCEPTION

    WHEN NO_DATA_FOUND THEN

        DBMS_OUTPUT.PUT_LINE
        (
            'Patient not found.'
        );

END;
/

select * from patients;

-- _____________________________________________________________________________________________________________________________________________________

-- EXCEPTION 2 – TOO_MANY_ROWS
-- Hospital Scenario

-- Find a doctor using a non-unique condition.

-- Doctor Search

-- Query returns multiple doctors:

-- TOO_MANY_ROWS

/*
--------------------------------------------------------
Exception : TOO_MANY_ROWS

Purpose:
Handle multiple rows returned.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    v_doctor_name doctors.full_name%TYPE;

BEGIN

    SELECT full_name
    INTO v_doctor_name
    FROM doctors
    WHERE department_id = 1;

    DBMS_OUTPUT.PUT_LINE
    (
        v_doctor_name
    );

EXCEPTION

    WHEN TOO_MANY_ROWS THEN

        DBMS_OUTPUT.PUT_LINE
        (
            'More than one doctor found.'
        );

END;
/


select * from doctors;

--Make insertion of doctor named by Abdiweli Zain into doctors table with department_id = 1 and follow all columns of doctors table. also use sequece doctor_seq for doctor_id and specialization_id.
INSERT INTO doctors
(
    doctor_id,
    full_name,
    gender,
    email,
    phone,
    department_id,
    specialization_id
)
VALUES
(
    11,
    'Abdiweli Zain',
    'Male',
    'abdiweli.zain@example.com',
    '0611111121',
    1,
    3
);



-- _____________________________________________________________________________________________________________________________________________________

-- EXCEPTION 3 – ZERO_DIVIDE

-- Hospital Scenario

-- Average payment calculation.

/*
--------------------------------------------------------
Exception : ZERO_DIVIDE

Purpose:
Handle division by zero.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    v_total_payment NUMBER := 1000;
    v_payment_count NUMBER := 0;

    v_average NUMBER;

BEGIN

    v_average :=
    v_total_payment / v_payment_count;

    DBMS_OUTPUT.PUT_LINE
    (
        v_average
    );

EXCEPTION

    WHEN ZERO_DIVIDE THEN

        DBMS_OUTPUT.PUT_LINE
        (
            'Cannot divide by zero.'
        );

END;
/

-- _____________________________________________________________________________________________________________________________________________________


--2. User Defined Exceptions

/*
--------------------------------------------------------
Exception : User Defined Exception

e_room_occupied

Purpose:
Prevent room reassignment.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    e_room_occupied EXCEPTION;

    v_room_status rooms.status%TYPE;

BEGIN

    SELECT status
    INTO v_room_status
    FROM rooms
    WHERE room_id = 1;

    IF v_room_status = 'Occupied' THEN

        RAISE e_room_occupied;

    END IF;

    DBMS_OUTPUT.PUT_LINE
    (
        'Room Assigned Successfully.'
    );

EXCEPTION

    WHEN e_room_occupied THEN

        DBMS_OUTPUT.PUT_LINE
        (
            'Room is already occupied.'
        );

END;
/

select * from rooms;

-- _____________________________________________________________________________________________________________________________________________________

-- e_duplicate_email

-- Scenario: A patient tries to register using an email that already exists.

    /*
Exception : e_duplicate_email

Purpose:
Prevent duplicate patient email registration.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    e_duplicate_email EXCEPTION;

    v_email_count NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO v_email_count
    FROM patients
    WHERE email = 'ali@gmail.com';

    IF v_email_count > 0 THEN
        RAISE e_duplicate_email;
    END IF;

    DBMS_OUTPUT.PUT_LINE
    (
        'Patient can be registered.'
    );

EXCEPTION

    WHEN e_duplicate_email THEN

        RAISE_APPLICATION_ERROR
        (
            -20011,
            'Email already exists.'
        );

END;
/

-- _____________________________________________________________________________________________________________________________________________________

-- exception e_payment_exceeded
-- Scenario: Payment amount exceeds bill amount.

/*
--------------------------------------------------------
Exception : e_payment_exceeded

Purpose:
Prevent overpayment of bills.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    e_payment_exceeded EXCEPTION;

    v_bill_total NUMBER := 100;
    v_amount_paid NUMBER := 150;

BEGIN

    IF v_amount_paid > v_bill_total THEN
        RAISE e_payment_exceeded;
    END IF;

    DBMS_OUTPUT.PUT_LINE
    (
        'Payment accepted.'
    );

EXCEPTION

    WHEN e_payment_exceeded THEN

        RAISE_APPLICATION_ERROR
        (
            -20016,
            'Payment exceeds bill amount.'
        );

END;
/