-- INSERTION ORDER
-- We will insert data in this order:

-------------------------------------------PART 1 - DATA INSERTION PARENT TABLES-----------------

-- SECTION 1 – DEPARTMENTS

INSERT INTO departments VALUES (1,'Cardiology');
INSERT INTO departments VALUES (2,'Neurology');
INSERT INTO departments VALUES (3,'Dentistry');
INSERT INTO departments VALUES (4,'Pediatrics');
INSERT INTO departments VALUES (5,'Orthopedics');
INSERT INTO departments VALUES (6,'Dermatology');
INSERT INTO departments VALUES (7,'Radiology');
INSERT INTO departments VALUES (8,'Oncology');
INSERT INTO departments VALUES (9,'Emergency');
INSERT INTO departments VALUES (10,'General Medicine');

Select * from departments;

-- SECTION 2 – SPECIALIZATIONS
INSERT INTO specializations VALUES (1,'Cardiologist');
INSERT INTO specializations VALUES (2,'Neurologist');
INSERT INTO specializations VALUES (3,'Dentist');
INSERT INTO specializations VALUES (4,'Pediatrician');
INSERT INTO specializations VALUES (5,'Orthopedic Surgeon');
INSERT INTO specializations VALUES (6,'Dermatologist');
INSERT INTO specializations VALUES (7,'Radiologist');
INSERT INTO specializations VALUES (8,'Oncologist');
INSERT INTO specializations VALUES (9,'Emergency Physician');
INSERT INTO specializations VALUES (10,'General Practitioner');

select * from specializations;

-- SECTION 3 – ROLES
INSERT INTO roles VALUES (1,'Admin');
INSERT INTO roles VALUES (2,'Doctor');
INSERT INTO roles VALUES (3,'Receptionist');
INSERT INTO roles VALUES (4,'Cashier');
INSERT INTO roles VALUES (5,'Nurse');
INSERT INTO roles VALUES (6,'Lab Technician');
INSERT INTO roles VALUES (7,'Pharmacist');
INSERT INTO roles VALUES (8,'Manager');
INSERT INTO roles VALUES (9,'Supervisor');
INSERT INTO roles VALUES (10,'Auditor');
INSERT INTO roles VALUES (11,'Super Admin');
INSERT INTO roles VALUES (12,'Patient');

select * from roles;


-- SECTION 4 – ROOMS
INSERT INTO rooms VALUES (1,'R101','General','Available');
INSERT INTO rooms VALUES (2,'R102','General','Available');
INSERT INTO rooms VALUES (3,'R103','Private','Available');
INSERT INTO rooms VALUES (4,'R104','Private','Available');
INSERT INTO rooms VALUES (5,'R105','ICU','Occupied');
INSERT INTO rooms VALUES (6,'R106','ICU','Available');
INSERT INTO rooms VALUES (7,'R107','General','Available');
INSERT INTO rooms VALUES (8,'R108','Private','Occupied');
INSERT INTO rooms VALUES (9,'R109','ICU','Available');
INSERT INTO rooms VALUES (10,'R110','General','Available');

select * from rooms;

-- SECTION 5 – MEDICINES (includes stock_quantity enhancement)

INSERT INTO medicines VALUES (1,'Paracetamol',2.50,500);
INSERT INTO medicines VALUES (2,'Ibuprofen',3.00,300);
INSERT INTO medicines VALUES (3,'Amoxicillin',5.00,200);
INSERT INTO medicines VALUES (4,'Aspirin',1.50,400);
INSERT INTO medicines VALUES (5,'Metformin',4.00,250);
INSERT INTO medicines VALUES (6,'Omeprazole',6.50,180);
INSERT INTO medicines VALUES (7,'Azithromycin',8.00,150);
INSERT INTO medicines VALUES (8,'Cetirizine',2.00,350);
INSERT INTO medicines VALUES (9,'Vitamin C',1.00,600);
INSERT INTO medicines VALUES (10,'Insulin',15.00,100);

select * from medicines;

-- SECTION 6 – DOCTORS

INSERT INTO doctors VALUES
(1,'Ahmed Hassan','Male','0611111111',
'ahmed@hospital.com',1,1);

INSERT INTO doctors VALUES
(2,'Amina Ali','Female','0611111112',
'amina@hospital.com',2,2);

INSERT INTO doctors VALUES
(3,'Mohamed Noor','Male','0611111113',
'mohamed@hospital.com',3,3);

