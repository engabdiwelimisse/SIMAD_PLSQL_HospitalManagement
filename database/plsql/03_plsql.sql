-- ==========================================================
-- MERGED FROM: package.sql
-- ==========================================================

CREATE OR REPLACE PACKAGE pkg_hospital_management
IS

    PROCEDURE add_patient
    (
        p_full_name      IN patients.full_name%TYPE,
        p_gender         IN patients.gender%TYPE,
        p_date_of_birth  IN patients.date_of_birth%TYPE,
        p_email          IN patients.email%TYPE,
        p_phone          IN patients.phone%TYPE,
        p_address        IN patients.address%TYPE
    );

    PROCEDURE schedule_appointment
    (
        p_patient_id        IN appointments.patient_id%TYPE,
        p_doctor_id         IN appointments.doctor_id%TYPE,
        p_appointment_date  IN appointments.appointment_date%TYPE
    );

    PROCEDURE process_payment
    (
        p_bill_id      IN payments.bill_id%TYPE,
        p_amount_paid  IN OUT payments.amount_paid%TYPE,
        p_method       IN payments.payment_method%TYPE
    );

    FUNCTION calculate_bill
    (
        p_bill_id IN bills.bill_id%TYPE
    )
    RETURN NUMBER;

    FUNCTION get_patient_visit_count
    (
        p_patient_id IN patients.patient_id%TYPE
    )
    RETURN NUMBER;

END pkg_hospital_management;
/

