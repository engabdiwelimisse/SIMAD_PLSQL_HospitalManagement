-- SET SERVEROUTPUT ON;

-- PROMPT
-- PROMPT ==================================================
-- PROMPT HOSPITAL MANAGEMENT SYSTEM
-- PROMPT FINAL DEMONSTRATION SCRIPT
-- PROMPT ==================================================
-- PROMPT

-- /*======================================================
-- DEMO 1 - DATABASE OVERVIEW
-- ======================================================*/

-- PROMPT DATABASE STATISTICS

-- SELECT COUNT(*) AS TOTAL_PATIENTS
-- FROM patients;

-- SELECT COUNT(*) AS TOTAL_DOCTORS
-- FROM doctors;

-- SELECT COUNT(*) AS TOTAL_APPOINTMENTS
-- FROM appointments;

-- SELECT COUNT(*) AS TOTAL_BILLS
-- FROM bills;

-- SELECT COUNT(*) AS TOTAL_PAYMENTS
-- FROM payments;

-- /*======================================================
-- DEMO 2 - PROCEDURE: ADD PATIENT
-- ======================================================*/

-- PROMPT
-- PROMPT ADDING NEW PATIENT

-- BEGIN

-- ```
-- add_patient
-- (
--     'Demo Patient',
--     'Male',
--     DATE '2000-01-01',
--     'demo_patient_final@test.com',
--     '0619991111',
--     'Mogadishu'
-- );
-- ```

-- END;
-- /

-- SELECT patient_id,
-- full_name,
-- email
-- FROM patients
-- WHERE email = '[demo_patient_final@test.com](mailto:demo_patient_final@test.com)';

-- /*======================================================
-- DEMO 3 - PROCEDURE: SCHEDULE APPOINTMENT
-- ======================================================*/

-- PROMPT
-- PROMPT SCHEDULING APPOINTMENT

-- BEGIN

-- ```
-- schedule_appointment
-- (
--     1,
--     1,
--     DATE '2026-12-01'
-- );
-- ```

-- END;
-- /

-- SELECT *
-- FROM appointments
-- ORDER BY appointment_id DESC;

-- /*======================================================
-- DEMO 4 - PROCEDURE: CREATE MEDICAL RECORD
-- ======================================================*/

-- PROMPT
-- PROMPT CREATING MEDICAL RECORD

-- BEGIN

-- ```
-- create_medical_record
-- (
--     1,
--     'Routine medical check-up completed.'
-- );
-- ```

-- END;
-- /

-- SELECT *
-- FROM medical_records
-- ORDER BY record_id DESC;

-- /*======================================================
-- DEMO 5 - PROCEDURE: GENERATE BILL
-- ======================================================*/

-- PROMPT
-- PROMPT GENERATING BILL

-- DECLARE

-- ```
-- v_bill_amount NUMBER;
-- ```

-- BEGIN

-- ```
-- generate_bill
-- (
--     1,
--     v_bill_amount
-- );

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Generated Bill Amount = '
--     || v_bill_amount
-- );
-- ```

-- END;
-- /

-- SELECT *
-- FROM bills
-- ORDER BY bill_id DESC;

-- /*======================================================
-- DEMO 6 - PROCEDURE: PROCESS PAYMENT
-- ======================================================*/

-- PROMPT
-- PROMPT PROCESSING PAYMENT

-- DECLARE

-- ```
-- v_paid NUMBER := 25;
-- ```

-- BEGIN

-- ```
-- process_payment
-- (
--     1,
--     v_paid,
--     'Cash'
-- );

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Total Paid = '
--     || v_paid
-- );
-- ```

-- END;
-- /

-- SELECT *
-- FROM payments
-- ORDER BY payment_id DESC;

-- /*======================================================
-- DEMO 7 - FUNCTIONS
-- ======================================================*/

-- PROMPT
-- PROMPT FUNCTION DEMONSTRATIONS

-- DECLARE

-- ```
-- v_amount NUMBER;
-- v_visits NUMBER;
-- v_doctor_count NUMBER;
-- ```

-- BEGIN

-- ```
-- v_amount := calculate_bill(1);

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Bill Amount = '
--     || v_amount
-- );

-- v_visits :=
-- get_patient_visit_count(1);

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Patient Visits = '
--     || v_visits
-- );

-- v_doctor_count :=
-- get_doctor_appointment_count(1);

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Doctor Appointments = '
--     || v_doctor_count
-- );
-- ```

-- END;
-- /

-- /*======================================================
-- DEMO 8 - PACKAGE
-- ======================================================*/

-- PROMPT
-- PROMPT PACKAGE DEMONSTRATION

-- BEGIN

-- ```
-- pkg_hospital_management.add_patient
-- (
--     'Package Demo Patient',
--     'Female',
--     DATE '2001-06-15',
--     'package_demo_final@test.com',
--     '0617771111',
--     'Mogadishu'
-- );
-- ```

-- END;
-- /

-- DECLARE

-- ```
-- v_count NUMBER;
-- ```

-- BEGIN