INSERT INTO doctors VALUES
(4,'Fatima Omar','Female','0611111114',
'fatima@hospital.com',4,4);

INSERT INTO doctors VALUES
(5,'Abdi Yusuf','Male','0611111115',
'abdi@hospital.com',5,5);

INSERT INTO doctors VALUES
(6,'Hodan Ahmed','Female','0611111116',
'hodan@hospital.com',6,6);

INSERT INTO doctors VALUES
(7,'Ali Farah','Male','0611111117',
'ali@hospital.com',7,7);

INSERT INTO doctors VALUES
(8,'Sahra Jama','Female','0611111118',
'sahra@hospital.com',8,8);

INSERT INTO doctors VALUES
(9,'Mustafa Aden','Male','0611111119',
'mustafa@hospital.com',9,9);

INSERT INTO doctors VALUES
(10,'Maryan Warsame','Female','0611111120',
'maryan@hospital.com',10,10);


INSERT INTO doctors VALUES
(12,'Drs. Aisha Isse','Female','0611111122',
'aisha@hospital.com',10,10);
commit;

select * from doctors;

SELECT COUNT(*) FROM departments;
SELECT COUNT(*) FROM specializations;
SELECT COUNT(*) FROM roles;
SELECT COUNT(*) FROM rooms;
SELECT COUNT(*) FROM medicines;
SELECT COUNT(*) FROM doctors;

--------------------------------------------------------------PART 2 - DATA INSERTION-----------------

-- SECTION 7 – USERS (Using password_hash column)

INSERT INTO users VALUES (1,'admin1','hashed_admin123',1);
INSERT INTO users VALUES (2,'doctor1','hashed_doctor123',2);
INSERT INTO users VALUES (3,'reception1','hashed_reception123',3);
INSERT INTO users VALUES (4,'cashier1','hashed_cashier123',4);
INSERT INTO users VALUES (5,'nurse1','hashed_nurse123',5);
INSERT INTO users VALUES (6,'labtech1','hashed_lab123',6);
INSERT INTO users VALUES (7,'pharmacy1','hashed_pharmacy123',7);
INSERT INTO users VALUES (8,'manager1','hashed_manager123',8);
INSERT INTO users VALUES (9,'supervisor1','hashed_super123',9);
INSERT INTO users VALUES (10,'auditor1','hashed_auditor123',10);

select * from users;

-- SECTION 8 – PATIENTS (Includes EMAIL column enhancement)

INSERT INTO patients VALUES
(1,'Abdullahi Mohamed','Male',
TO_DATE('15-03-1995','DD-MM-YYYY'),
'0612220001',
'Mogadishu',
'abdullahi@gmail.com');

INSERT INTO patients VALUES
(2,'Asha Ali','Female',
TO_DATE('10-07-1998','DD-MM-YYYY'),
'0612220002',
'Mogadishu',
'asha@gmail.com');

INSERT INTO patients VALUES
(3,'Mohamed Hassan','Male',
TO_DATE('22-01-1987','DD-MM-YYYY'),
'0612220003',
'Kismayo',
'mohamed@gmail.com');

INSERT INTO patients VALUES
(4,'Hodan Nur','Female',
TO_DATE('18-06-1992','DD-MM-YYYY'),
'0612220004',
'Baidoa',
'hodan@gmail.com');

INSERT INTO patients VALUES
(5,'Yusuf Ahmed','Male',
TO_DATE('25-12-1985','DD-MM-YYYY'),
'0612220005',
'Hargeisa',
'yusuf@gmail.com');

INSERT INTO patients VALUES
(6,'Maryan Abdi','Female',
TO_DATE('03-09-2000','DD-MM-YYYY'),
'0612220006',
'Garowe',
'maryan@gmail.com');

INSERT INTO patients VALUES
(7,'Farhan Omar','Male',
TO_DATE('11-11-1994','DD-MM-YYYY'),
'0612220007',
'Bosaso',
'farhan@gmail.com');

INSERT INTO patients VALUES
(8,'Sahra Hassan','Female',
TO_DATE('05-02-1997','DD-MM-YYYY'),
'0612220008',
'Mogadishu',
'sahra@gmail.com');

INSERT INTO patients VALUES
(9,'Mustafa Ali','Male',
TO_DATE('14-08-1989','DD-MM-YYYY'),
'0612220009',
'Jowhar',
'mustafa@gmail.com');

INSERT INTO patients VALUES
(10,'Fadumo Noor','Female',
TO_DATE('30-04-1996','DD-MM-YYYY'),
'0612220010',
'Beledweyne',
'fadumo@gmail.com');


