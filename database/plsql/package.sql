/*
--------------------------------------------------------
Package Name : pkg_hospital_management

Purpose:
Hospital Management System Package

Contains:
- Procedures
- Functions

Author:
Hospital Management System Team
--------------------------------------------------------
*/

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


-- After Compilation
-- Verify:

SELECT object_name,
       status
FROM user_objects
WHERE object_type IN ('PACKAGE','PACKAGE BODY');


-- Test Package
BEGIN
    pkg_hospital_management.add_patient
    (
        'Package Test',
        'Male',
        DATE '2000-01-01',
        'package@test.com',
        '0618888888',
        'Mogadishu'
    );
END;
/

select * from patients;