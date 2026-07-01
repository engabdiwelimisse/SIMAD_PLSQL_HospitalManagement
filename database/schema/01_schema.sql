--Table 1: Departments
CREATE TABLE departments (
    department_id NUMBER PRIMARY KEY,
    department_name VARCHAR2(100) NOT NULL UNIQUE
);

--Table 2: Specializations
CREATE TABLE specializations (
    specialization_id NUMBER PRIMARY KEY,
    specialization_name VARCHAR2(100) NOT NULL UNIQUE
);

--Table 3: Doctors
CREATE TABLE doctors (
    doctor_id NUMBER PRIMARY KEY,
    full_name VARCHAR2(100) NOT NULL,
    gender VARCHAR2(10) NOT NULL,
    phone VARCHAR2(20) NOT NULL,
    email VARCHAR2(100) NOT NULL,
    department_id NUMBER NOT NULL,
    specialization_id NUMBER NOT NULL,

    CONSTRAINT uq_doctors_phone
        UNIQUE(phone),

    CONSTRAINT uq_doctors_email
        UNIQUE(email),

    CONSTRAINT chk_doctors_gender
        CHECK(gender IN ('Male','Female')),

    CONSTRAINT fk_doctors_department
        FOREIGN KEY(department_id)
        REFERENCES departments(department_id),

    CONSTRAINT fk_doctors_specialization
        FOREIGN KEY(specialization_id)
        REFERENCES specializations(specialization_id)
);

--Table 4: Patients
CREATE TABLE patients (
    patient_id NUMBER PRIMARY KEY,
    full_name VARCHAR2(100) NOT NULL,
    gender VARCHAR2(10) NOT NULL,
    date_of_birth DATE NOT NULL,
    phone VARCHAR2(20) NOT NULL,
    address VARCHAR2(200),

    CONSTRAINT uq_patients_phone
        UNIQUE(phone),

    CONSTRAINT chk_patients_gender
        CHECK(gender IN ('Male','Female'))
);


--Table 5: Appointments
CREATE TABLE appointments (
    appointment_id NUMBER PRIMARY KEY,
    patient_id NUMBER NOT NULL,
    doctor_id NUMBER NOT NULL,
    appointment_date DATE NOT NULL,
    status VARCHAR2(20) NOT NULL,

    CONSTRAINT chk_appointment_status
        CHECK(status IN
        ('Scheduled','Completed','Cancelled')),

    CONSTRAINT fk_appointments_patient
        FOREIGN KEY(patient_id)
        REFERENCES patients(patient_id),

    CONSTRAINT fk_appointments_doctor
        FOREIGN KEY(doctor_id)
        REFERENCES doctors(doctor_id)
);

--Table 6: Doctor_Schedules
CREATE TABLE doctor_schedules (
    schedule_id NUMBER PRIMARY KEY,
    doctor_id NUMBER NOT NULL,
    available_date DATE NOT NULL,
    start_time VARCHAR2(10) NOT NULL,
    end_time VARCHAR2(10) NOT NULL,

    CONSTRAINT uq_doctor_schedule
        UNIQUE(
            doctor_id,
            available_date,
            start_time
        ),

    CONSTRAINT fk_schedule_doctor
        FOREIGN KEY(doctor_id)
        REFERENCES doctors(doctor_id)
);

--Table 7: Medical_Records
CREATE TABLE medical_records (
    record_id NUMBER PRIMARY KEY,
    appointment_id NUMBER NOT NULL,
    patient_id NUMBER NOT NULL,
    doctor_id NUMBER NOT NULL,
    diagnosis VARCHAR2(300) NOT NULL,
    record_date DATE NOT NULL,

    CONSTRAINT uq_medical_record_appointment
        UNIQUE(appointment_id),

    CONSTRAINT fk_record_appointment
        FOREIGN KEY(appointment_id)
        REFERENCES appointments(appointment_id),

    CONSTRAINT fk_record_patient
        FOREIGN KEY(patient_id)
        REFERENCES patients(patient_id),

    CONSTRAINT fk_record_doctor
        FOREIGN KEY(doctor_id)
        REFERENCES doctors(doctor_id)
);

--Table 8: Medicines
CREATE TABLE medicines (
    medicine_id NUMBER PRIMARY KEY,
    medicine_name VARCHAR2(100) NOT NULL,
    unit_price NUMBER(10,2) NOT NULL,

    CONSTRAINT uq_medicine_name
        UNIQUE(medicine_name),

    CONSTRAINT chk_medicine_price
        CHECK(unit_price >= 0)
);

--Table 9: Prescriptions
CREATE TABLE prescriptions (
    prescription_id NUMBER PRIMARY KEY,
    record_id NUMBER NOT NULL,
    medicine_id NUMBER NOT NULL,
    dosage VARCHAR2(50) NOT NULL,
    duration_days NUMBER NOT NULL,

    CONSTRAINT chk_duration_days
        CHECK(duration_days > 0),

    CONSTRAINT fk_prescription_record
        FOREIGN KEY(record_id)
        REFERENCES medical_records(record_id),

    CONSTRAINT fk_prescription_medicine
        FOREIGN KEY(medicine_id)
        REFERENCES medicines(medicine_id)
);

