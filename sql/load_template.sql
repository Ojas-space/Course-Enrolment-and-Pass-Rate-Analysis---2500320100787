-- Import clean CSVs into staging tables with SQL*Loader or an approved ETL tool.
CREATE TABLE stg_courses(course_code VARCHAR2(12),course_name VARCHAR2(100),department VARCHAR2(60));
CREATE TABLE stg_enrolments(enrolment_id VARCHAR2(20),student_id VARCHAR2(20),course_code VARCHAR2(12),term VARCHAR2(12),attempt_no NUMBER,enrolment_status VARCHAR2(20),enrolment_date DATE);
CREATE TABLE stg_results(result_id VARCHAR2(20),enrolment_id VARCHAR2(20),score NUMBER(5,2),result_date DATE);

MERGE INTO dim_course d USING stg_courses s ON(d.course_code=s.course_code)
WHEN MATCHED THEN UPDATE SET d.course_name=s.course_name,d.department=s.department
WHEN NOT MATCHED THEN INSERT(course_code,course_name,department) VALUES(s.course_code,s.course_name,s.department);
MERGE INTO dim_student d USING(SELECT DISTINCT student_id FROM stg_enrolments) s ON(d.student_id=s.student_id)
WHEN NOT MATCHED THEN INSERT(student_id) VALUES(s.student_id);
MERGE INTO dim_term d USING(SELECT DISTINCT term term_code,TO_NUMBER(SUBSTR(term,1,4)) academic_year,TO_NUMBER(SUBSTR(term,-1)) term_number FROM stg_enrolments) s
ON(d.term_code=s.term_code)
WHEN NOT MATCHED THEN INSERT(term_code,academic_year,term_number) VALUES(s.term_code,s.academic_year,s.term_number);
MERGE INTO fact_enrolment f USING(
 SELECT e.enrolment_id,st.student_key,c.course_key,t.term_key,e.attempt_no,e.enrolment_status,e.enrolment_date,r.score,r.result_date
 FROM stg_enrolments e JOIN dim_student st ON st.student_id=e.student_id JOIN dim_course c ON c.course_code=e.course_code
 JOIN dim_term t ON t.term_code=e.term LEFT JOIN stg_results r ON r.enrolment_id=e.enrolment_id
) s ON(f.enrolment_id=s.enrolment_id)
WHEN MATCHED THEN UPDATE SET f.score=s.score,f.result_date=s.result_date,f.enrolment_status=s.enrolment_status
WHEN NOT MATCHED THEN INSERT(enrolment_id,student_key,course_key,term_key,attempt_no,enrolment_status,enrolment_date,score,result_date)
VALUES(s.enrolment_id,s.student_key,s.course_key,s.term_key,s.attempt_no,s.enrolment_status,s.enrolment_date,s.score,s.result_date);
