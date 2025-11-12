SET SERVEROUTPUT ON;

DECLARE
  v_roll  N_RollCall.roll_no%TYPE;
  v_name  N_RollCall.name%TYPE;

  -- Parameterized Cursor (takes roll number as parameter)
  CURSOR c1(rno NUMBER) IS
    SELECT roll_no, name FROM N_RollCall WHERE roll_no = rno;

  v_exists NUMBER;
BEGIN
  -- Loop through all roll numbers in the new table
  FOR r IN (SELECT roll_no FROM N_RollCall) LOOP
    OPEN c1(r.roll_no);
    FETCH c1 INTO v_roll, v_name;

    -- Check if roll_no already exists in old table
    SELECT COUNT(*) INTO v_exists
    FROM O_RollCall
    WHERE roll_no = v_roll;

    IF v_exists = 0 THEN
      INSERT INTO O_RollCall VALUES (v_roll, v_name);
      DBMS_OUTPUT.PUT_LINE('Inserted Roll No ' || v_roll || ' - ' || v_name);
    ELSE
      DBMS_OUTPUT.PUT_LINE('Skipped (Already Exists): ' || v_roll || ' - ' || v_name);
    END IF;

    CLOSE c1;
  END LOOP;

  DBMS_OUTPUT.PUT_LINE(' Merge Complete.');
EXCEPTION
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE(' Error: ' || SQLERRM);
END;
/
