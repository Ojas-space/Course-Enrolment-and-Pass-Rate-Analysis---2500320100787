DECLARE
 v_bad_status NUMBER;
 v_bad_score NUMBER;
 v_orphans NUMBER;
BEGIN
 SELECT COUNT(*) INTO v_bad_status FROM fact_enrolment
 WHERE enrolment_status NOT IN ('ENROLLED','WITHDRAWN');
 SELECT COUNT(*) INTO v_bad_score FROM fact_enrolment
 WHERE score IS NOT NULL AND (score<0 OR score>100);
 SELECT COUNT(*) INTO v_orphans FROM fact_enrolment f
 LEFT JOIN dim_course c ON c.course_key=f.course_key
 LEFT JOIN dim_term t ON t.term_key=f.term_key
 LEFT JOIN dim_student s ON s.student_key=f.student_key
 WHERE c.course_key IS NULL OR t.term_key IS NULL OR s.student_key IS NULL;
 IF v_bad_status+v_bad_score+v_orphans>0 THEN
  RAISE_APPLICATION_ERROR(-20001,'Validation failed: status='||v_bad_status||
   ', score='||v_bad_score||', orphan='||v_orphans);
 END IF;
 DBMS_OUTPUT.PUT_LINE('Data validation passed.');
END;
/
