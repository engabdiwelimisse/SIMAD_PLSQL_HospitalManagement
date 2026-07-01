-- RECORD 1 – USER DEFINED RECORD
-- Scenario

-- Store patient information inside a record.

/*
--------------------------------------------------------
Record Type : User Defined Record

Purpose:
Store patient information.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    TYPE patient_rec IS RECORD
    (
        patient_id patients.patient_id%TYPE,
        full_name  patients.full_name%TYPE,
        gender     patients.gender%TYPE,
        phone      patients.phone%TYPE
    );

    v_patient patient_rec;

BEGIN

    SELECT patient_id,
           full_name,
           gender,
           phone
    INTO   v_patient.patient_id,
           v_patient.full_name,
           v_patient.gender,
           v_patient.phone
    FROM patients
    WHERE patient_id = 1;

    DBMS_OUTPUT.PUT_LINE
    (
        'Patient ID: ' || v_patient.patient_id
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Name: ' || v_patient.full_name
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Gender: ' || v_patient.gender
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Phone: ' || v_patient.phone
    );

END;
/

-- _____________________________________________________________________________________________________________________________________________________



-- RECORD 2 – %ROWTYPE RECORD
-- Why Use %ROWTYPE?

-- Instead of manually defining:

-- patient_id
-- full_name
-- gender
-- phone

-- Oracle automatically copies the entire table structure.

/*
--------------------------------------------------------
Record Type : %ROWTYPE

Purpose:
Store a complete doctor row.

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    v_doctor doctors%ROWTYPE;

BEGIN

    SELECT *
    INTO v_doctor
    FROM doctors
    WHERE doctor_id = 1;

    DBMS_OUTPUT.PUT_LINE
    (
        'Doctor ID: '
        || v_doctor.doctor_id
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Doctor Name: '
        || v_doctor.full_name
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Email: '
        || v_doctor.email
    );

END;
/

-- Why %ROWTYPE Is Powerful

-- Oracle automatically includes:

-- doctor_id
-- full_name
-- email
-- phone
-- department_id
-- specialization_id
-- ...

-- every column in the table.

-- No need to define fields manually.

-- _____________________________________________________________________________________________________________________________________________________