CREATE OR REPLACE PACKAGE BODY pkg_hospital_management
IS

    ----------------------------------------------------
    -- PRIVATE HELPER PROCEDURE
    ----------------------------------------------------

    PROCEDURE check_doctor_availability
    (
        p_doctor_id         IN doctors.doctor_id%TYPE,
        p_appointment_date  IN appointments.appointment_date%TYPE
    )
    IS

        v_count NUMBER;

    BEGIN

        SELECT COUNT(*)
        INTO v_count
        FROM appointments
        WHERE doctor_id = p_doctor_id
        AND appointment_date = p_appointment_date
        AND status <> 'Cancelled';

        IF v_count > 0 THEN
            RAISE_APPLICATION_ERROR
            (
                -20013,
                'Doctor is not available at the selected time.'
            );
        END IF;

    END check_doctor_availability;

    ----------------------------------------------------
    -- ADD PATIENT
    ----------------------------------------------------

    PROCEDURE add_patient
    (
        p_full_name      IN patients.full_name%TYPE,
        p_gender         IN patients.gender%TYPE,
        p_date_of_birth  IN patients.date_of_birth%TYPE,
        p_email          IN patients.email%TYPE,
        p_phone          IN patients.phone%TYPE,
        p_address        IN patients.address%TYPE
    )
    IS

        v_patient_id patients.patient_id%TYPE;

        v_email_count NUMBER;
        v_phone_count NUMBER;

    BEGIN

        SELECT COUNT(*)
        INTO v_email_count
        FROM patients
        WHERE LOWER(email) = LOWER(p_email);

        IF v_email_count > 0 THEN
            RAISE_APPLICATION_ERROR
            (
                -20011,
                'Email already exists.'
            );
        END IF;

        SELECT COUNT(*)
        INTO v_phone_count
        FROM patients
        WHERE phone = p_phone;

        IF v_phone_count > 0 THEN
            RAISE_APPLICATION_ERROR
            (
                -20012,
                'Phone already exists.'
            );
        END IF;

        v_patient_id := patient_seq.NEXTVAL;

        INSERT INTO patients
        (
            patient_id,
            full_name,
            gender,
            date_of_birth,
            phone,
            address,
            email
        )
        VALUES
        (
            v_patient_id,
            p_full_name,
            p_gender,
            p_date_of_birth,
            p_phone,
            p_address,
            p_email
        );

        DBMS_OUTPUT.PUT_LINE
        (
            'Patient Registered Successfully. ID = '
            || v_patient_id
        );

    END add_patient;

    ----------------------------------------------------
    -- SCHEDULE APPOINTMENT
    ----------------------------------------------------

    PROCEDURE schedule_appointment
    (
        p_patient_id        IN appointments.patient_id%TYPE,
        p_doctor_id         IN appointments.doctor_id%TYPE,
        p_appointment_date  IN appointments.appointment_date%TYPE
    )
    IS

        v_appointment_id appointments.appointment_id%TYPE;
        v_patient_count NUMBER;
        v_doctor_count NUMBER;

    BEGIN

        SELECT COUNT(*)
        INTO v_patient_count
        FROM patients
        WHERE patient_id = p_patient_id;

        IF v_patient_count = 0 THEN
            RAISE_APPLICATION_ERROR
            (
                -20002,
                'Patient does not exist.'
            );
        END IF;

        SELECT COUNT(*)
        INTO v_doctor_count
        FROM doctors
        WHERE doctor_id = p_doctor_id;

        IF v_doctor_count = 0 THEN
            RAISE_APPLICATION_ERROR
            (
                -20003,
                'Doctor does not exist.'
            );
        END IF;

        check_doctor_availability
        (
            p_doctor_id,
            p_appointment_date
        );

        v_appointment_id := appointment_seq.NEXTVAL;

        INSERT INTO appointments
        (
            appointment_id,
            patient_id,
            doctor_id,
            appointment_date,
            status
        )
        VALUES
        (
            v_appointment_id,
            p_patient_id,
            p_doctor_id,
            p_appointment_date,
            'Scheduled'
        );

        DBMS_OUTPUT.PUT_LINE
        (
            'Appointment Created. ID = '
            || v_appointment_id
        );

    END schedule_appointment;

    ----------------------------------------------------
    -- PROCESS PAYMENT
    ----------------------------------------------------

    PROCEDURE process_payment
    (
        p_bill_id      IN payments.bill_id%TYPE,
        p_amount_paid  IN OUT payments.amount_paid%TYPE,
        p_method       IN payments.payment_method%TYPE
    )
    IS

        v_payment_id NUMBER;
        v_bill_total NUMBER;
        v_total_paid NUMBER;

    BEGIN

        SELECT total_amount
        INTO v_bill_total
        FROM bills
        WHERE bill_id = p_bill_id;

        SELECT NVL(SUM(amount_paid),0)
        INTO v_total_paid
        FROM payments
        WHERE bill_id = p_bill_id;

        IF (v_total_paid + p_amount_paid) > v_bill_total THEN
            RAISE_APPLICATION_ERROR
            (
                -20016,
                'Payment exceeds bill amount.'
            );
        END IF;

        v_payment_id := payment_seq.NEXTVAL;

        INSERT INTO payments
        (
            payment_id,
            bill_id,
            amount_paid,
            payment_method,
            payment_date
        )
        VALUES
        (
            v_payment_id,
            p_bill_id,
            p_amount_paid,
            p_method,
            SYSDATE
        );

        p_amount_paid := v_total_paid + p_amount_paid;

    END process_payment;

    ----------------------------------------------------
    -- CALCULATE BILL
    ----------------------------------------------------

    FUNCTION calculate_bill
    (
        p_bill_id IN bills.bill_id%TYPE
    )
    RETURN NUMBER
    IS

        v_total_amount NUMBER;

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

    ----------------------------------------------------
    -- GET PATIENT VISIT COUNT
    ----------------------------------------------------

    FUNCTION get_patient_visit_count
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

    END get_patient_visit_count;

END pkg_hospital_management;
/

-- ==========================================================
-- MERGED FROM: procedures.sql
-- ==========================================================

CREATE OR REPLACE PROCEDURE add_patient
(
    p_full_name      IN patients.full_name%TYPE,
    p_gender         IN patients.gender%TYPE,
    p_date_of_birth  IN patients.date_of_birth%TYPE,
    p_email          IN patients.email%TYPE,
    p_phone          IN patients.phone%TYPE,
    p_address        IN patients.address%TYPE
)
IS

    v_patient_id patients.patient_id%TYPE;

    e_duplicate_email EXCEPTION;
    e_duplicate_phone EXCEPTION;

    v_email_count NUMBER;
    v_phone_count NUMBER;

