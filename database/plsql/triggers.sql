-- TRIGGER 1 – BEFORE TRIGGER
-- Name
-- trg_prevent_double_booking
-- Purpose

-- Prevent a doctor from having multiple appointments on the same date.

/*
--------------------------------------------------------
Trigger Name : trg_prevent_double_booking

Purpose:
Prevent doctors from being booked twice
on the same appointment date.

Table:
appointments

Type:
BEFORE INSERT OR UPDATE

Author:
Hospital Management System Team
--------------------------------------------------------
*/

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

select * from appointments;

-- MAKING TEST APPOINTMENT TO SEE THE TRIGGER IN ACTION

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
 appointment_seq.NEXTVAL,
 8,
 1,
 DATE '2026-06-07',
 'Scheduled'
);


-- Understanding :NEW
-- Oracle automatically provides:
-- :NEW.doctor_id
-- Meaning:
-- The new row being inserted/updated

--Yacnii inta aan Insertion ama update La sameynin Oracle wuxuu hubinayaa in doctor_id iyo appointment_date aysan isku mid ahayn mid horey u jirtay oo aan la cancel gareyn. 
-- Haddii ay jiraan isku mid ah, waxay soo saari doontaa qalad oo ka hortagaysa in la sameeyo double booking.





-- _____________________________________________________________________________________________________________________________________________________


-- TRIGGER 2 – AFTER TRIGGER
-- Name
-- trg_payment_audit
-- Purpose

-- Automatically log every payment.


/*
--------------------------------------------------------
Trigger Name : trg_payment_audit

Purpose:
Automatically create audit records
whenever a payment is inserted.

Table:
payments

Type:
AFTER INSERT

Author:
Hospital Management System Team
--------------------------------------------------------
*/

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



SELECT * FROM payments;

-- Test Trigger 2: Insert a payment using:

INSERT INTO payments
VALUES
(
    payment_seq.NEXTVAL,
    3,
    200,
    'EVC Plus',
    SYSDATE
);

select * from BILLS;




-- Verify Audit Trigger

SELECT *
FROM payment_audit
ORDER BY audit_id DESC;


-- When Compile both triggers. and also test them, you can check their status using the following query:

SELECT trigger_name, status
FROM user_triggers
WHERE trigger_name IN
(
'TRG_PREVENT_DOUBLE_BOOKING',
'TRG_PAYMENT_AUDIT'
);