INSERT INTO patients VALUES
(patient_seq.NEXTVAL,'Abdisalam Mohamed','Male',
TO_DATE('30-04-1996','DD-MM-YYYY'),
'0612220011',
'Beledweyne',
'hareeri@gmail.com');

COMMIT;


select * from patients;

SELECT COUNT(*)
FROM patients;

-- SECTION 9 – DOCTOR_SCHEDULES

INSERT INTO doctor_schedules VALUES
(1,1,DATE '2026-06-01','08:00','12:00');

INSERT INTO doctor_schedules VALUES
(2,2,DATE '2026-06-01','09:00','13:00');

INSERT INTO doctor_schedules VALUES
(3,3,DATE '2026-06-02','08:00','12:00');

INSERT INTO doctor_schedules VALUES
(4,4,DATE '2026-06-02','09:00','13:00');

INSERT INTO doctor_schedules VALUES
(5,5,DATE '2026-06-03','08:00','12:00');

INSERT INTO doctor_schedules VALUES
(6,6,DATE '2026-06-03','09:00','13:00');

INSERT INTO doctor_schedules VALUES
(7,7,DATE '2026-06-04','08:00','12:00');

INSERT INTO doctor_schedules VALUES
(8,8,DATE '2026-06-04','09:00','13:00');

INSERT INTO doctor_schedules VALUES
(9,9,DATE '2026-06-05','08:00','12:00');

INSERT INTO doctor_schedules VALUES
(10,10,DATE '2026-06-05','09:00','13:00');

select * from doctor_schedules;

-- SECTION 10 – APPOINTMENTS

INSERT INTO appointments VALUES
(1,1,1,DATE '2026-06-01','Completed');

INSERT INTO appointments VALUES
(2,2,2,DATE '2026-06-01','Completed');

INSERT INTO appointments VALUES
(3,3,3,DATE '2026-06-02','Completed');

INSERT INTO appointments VALUES
(4,4,4,DATE '2026-06-02','Completed');

INSERT INTO appointments VALUES
(5,5,5,DATE '2026-06-03','Completed');

INSERT INTO appointments VALUES
(6,6,6,DATE '2026-06-03','Scheduled');

INSERT INTO appointments VALUES
(7,7,7,DATE '2026-06-04','Scheduled');

INSERT INTO appointments VALUES
(8,8,8,DATE '2026-06-04','Completed');

INSERT INTO appointments VALUES
(9,9,9,DATE '2026-06-05','Completed');

INSERT INTO appointments VALUES
(10,10,10,DATE '2026-06-05','Cancelled');

select * from appointments;

SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM patients;
SELECT COUNT(*) FROM doctor_schedules;
SELECT COUNT(*) FROM appointments;



----------------------------------PART 3 - DATA INSERTION Now we're inserting the remaining transaction tables.-----------------

-- SECTION 11 – MEDICAL_RECORDS

INSERT INTO medical_records VALUES
(1,1,1,1,'Hypertension',DATE '2026-06-01');

INSERT INTO medical_records VALUES
(2,2,2,2,'Migraine',DATE '2026-06-01');

INSERT INTO medical_records VALUES
(3,3,3,3,'Dental Infection',DATE '2026-06-02');

INSERT INTO medical_records VALUES
(4,4,4,4,'Seasonal Flu',DATE '2026-06-02');

INSERT INTO medical_records VALUES
(5,5,5,5,'Knee Pain',DATE '2026-06-03');

INSERT INTO medical_records VALUES
(6,8,8,8,'Allergic Reaction',DATE '2026-06-04');

INSERT INTO medical_records VALUES
(7,9,9,9,'Chest Pain',DATE '2026-06-05');

SELECT * FROM medical_records;

-- SECTION 12 – PRESCRIPTIONS


INSERT INTO prescriptions VALUES
(1,1,1,'500mg Twice Daily',7);

INSERT INTO prescriptions VALUES
(2,2,8,'10mg Once Daily',5);

INSERT INTO prescriptions VALUES
(3,3,3,'250mg Three Times Daily',10);

INSERT INTO prescriptions VALUES
(4,4,9,'1000mg Daily',5);

INSERT INTO prescriptions VALUES
(5,5,2,'400mg Twice Daily',14);

INSERT INTO prescriptions VALUES
(6,6,8,'10mg Daily',7);

INSERT INTO prescriptions VALUES
(7,7,4,'75mg Daily',30);