BEGIN

    -- Check duplicate email

    SELECT COUNT(*)
    INTO v_email_count
    FROM patients
    WHERE LOWER(email) = LOWER(p_email);

    IF v_email_count > 0 THEN
        RAISE e_duplicate_email;
    END IF;

    -- Check duplicate phone

    SELECT COUNT(*)
    INTO v_phone_count
    FROM patients
    WHERE phone = p_phone;

    IF v_phone_count > 0 THEN
        RAISE e_duplicate_phone;
    END IF;

    -- Generate patient ID

    v_patient_id := patient_seq.NEXTVAL;

    -- Insert patient

    INSERT INTO patients
    (
        patient_id,
        full_name,
        gender,
        date_of_birth,
        phone,
        address,
        email
    )
    VALUES
    (
        v_patient_id,
        p_full_name,
        p_gender,
        p_date_of_birth,
        p_phone,
        p_address,
        p_email
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Patient Registered Successfully. ID = '
        || v_patient_id
    );

EXCEPTION

    WHEN e_duplicate_email THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Email already exists.'
        );

    WHEN e_duplicate_phone THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Phone already exists.'
        );

    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Unexpected Error: '
            || SQLERRM
        );

END add_patient;
/

SELECT patient_id,
       full_name,
       email
FROM patients
WHERE email = 'ali@gmail.com';

-- _____________________________________________________________________________________________________________________________________________________


-- Before we build Procedure 2, create and test one more sequence:

SELECT appointment_seq.NEXTVAL
FROM dual;

-- If it returns a value (11, 12, etc.), we're ready.


-- PROCEDURE 2 – schedule_appointment

-- This procedure will satisfy the university requirement:

-- One procedure must call another procedure.

-- Step 1: Create Helper Procedure

-- This procedure only checks whether the doctor already has an appointment on the same date.

-- Add this first to procedures.sql.

---HELPER PROCEDURE: Check Doctor Availability IS HERE: 



CREATE OR REPLACE PROCEDURE check_doctor_availability
(
    p_doctor_id         IN doctors.doctor_id%TYPE,
    p_appointment_date  IN appointments.appointment_date%TYPE
)
IS
    v_count NUMBER;

    e_doctor_not_available EXCEPTION;
BEGIN

    SELECT COUNT(*)
    INTO v_count
    FROM appointments
    WHERE doctor_id = p_doctor_id
    AND appointment_date = p_appointment_date
    AND status <> 'Cancelled';

    IF v_count > 0 THEN
        RAISE e_doctor_not_available;
    END IF;

EXCEPTION

    WHEN e_doctor_not_available THEN
        RAISE_APPLICATION_ERROR
        (
            -20001,
            'Doctor is not available at the selected time.'
        );

END check_doctor_availability;
/

-- Why We Created This
-- Instead of putting everything inside one huge procedure: schedule_appointment
-- we split responsibilities.

-- check_doctor_availability
--             ↓
-- schedule_appointment

-- This is how professional systems are built.




-- Compile Helper Procedure

SELECT object_name,status
FROM user_objects
WHERE object_name='CHECK_DOCTOR_AVAILABILITY';



--PROCEDURE 2: Schedule Appointment

CREATE OR REPLACE PROCEDURE schedule_appointment
(
    p_patient_id        IN appointments.patient_id%TYPE,
    p_doctor_id         IN appointments.doctor_id%TYPE,
    p_appointment_date  IN appointments.appointment_date%TYPE
)
IS

    v_appointment_id appointments.appointment_id%TYPE;

    v_patient_count NUMBER;
    v_doctor_count NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO v_patient_count
    FROM patients
    WHERE patient_id = p_patient_id;

    IF v_patient_count = 0 THEN
        RAISE_APPLICATION_ERROR
        (
            -20002,
            'Patient does not exist.'
        );
    END IF;

    SELECT COUNT(*)
    INTO v_doctor_count
    FROM doctors
    WHERE doctor_id = p_doctor_id;

    IF v_doctor_count = 0 THEN
        RAISE_APPLICATION_ERROR
        (
            -20003,
            'Doctor does not exist.'
        );
    END IF;

    check_doctor_availability
    (
        p_doctor_id,
        p_appointment_date
    );

    v_appointment_id := appointment_seq.NEXTVAL;

    INSERT INTO appointments
    (
        appointment_id,
        patient_id,
        doctor_id,
        appointment_date,
        status
    )
    VALUES
    (
        v_appointment_id,
        p_patient_id,
        p_doctor_id,
        p_appointment_date,
        'Scheduled'
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Appointment Created. ID = '
        || v_appointment_id
    );

