-- 1. Term outcome summary
SELECT t.term_code,COUNT(*) attempts,
 SUM(CASE WHEN f.enrolment_status='WITHDRAWN' THEN 1 ELSE 0 END) withdrawals,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score IS NULL THEN 1 ELSE 0 END) pending,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score>=40 THEN 1 ELSE 0 END) passes,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score<40 THEN 1 ELSE 0 END) fails
FROM fact_enrolment f JOIN dim_term t ON t.term_key=f.term_key GROUP BY t.term_code ORDER BY t.term_code;

-- 2. Pass rate by course and term
SELECT * FROM vw_course_term_pass_rate ORDER BY term_code,pass_rate_pct DESC;

-- 3. Top five overall courses
SELECT * FROM (SELECT * FROM vw_overall_course_pass_rate WHERE completed_attempts>0 ORDER BY pass_rate_pct DESC,course_code) WHERE ROWNUM<=5;

-- 4. Bottom five overall courses
SELECT * FROM (SELECT * FROM vw_overall_course_pass_rate WHERE completed_attempts>0 ORDER BY pass_rate_pct,course_code) WHERE ROWNUM<=5;

-- 5. Withdrawals and pending by course
SELECT c.course_code,c.course_name,COUNT(*) attempts,
 SUM(CASE WHEN f.enrolment_status='WITHDRAWN' THEN 1 ELSE 0 END) withdrawals,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score IS NULL THEN 1 ELSE 0 END) pending
FROM fact_enrolment f JOIN dim_course c ON c.course_key=f.course_key GROUP BY c.course_code,c.course_name;

-- 6. Repeat attempts by course
SELECT c.course_code,c.course_name,COUNT(*) attempts,SUM(CASE WHEN f.attempt_no>1 THEN 1 ELSE 0 END) repeat_attempts
FROM fact_enrolment f JOIN dim_course c ON c.course_key=f.course_key GROUP BY c.course_code,c.course_name;

-- 7. Latest attempt per student and course
WITH ranked AS (
 SELECT f.*,ROW_NUMBER() OVER(PARTITION BY student_key,course_key ORDER BY attempt_no DESC,enrolment_date DESC,enrolment_id DESC) rn
 FROM fact_enrolment f
)
SELECT c.course_code,c.course_name,
 SUM(CASE WHEN x.enrolment_status='ENROLLED' AND x.score>=40 THEN 1 ELSE 0 END) passes,
 SUM(CASE WHEN x.enrolment_status='ENROLLED' AND x.score IS NOT NULL THEN 1 ELSE 0 END) completed
FROM ranked x JOIN dim_course c ON c.course_key=x.course_key WHERE x.rn=1 GROUP BY c.course_code,c.course_name;