INSERT INTO prescriptions VALUES
(8,1,4,'75mg Daily',15);

INSERT INTO prescriptions VALUES
(9,2,1,'500mg Daily',3);

INSERT INTO prescriptions VALUES
(10,5,6,'20mg Daily',10);

select * from prescriptions;

-- SECTION 13 – BILLS

INSERT INTO bills VALUES
(1,1,1,100,DATE '2026-06-01','Paid');

INSERT INTO bills VALUES
(2,2,2,120,DATE '2026-06-01','Paid');

INSERT INTO bills VALUES
(3,3,3,150,DATE '2026-06-02','Partially Paid');

INSERT INTO bills VALUES
(4,4,4,80,DATE '2026-06-02','Paid');

INSERT INTO bills VALUES
(5,5,5,200,DATE '2026-06-03','Pending');

INSERT INTO bills VALUES
(6,6,6,110,DATE '2026-06-03','Pending');

INSERT INTO bills VALUES
(7,7,7,90,DATE '2026-06-04','Pending');

INSERT INTO bills VALUES
(8,8,8,170,DATE '2026-06-04','Paid');

INSERT INTO bills VALUES
(9,9,9,220,DATE '2026-06-05','Partially Paid');

INSERT INTO bills VALUES
(10,10,10,50,DATE '2026-06-05','Pending');

select * from bills;

-- SECTION 14 – PAYMENTS

INSERT INTO payments VALUES
(1,1,100,'Cash',DATE '2026-06-01');

INSERT INTO payments VALUES
(2,2,120,'Card',DATE '2026-06-01');

INSERT INTO payments VALUES
(3,3,75,'Cash',DATE '2026-06-02');

INSERT INTO payments VALUES
(4,4,80,'Card',DATE '2026-06-02');

INSERT INTO payments VALUES
(5,8,170,'Cash',DATE '2026-06-04');

INSERT INTO payments VALUES
(6,9,100,'Card',DATE '2026-06-05');

INSERT INTO payments VALUES
(7,9,20,'Cash',DATE '2026-06-05');

INSERT INTO payments VALUES
(8,1,0.50,'Cash',DATE '2026-06-01');

INSERT INTO payments VALUES
(9,3,10,'Cash',DATE '2026-06-02');

INSERT INTO payments VALUES
(10,5,50,'Cash',DATE '2026-06-03');

select * from payments;

-- SECTION 15 – ADMISSIONS

INSERT INTO admissions VALUES
(1,1,5,DATE '2026-06-01',DATE '2026-06-05');

INSERT INTO admissions VALUES
(2,2,8,DATE '2026-06-01',DATE '2026-06-04');

INSERT INTO admissions VALUES
(3,3,1,DATE '2026-06-02',NULL);

INSERT INTO admissions VALUES
(4,4,2,DATE '2026-06-02',NULL);

INSERT INTO admissions VALUES
(5,5,3,DATE '2026-06-03',DATE '2026-06-06');

INSERT INTO admissions VALUES
(6,6,4,DATE '2026-06-03',NULL);

INSERT INTO admissions VALUES
(7,7,6,DATE '2026-06-04',NULL);

INSERT INTO admissions VALUES
(8,8,7,DATE '2026-06-04',NULL);

INSERT INTO admissions VALUES
(9,9,9,DATE '2026-06-05',NULL);

INSERT INTO admissions VALUES
(10,10,10,DATE '2026-06-05',NULL);

select * from admissions;

SELECT COUNT(*) FROM medical_records;
SELECT COUNT(*) FROM prescriptions;
SELECT COUNT(*) FROM bills;
SELECT COUNT(*) FROM payments;
SELECT COUNT(*) FROM admissions;

COMMIT;

UPDATE appointments
SET status = 'Completed'
WHERE appointment_id IN (6,7,10);

INSERT INTO medical_records VALUES
(8,6,6,6,'Gastric Ulcer',DATE '2026-06-03');

INSERT INTO medical_records VALUES
(9,7,7,7,'Eye Infection',DATE '2026-06-04');

INSERT INTO medical_records VALUES
(10,10,10,10,'General Checkup',DATE '2026-06-05');

COMMIT;

SELECT COUNT(*)
FROM medical_records;



SELECT OBJECT_NAME
FROM USER_OBJECTS
WHERE OBJECT_TYPE = 'PROCEDURE'
AND OBJECT_NAME LIKE '%DOCTOR%';


select * from users;