EXCEPTION

    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: ' || SQLERRM
        );

END schedule_appointment;
/

-- Expected: Doctor is not available at the selected time.
-- because the helper procedure catches the duplicate booking.



-- _____________________________________________________________________________________________________________________________________________________


-- PROCEDURE 3 – create_medical_record

-- Purpose: Creates a medical record after a completed appointment.

--PROCEDURE 3: Create Medical Record

CREATE OR REPLACE PROCEDURE create_medical_record
(
    p_appointment_id IN appointments.appointment_id%TYPE,
    p_diagnosis      IN medical_records.diagnosis%TYPE
)
IS

    v_record_id     medical_records.record_id%TYPE;
    v_patient_id    patients.patient_id%TYPE;
    v_doctor_id     doctors.doctor_id%TYPE;
    v_status        appointments.status%TYPE;

    e_appointment_not_completed EXCEPTION;

BEGIN

    SELECT patient_id,
           doctor_id,
           status
    INTO   v_patient_id,
           v_doctor_id,
           v_status
    FROM appointments
    WHERE appointment_id = p_appointment_id;

    IF v_status <> 'Completed' THEN
        RAISE e_appointment_not_completed;
    END IF;

    v_record_id := record_seq.NEXTVAL;

    INSERT INTO medical_records
    (
        record_id,
        appointment_id,
        patient_id,
        doctor_id,
        diagnosis,
        record_date
    )
    VALUES
    (
        v_record_id,
        p_appointment_id,
        v_patient_id,
        v_doctor_id,
        p_diagnosis,
        SYSDATE
    );

    DBMS_OUTPUT.PUT_LINE
    (
        'Medical Record Created. ID = '
        || v_record_id
    );

EXCEPTION

    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Appointment not found.'
        );

    WHEN e_appointment_not_completed THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Appointment must be completed first.'
        );

    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Unexpected Error: '
            || SQLERRM
        );

END create_medical_record;
/

SELECT *
FROM medical_records
WHERE appointment_id = 7;

-- _____________________________________________________________________________________________________________________________________________________


-- PROCEDURE 4 : generate_bill

-- Now we will satisfy another university requirement:
-- OUT Parameter
-- Until now we have used: IN parameters only.

-- Now we will use: OUT parameter.

-- What is an OUT Parameter?

-- Think of it like this:

-- IN

-- User
--   ↓
-- Procedure

-- Data goes INTO the procedure.

-- OUT

-- Procedure
--    ↓
-- User

-- Data comes OUT of the procedure.

CREATE OR REPLACE PROCEDURE generate_bill
(
    p_appointment_id IN appointments.appointment_id%TYPE,
    p_bill_amount    OUT bills.total_amount%TYPE
)
IS

    v_bill_id NUMBER;

    v_bill_count NUMBER;

    e_bill_exists EXCEPTION;

BEGIN

    SELECT COUNT(*)
    INTO v_bill_count
    FROM bills
    WHERE appointment_id = p_appointment_id;

    IF v_bill_count > 0 THEN
        RAISE e_bill_exists;
    END IF;

    p_bill_amount := 100;

    v_bill_id := bill_seq.NEXTVAL;

    INSERT INTO bills
    (
        bill_id,
        patient_id,
        appointment_id,
        total_amount,
        bill_date,
        status
    )
    SELECT
        v_bill_id,
        patient_id,
        appointment_id,
        p_bill_amount,
        SYSDATE,
        'Pending'
    FROM appointments
    WHERE appointment_id = p_appointment_id;

    DBMS_OUTPUT.PUT_LINE
    (
        'Bill Generated. Bill ID = '
        || v_bill_id
    );