-- ```
-- v_count :=
-- pkg_hospital_management.get_patient_visit_count(1);

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Package Function Result = '
--     || v_count
-- );
-- ```

-- END;
-- /

-- /*======================================================
-- DEMO 9 - TRIGGER TEST
-- ======================================================*/

-- PROMPT
-- PROMPT DOUBLE BOOKING TRIGGER TEST

-- INSERT INTO appointments
-- (
-- appointment_id,
-- patient_id,
-- doctor_id,
-- appointment_date,
-- status
-- )
-- VALUES
-- (
-- appointment_seq.NEXTVAL,
-- 2,
-- 1,
-- DATE '2026-12-01',
-- 'Scheduled'
-- );

-- /*======================================================
-- DEMO 10 - AUDIT TRIGGER TEST
-- ======================================================*/

-- PROMPT
-- PROMPT PAYMENT AUDIT TEST

-- INSERT INTO payments
-- (
-- payment_id,
-- bill_id,
-- amount_paid,
-- payment_method,
-- payment_date
-- )
-- VALUES
-- (
-- payment_seq.NEXTVAL,
-- 1,
-- 10,
-- 'Cash',
-- SYSDATE
-- );
-- /

-- SELECT *
-- FROM payment_audit
-- ORDER BY audit_id DESC;

-- /*======================================================
-- DEMO 11 - EXPLICIT CURSOR
-- ======================================================*/

-- DECLARE

-- ```
-- CURSOR cur_patients IS
--     SELECT patient_id,
--            full_name
--     FROM patients;

-- v_patient_id patients.patient_id%TYPE;
-- v_name patients.full_name%TYPE;
-- ```

-- BEGIN

-- ```
-- OPEN cur_patients;

-- LOOP

--     FETCH cur_patients
--     INTO v_patient_id,
--          v_name;

--     EXIT WHEN cur_patients%NOTFOUND;

--     DBMS_OUTPUT.PUT_LINE
--     (
--         'Patient: '
--         || v_name
--     );

-- END LOOP;

-- CLOSE cur_patients;
-- ```

-- END;
-- /

-- /*======================================================
-- DEMO 12 - USER DEFINED RECORD
-- ======================================================*/

-- DECLARE

-- ```
-- TYPE patient_record_type IS RECORD
-- (
--     patient_id patients.patient_id%TYPE,
--     full_name patients.full_name%TYPE
-- );

-- v_patient patient_record_type;
-- ```

-- BEGIN

-- ```
-- SELECT patient_id,
--        full_name
-- INTO   v_patient.patient_id,
--        v_patient.full_name
-- FROM patients
-- WHERE patient_id = 1;

-- DBMS_OUTPUT.PUT_LINE
-- (
--     v_patient.full_name
-- );
-- ```

-- END;
-- /

-- /*======================================================
-- DEMO 13 - %ROWTYPE RECORD
-- ======================================================*/

-- DECLARE

-- ```
-- v_doctor doctors%ROWTYPE;
-- ```

-- BEGIN

-- ```
-- SELECT *
-- INTO v_doctor
-- FROM doctors
-- WHERE doctor_id = 1;

-- DBMS_OUTPUT.PUT_LINE
-- (
--     v_doctor.full_name
-- );
-- ```

-- END;
-- /

-- /*======================================================
-- DEMO 14 - ASSOCIATIVE ARRAY
-- ======================================================*/

-- DECLARE

-- ```
-- TYPE doctor_array IS TABLE OF VARCHAR2(100)
-- INDEX BY PLS_INTEGER;

-- v_doctors doctor_array;
-- ```

-- BEGIN

-- ```
-- v_doctors(1) := 'Doctor One';
-- v_doctors(2) := 'Doctor Two';

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Total Doctors = '
--     || v_doctors.COUNT
-- );
-- ```

-- END;
-- /

-- /*======================================================
-- DEMO 15 - NESTED TABLE
-- ======================================================*/

-- DECLARE

-- ```
-- TYPE medicine_table IS TABLE OF VARCHAR2(100);

-- v_medicines medicine_table :=
-- medicine_table();
-- ```

-- BEGIN

-- ```
-- v_medicines.EXTEND;
-- v_medicines(1) := 'Paracetamol';

-- DBMS_OUTPUT.PUT_LINE
-- (
--     'Medicine Count = '
--     || v_medicines.COUNT
-- );
-- ```

-- END;
-- /

-- /*======================================================
-- DEMO 16 - EXCEPTION HANDLING
-- ======================================================*/

-- DECLARE

-- ```
-- v_name patients.full_name%TYPE;
-- ```

-- BEGIN

-- ```
-- SELECT full_name
-- INTO v_name
-- FROM patients
-- WHERE patient_id = 999999;
-- ```

-- EXCEPTION

-- ```
-- WHEN NO_DATA_FOUND THEN

--     DBMS_OUTPUT.PUT_LINE
--     (
--         'Patient not found.'
--     );
-- ```

-- END;
-- /

-- PROMPT
-- PROMPT ==================================================
-- PROMPT END OF HMS DEMONSTRATION
-- PROMPT ==================================================
-- PROMPT
