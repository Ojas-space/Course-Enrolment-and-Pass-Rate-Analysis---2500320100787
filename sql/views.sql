CREATE OR REPLACE VIEW vw_course_term_pass_rate AS
SELECT c.course_code,c.course_name,t.term_code,COUNT(*) enrolment_attempts,
 SUM(CASE WHEN f.enrolment_status='WITHDRAWN' THEN 1 ELSE 0 END) withdrawals,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score IS NULL THEN 1 ELSE 0 END) pending_results,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score>=40 THEN 1 ELSE 0 END) passed_attempts,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score<40 THEN 1 ELSE 0 END) failed_attempts,
 ROUND(100*SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score>=40 THEN 1 ELSE 0 END)/
 NULLIF(SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score IS NOT NULL THEN 1 ELSE 0 END),0),2) pass_rate_pct
FROM fact_enrolment f JOIN dim_course c ON c.course_key=f.course_key JOIN dim_term t ON t.term_key=f.term_key
GROUP BY c.course_code,c.course_name,t.term_code;

CREATE OR REPLACE VIEW vw_overall_course_pass_rate AS
SELECT c.course_code,c.course_name,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score>=40 THEN 1 ELSE 0 END) passed_attempts,
 SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score IS NOT NULL THEN 1 ELSE 0 END) completed_attempts,
 ROUND(100*SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score>=40 THEN 1 ELSE 0 END)/
 NULLIF(SUM(CASE WHEN f.enrolment_status='ENROLLED' AND f.score IS NOT NULL THEN 1 ELSE 0 END),0),2) pass_rate_pct
FROM fact_enrolment f JOIN dim_course c ON c.course_key=f.course_key GROUP BY c.course_code,c.course_name;