EXCEPTION

    WHEN e_bill_exists THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Bill already exists.'
        );

    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Appointment not found.'
        );

    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Unexpected Error: '
            || SQLERRM
        );

END generate_bill;
/

-- _____________________________________________________________________________________________________________________________________________________


-- PROCEDURE 5 – process_payment


CREATE OR REPLACE PROCEDURE process_payment
(
    p_bill_id       IN payments.bill_id%TYPE,
    p_amount_paid   IN OUT payments.amount_paid%TYPE,
    p_method        IN payments.payment_method%TYPE
)
IS

    v_payment_id NUMBER;

    v_bill_total bills.total_amount%TYPE;

    v_total_paid NUMBER;

    e_payment_exceeded EXCEPTION;

BEGIN

    SELECT total_amount
    INTO v_bill_total
    FROM bills
    WHERE bill_id = p_bill_id;

    SELECT NVL(SUM(amount_paid),0)
    INTO v_total_paid
    FROM payments
    WHERE bill_id = p_bill_id;

    IF (v_total_paid + p_amount_paid) > v_bill_total THEN
        RAISE e_payment_exceeded;
    END IF;

    v_payment_id := payment_seq.NEXTVAL;

    INSERT INTO payments
    (
        payment_id,
        bill_id,
        amount_paid,
        payment_method,
        payment_date
    )
    VALUES
    (
        v_payment_id,
        p_bill_id,
        p_amount_paid,
        p_method,
        SYSDATE
    );

    p_amount_paid := v_total_paid + p_amount_paid;

    DBMS_OUTPUT.PUT_LINE
    (
        'Payment Processed Successfully.'
    );

EXCEPTION

    WHEN e_payment_exceeded THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Payment exceeds bill amount.'
        );

    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Error: Bill not found.'
        );

    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE
        (
            'Unexpected Error: '
            || SQLERRM
        );

END process_payment;
/

SELECT object_name
FROM user_objects
WHERE object_type = 'PACKAGE';

DESC PATIENTS;





----create procedure to update patient information 
CREATE OR REPLACE PROCEDURE UPDATE_PATIENT
(
    P_PATIENT_ID      IN NUMBER,
    P_FULL_NAME       IN VARCHAR2,
    P_GENDER          IN VARCHAR2,
    P_DATE_OF_BIRTH   IN DATE,
    P_EMAIL           IN VARCHAR2,
    P_PHONE           IN VARCHAR2,
    P_ADDRESS         IN VARCHAR2
)
IS

    E_PATIENT_NOT_FOUND EXCEPTION;

    V_PATIENT_COUNT NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO V_PATIENT_COUNT
    FROM PATIENTS
    WHERE PATIENT_ID = P_PATIENT_ID;

    IF V_PATIENT_COUNT = 0 THEN
        RAISE E_PATIENT_NOT_FOUND;
    END IF;

    UPDATE PATIENTS
    SET
        FULL_NAME = P_FULL_NAME,
        GENDER = P_GENDER,
        DATE_OF_BIRTH = P_DATE_OF_BIRTH,
        EMAIL = P_EMAIL,
        PHONE = P_PHONE,
        ADDRESS = P_ADDRESS
    WHERE PATIENT_ID = P_PATIENT_ID;

    DBMS_OUTPUT.PUT_LINE(
        'Patient Updated Successfully'
    );

EXCEPTION

    WHEN E_PATIENT_NOT_FOUND THEN

        DBMS_OUTPUT.PUT_LINE(
            'Patient Not Found'
        );

    WHEN OTHERS THEN

        DBMS_OUTPUT.PUT_LINE(
            SQLERRM
        );

END UPDATE_PATIENT;
/

commit;



