CREATE TABLE payment_audit
(
    audit_id        NUMBER PRIMARY KEY,
    payment_id      NUMBER NOT NULL,
    bill_id         NUMBER NOT NULL,
    amount_paid     NUMBER(10,2) NOT NULL,
    audit_date      DATE DEFAULT SYSDATE,
    action_type     VARCHAR2(20) NOT NULL
);

CREATE SEQUENCE audit_seq
START WITH 1
INCREMENT BY 1;


DESC payment_audit;