--Table 10: Bills
CREATE TABLE bills (
    bill_id NUMBER PRIMARY KEY,
    patient_id NUMBER NOT NULL,
    appointment_id NUMBER NOT NULL,
    total_amount NUMBER(10,2) NOT NULL,
    bill_date DATE NOT NULL,
    status VARCHAR2(20) NOT NULL,

    CONSTRAINT uq_bill_appointment
        UNIQUE(appointment_id),

    CONSTRAINT chk_bill_amount
        CHECK(total_amount >= 0),

    CONSTRAINT chk_bill_status
        CHECK(status IN
        ('Pending','Partially Paid','Paid')),

    CONSTRAINT fk_bill_patient
        FOREIGN KEY(patient_id)
        REFERENCES patients(patient_id),

    CONSTRAINT fk_bill_appointment
        FOREIGN KEY(appointment_id)
        REFERENCES appointments(appointment_id)
);

--Table 11: Payments
CREATE TABLE payments (
    payment_id NUMBER PRIMARY KEY,
    bill_id NUMBER NOT NULL,
    amount_paid NUMBER(10,2) NOT NULL,
    payment_method VARCHAR2(30) NOT NULL,
    payment_date DATE NOT NULL,

    CONSTRAINT chk_payment_amount
        CHECK(amount_paid > 0),

    CONSTRAINT fk_payment_bill
        FOREIGN KEY(bill_id)
        REFERENCES bills(bill_id)
);


--Table 12: Roles
CREATE TABLE roles (
    role_id NUMBER PRIMARY KEY,
    role_name VARCHAR2(50) NOT NULL,

    CONSTRAINT uq_role_name
        UNIQUE(role_name)
);


--Table 13: Users
CREATE TABLE users (
    user_id NUMBER PRIMARY KEY,
    username VARCHAR2(50) NOT NULL,
    password VARCHAR2(100) NOT NULL,
    role_id NUMBER NOT NULL,

    CONSTRAINT uq_username
        UNIQUE(username),

    CONSTRAINT fk_user_role
        FOREIGN KEY(role_id)
        REFERENCES roles(role_id)
);

--Table 14: Rooms
CREATE TABLE rooms (
    room_id NUMBER PRIMARY KEY,
    room_number VARCHAR2(20) NOT NULL,
    room_type VARCHAR2(50) NOT NULL,
    status VARCHAR2(20) NOT NULL,

    CONSTRAINT uq_room_number
        UNIQUE(room_number),

    CONSTRAINT chk_room_status
        CHECK(status IN
        ('Available','Occupied'))
);

--Table 15: Admissions
CREATE TABLE admissions (
    admission_id NUMBER PRIMARY KEY,
    patient_id NUMBER NOT NULL,
    room_id NUMBER NOT NULL,
    admission_date DATE NOT NULL,
    discharge_date DATE,

    CONSTRAINT chk_discharge_date
        CHECK(
            discharge_date IS NULL
            OR discharge_date >= admission_date
        ),

    CONSTRAINT fk_admission_patient
        FOREIGN KEY(patient_id)
        REFERENCES patients(patient_id),

    CONSTRAINT fk_admission_room
        FOREIGN KEY(room_id)
        REFERENCES rooms(room_id)
);


ALTER TABLE patients
ADD email VARCHAR2(100);

ALTER TABLE patients
ADD CONSTRAINT uq_patients_email
UNIQUE(email);

ALTER TABLE medicines
ADD stock_quantity NUMBER;

ALTER TABLE medicines
ADD CONSTRAINT chk_stock_quantity
CHECK(stock_quantity >= 0);


-- i need to drop table user
ALTER TABLE users
RENAME COLUMN password TO password_hash;


DESC users;

DESC users;
DESC patients;
DESC medicines;


SELECT constraint_name,
       constraint_type
FROM user_constraints
WHERE table_name = 'PATIENTS';

SELECT constraint_name,
       constraint_type
FROM user_constraints
WHERE table_name = 'MEDICINES';

SELECT constraint_name,
       constraint_type
FROM user_constraints
WHERE table_name = 'USERS';


SELECT constraint_name,
       constraint_type
FROM user_constraints
WHERE table_name = 'MEDICINES';

SELECT constraint_name,
       constraint_type
FROM user_constraints
WHERE table_name = 'USERS';


CREATE SEQUENCE patient_seq
START WITH 11
INCREMENT BY 1;

CREATE SEQUENCE appointment_seq
START WITH 11
INCREMENT BY 1;

CREATE SEQUENCE record_seq
START WITH 11
INCREMENT BY 1;

CREATE SEQUENCE prescription_seq
START WITH 11
INCREMENT BY 1;

CREATE SEQUENCE bill_seq
START WITH 11
INCREMENT BY 1;

CREATE SEQUENCE payment_seq
START WITH 11
INCREMENT BY 1;

CREATE SEQUENCE admission_seq
START WITH 11
INCREMENT BY 1;

SELECT patient_seq.NEXTVAL FROM dual;

SELECT *
FROM USERS;

DESC USERS;

SELECT
    user_id,
    username,
    password_hash,
    role_id
FROM users;



SELECT role_id, role_name
FROM roles
ORDER BY role_id;


SELECT
    status,
    COUNT(*)
FROM appointments
GROUP BY status;

SELECT
    TRUNC(payment_date),
    SUM(amount_paid)
FROM payments
GROUP BY TRUNC(payment_date)
ORDER BY TRUNC(payment_date);



DESC PATIENTS;

DESC APPOINTMENTS;


SELECT
    patient_id,
    full_name
FROM patients
ORDER BY patient_id DESC
FETCH FIRST 5 ROWS ONLY;


SELECT
    appointment_id,
    status,
    appointment_date
FROM appointments
ORDER BY appointment_id DESC
FETCH FIRST 5 ROWS ONLY;