----create procedure to delete patient information
CREATE OR REPLACE PROCEDURE DELETE_PATIENT
(
    P_PATIENT_ID IN NUMBER
)
IS

    E_PATIENT_NOT_FOUND EXCEPTION;

    V_PATIENT_COUNT NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO V_PATIENT_COUNT
    FROM PATIENTS
    WHERE PATIENT_ID = P_PATIENT_ID;

    IF V_PATIENT_COUNT = 0 THEN
        RAISE E_PATIENT_NOT_FOUND;
    END IF;

    DELETE FROM PATIENTS
    WHERE PATIENT_ID = P_PATIENT_ID;

    DBMS_OUTPUT.PUT_LINE(
        'Patient Deleted Successfully'
    );

EXCEPTION

    WHEN E_PATIENT_NOT_FOUND THEN

        DBMS_OUTPUT.PUT_LINE(
            'Patient Not Found'
        );

    WHEN OTHERS THEN

        DBMS_OUTPUT.PUT_LINE(
            SQLERRM
        );

END DELETE_PATIENT;
/

SELECT OBJECT_NAME
FROM USER_OBJECTS
WHERE OBJECT_TYPE = 'PROCEDURE'
ORDER BY OBJECT_NAME;








-----------------------------------


-- Oracle Doctor CRUD Procedures



--ADD_DOCTOR

CREATE OR REPLACE PROCEDURE ADD_DOCTOR
(
    P_FULL_NAME          IN VARCHAR2,
    P_GENDER             IN VARCHAR2,
    P_PHONE              IN VARCHAR2,
    P_EMAIL              IN VARCHAR2,
    P_DEPARTMENT_ID      IN NUMBER,
    P_SPECIALIZATION_ID  IN NUMBER
)
IS

    E_DUPLICATE_EMAIL EXCEPTION;
    E_DUPLICATE_PHONE EXCEPTION;

    V_EMAIL_COUNT NUMBER;
    V_PHONE_COUNT NUMBER;
    V_DOCTOR_ID NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO V_EMAIL_COUNT
    FROM DOCTORS
    WHERE LOWER(EMAIL)=LOWER(P_EMAIL);

    IF V_EMAIL_COUNT > 0 THEN
        RAISE E_DUPLICATE_EMAIL;
    END IF;

    SELECT COUNT(*)
    INTO V_PHONE_COUNT
    FROM DOCTORS
    WHERE PHONE=P_PHONE;

    IF V_PHONE_COUNT > 0 THEN
        RAISE E_DUPLICATE_PHONE;
    END IF;

    SELECT NVL(MAX(DOCTOR_ID),0)+1
    INTO V_DOCTOR_ID
    FROM DOCTORS;

    INSERT INTO DOCTORS
    (
        DOCTOR_ID,
        FULL_NAME,
        GENDER,
        PHONE,
        EMAIL,
        DEPARTMENT_ID,
        SPECIALIZATION_ID
    )
    VALUES
    (
        V_DOCTOR_ID,
        P_FULL_NAME,
        P_GENDER,
        P_PHONE,
        P_EMAIL,
        P_DEPARTMENT_ID,
        P_SPECIALIZATION_ID
    );

    DBMS_OUTPUT.PUT_LINE(
        'Doctor Added Successfully'
    );

EXCEPTION

    WHEN E_DUPLICATE_EMAIL THEN
        raise_application_error(
            -20001,
            'Email Already Exists'
        );

    WHEN E_DUPLICATE_PHONE THEN
        raise_application_error(
            -20002,
            'Phone Already Exists'
        );

    WHEN OTHERS THEN
        raise_application_error(
            -20003,
            SQLERRM
        );

END;
/

