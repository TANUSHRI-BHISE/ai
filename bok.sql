SET SERVEROUTPUT ON;

DECLARE
  v_rollno borrower.roll_no%TYPE := &rollno;
  v_bookname borrower.name_of_book%TYPE := '&bookname';
  v_date borrower.date_of_issue%TYPE;
  v_days NUMBER;
  v_fine NUMBER := 0;
BEGIN
  
  SELECT date_of_issue INTO v_date
  FROM borrower
  WHERE roll_no = v_rollno
    AND UPPER(name_of_book) = UPPER(v_bookname);

 
  v_days := TRUNC(SYSDATE - v_date);

 
  IF v_days > 30 THEN
    v_fine := v_days * 50;
  ELSIF v_days > 15 THEN
    v_fine := v_days * 5;
  ELSE
    v_fine := 0;
  END IF;

  
  UPDATE borrower
  SET status = 'R'
  WHERE roll_no = v_rollno
    AND UPPER(name_of_book) = UPPER(v_bookname);


  IF v_fine > 0 THEN
    INSERT INTO fine VALUES (v_rollno, SYSDATE, v_fine);
    DBMS_OUTPUT.PUT_LINE('Fine recorded: Rs ' || v_fine);
  ELSE
    DBMS_OUTPUT.PUT_LINE('No fine. Book returned on time.');
  END IF;

EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE(' No record found for this Roll No or Book.');
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE(' Error: ' || SQLERRM);
END;
/