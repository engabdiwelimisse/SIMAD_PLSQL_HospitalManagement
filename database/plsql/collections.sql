-- COLLECTIONS
-- Collections are one of the most advanced PL/SQL topics.
-- Think of them as:
-- Variable → Stores One Value
-- Collection → Stores Many Values



-- Collection 1: Associative Array

-- What is an Associative Array?

-- Think of it like a dictionary:

-- Key       Value
-- ---------------------
-- 1         Ahmed Ali
-- 2         Fatima Hassan
-- 3         Omar Mohamed

-- Instead of:

-- v_name1 := 'Ahmed';
-- v_name2 := 'Fatima';
-- v_name3 := 'Omar';

-- we store them inside one collection.

-- Hospital Scenario

-- Store:

-- Doctor ID → Doctor Name

-- Example:

-- 1 → Ahmed Ali
-- 2 → Fatima Hassan
-- 3 → Omar Mohamed


/*
--------------------------------------------------------
Collection Type : Associative Array

Purpose:
Store doctor names in memory.

Methods Used:
COUNT
EXISTS
FIRST
NEXT
DELETE

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    TYPE doctor_arr IS TABLE OF VARCHAR2(100)
    INDEX BY PLS_INTEGER;

    v_doctors doctor_arr;

    v_index PLS_INTEGER;

BEGIN

    ----------------------------------------------------
    -- Add Elements
    ----------------------------------------------------

    v_doctors(1) := 'Ahmed Ali';
    v_doctors(2) := 'Fatima Hassan';
    v_doctors(3) := 'Omar Mohamed';
    v_doctors(4) := 'Hodan Nur';

    ----------------------------------------------------
    -- COUNT
    ----------------------------------------------------

    DBMS_OUTPUT.PUT_LINE
    (
        'Total Doctors = '
        || v_doctors.COUNT
    );

    ----------------------------------------------------
    -- EXISTS
    ----------------------------------------------------

    IF v_doctors.EXISTS(2) THEN

        DBMS_OUTPUT.PUT_LINE
        (
            'Doctor Found: '
            || v_doctors(2)
        );

    END IF;

    ----------------------------------------------------
    -- FIRST / NEXT
    ----------------------------------------------------

    v_index := v_doctors.FIRST;

    WHILE v_index IS NOT NULL
    LOOP

        DBMS_OUTPUT.PUT_LINE
        (
            'Doctor: '
            || v_doctors(v_index)
        );

        v_index := v_doctors.NEXT(v_index);

    END LOOP;

    ----------------------------------------------------
    -- DELETE
    ----------------------------------------------------

    v_doctors.DELETE(3);

    DBMS_OUTPUT.PUT_LINE
    (
        'After Delete Count = '
        || v_doctors.COUNT
    );

END;
/

-- _____________________________________________________________________________________________________________________________________________________


-- Collection 2: Nested Table


-- What is a Nested Table?

-- Unlike an Associative Array:

-- 1 → Ahmed
-- 2 → Fatima
-- 3 → Omar

-- a Nested Table behaves more like a dynamic list:

-- Paracetamol
-- Amoxicillin
-- Ibuprofen
-- Vitamin C

-- No custom keys needed.

-- Hospital Scenario

-- Store medicine names in memory.

-- Example:

-- Paracetamol
-- Amoxicillin
-- Ibuprofen
-- Vitamin C



/*
--------------------------------------------------------
Collection Type : Nested Table

Purpose:
Store medicine names in memory.

Methods Used:
EXTEND
COUNT
FIRST
NEXT
DELETE

Author:
Hospital Management System Team
--------------------------------------------------------
*/

DECLARE

    TYPE medicine_tab IS TABLE OF VARCHAR2(100);

    v_medicines medicine_tab := medicine_tab();

    v_index NUMBER;

BEGIN

    ----------------------------------------------------
    -- EXTEND + ADD ELEMENTS
    ----------------------------------------------------

    v_medicines.EXTEND;
    v_medicines(1) := 'Paracetamol';

    v_medicines.EXTEND;
    v_medicines(2) := 'Amoxicillin';

    v_medicines.EXTEND;
    v_medicines(3) := 'Ibuprofen';

    v_medicines.EXTEND;
    v_medicines(4) := 'Vitamin C';

    ----------------------------------------------------
    -- COUNT
    ----------------------------------------------------

    DBMS_OUTPUT.PUT_LINE
    (
        'Total Medicines = '
        || v_medicines.COUNT
    );

    ----------------------------------------------------
    -- FIRST / NEXT
    ----------------------------------------------------

    v_index := v_medicines.FIRST;

    WHILE v_index IS NOT NULL
    LOOP

        DBMS_OUTPUT.PUT_LINE
        (
            'Medicine: '
            || v_medicines(v_index)
        );

        v_index := v_medicines.NEXT(v_index);

    END LOOP;

    ----------------------------------------------------
    -- DELETE
    ----------------------------------------------------

    v_medicines.DELETE(2);

    DBMS_OUTPUT.PUT_LINE
    (
        'After Delete Count = '
        || v_medicines.COUNT
    );

END;
/


-- Collection Methods Summary


-- | Method | Associative Array | Nested Table |
-- | ------ | ----------------- | ------------ |
-- | COUNT  | ✅                 | ✅            |
-- | EXISTS | ✅                 | Optional     |
-- | FIRST  | ✅                 | ✅            |
-- | NEXT   | ✅                 | ✅            |
-- | DELETE | ✅                 | ✅            |
-- | EXTEND | ❌                 | ✅            |



-- _____________________________________________________________________________________________________________________________________________________