-----UPDATE DOCTPR  
CREATE OR REPLACE PROCEDURE UPDATE_DOCTOR
(
    P_DOCTOR_ID          IN NUMBER,
    P_FULL_NAME          IN VARCHAR2,
    P_GENDER             IN VARCHAR2,
    P_PHONE              IN VARCHAR2,
    P_EMAIL              IN VARCHAR2,
    P_DEPARTMENT_ID      IN NUMBER,
    P_SPECIALIZATION_ID  IN NUMBER
)
IS

    E_DUPLICATE_EMAIL EXCEPTION;
    E_DUPLICATE_PHONE EXCEPTION;

    V_EMAIL_COUNT NUMBER;
    V_PHONE_COUNT NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO V_EMAIL_COUNT
    FROM DOCTORS
    WHERE LOWER(EMAIL)=LOWER(P_EMAIL)
      AND DOCTOR_ID <> P_DOCTOR_ID;

    IF V_EMAIL_COUNT > 0 THEN
        RAISE E_DUPLICATE_EMAIL;
    END IF;

    SELECT COUNT(*)
    INTO V_PHONE_COUNT
    FROM DOCTORS
    WHERE PHONE=P_PHONE
      AND DOCTOR_ID <> P_DOCTOR_ID;

    IF V_PHONE_COUNT > 0 THEN
        RAISE E_DUPLICATE_PHONE;
    END IF;

    UPDATE DOCTORS
    SET
        FULL_NAME = P_FULL_NAME,
        GENDER = P_GENDER,
        PHONE = P_PHONE,
        EMAIL = P_EMAIL,
        DEPARTMENT_ID = P_DEPARTMENT_ID,
        SPECIALIZATION_ID = P_SPECIALIZATION_ID
    WHERE DOCTOR_ID = P_DOCTOR_ID;

    DBMS_OUTPUT.PUT_LINE(
        'Doctor Updated Successfully'
    );

EXCEPTION

    WHEN E_DUPLICATE_EMAIL THEN
        raise_application_error(
            -20006,
            'Email Already Exists'
        );

    WHEN E_DUPLICATE_PHONE THEN
        raise_application_error(
            -20007,
            'Phone Already Exists'
        );

    WHEN OTHERS THEN
        raise_application_error(
            -20004,
            SQLERRM
        );

END;
/

---DELETE DOCTOR

CREATE OR REPLACE PROCEDURE DELETE_DOCTOR
(
    P_DOCTOR_ID IN NUMBER
)
IS
BEGIN

    DELETE FROM DOCTORS
    WHERE DOCTOR_ID = P_DOCTOR_ID;

    DBMS_OUTPUT.PUT_LINE(
        'Doctor Deleted Successfully'
    );

EXCEPTION

    WHEN OTHERS THEN
        raise_application_error(
            -20005,
            SQLERRM
        );

END;
/

SELECT OBJECT_NAME
FROM USER_OBJECTS
WHERE OBJECT_TYPE='PROCEDURE'
ORDER BY OBJECT_NAME;

-- _____________________________________________________________________________________________________________________________________________________


-- PROCEDURE 8 - update_appointment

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

    DBMS_OUTPUT.PUT_LINE('Appointment Updated Successfully. ID = ' || p_appointment_id);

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
/

-- PROCEDURE 9 - cancel_appointment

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

    DBMS_OUTPUT.PUT_LINE('Appointment Cancelled Successfully. ID = ' || p_appointment_id);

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
/

-- ==========================================================
-- MERGED FROM: functions.sql
-- ==========================================================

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

-- ==========================================================
-- MERGED FROM: triggers.sql
-- ==========================================================

CREATE OR REPLACE TRIGGER trg_prevent_double_booking
BEFORE INSERT OR UPDATE
ON appointments
FOR EACH ROW
DECLARE

    v_count NUMBER;

BEGIN

    SELECT COUNT(*)
    INTO v_count
    FROM appointments
    WHERE doctor_id = :NEW.doctor_id
    AND appointment_date = :NEW.appointment_date
    AND appointment_id <> NVL(:NEW.appointment_id,-1)
    AND status <> 'Cancelled';

    IF v_count > 0 THEN

        RAISE_APPLICATION_ERROR
        (
            -20101,
            'Doctor already has an appointment on this date.'
        );

    END IF;

END;
/

CREATE OR REPLACE TRIGGER trg_payment_audit
AFTER INSERT
ON payments
FOR EACH ROW
BEGIN

    INSERT INTO payment_audit
    (
        audit_id,
        payment_id,
        bill_id,
        amount_paid,
        audit_date,
        action_type
    )
    VALUES
    (
        audit_seq.NEXTVAL,
        :NEW.payment_id,
        :NEW.bill_id,
        :NEW.amount_paid,
        SYSDATE,
        'INSERT'
    );

END;
/