# Data Dictionary

## courses.csv
| Column | Type | Description | Rule |
|---|---|---|---|
| course_code | VARCHAR2(12) | Course key | Unique |
| course_name | VARCHAR2(100) | Course title | Required |
| department | VARCHAR2(60) | Department | Required |

## enrolments.csv
| Column | Type | Description | Rule |
|---|---|---|---|
| enrolment_id | VARCHAR2(20) | Attempt key | Unique |
| student_id | VARCHAR2(20) | Pseudonymous learner | Required |
| course_code | VARCHAR2(12) | Course reference | FK |
| term | VARCHAR2(12) | Academic term | YYYY-Tn |
| attempt_no | NUMBER(2) | Attempt sequence | >= 1 |
| enrolment_status | VARCHAR2(20) | State | ENROLLED/WITHDRAWN |
| enrolment_date | DATE | Enrolment date | ISO date |

## results.csv
| Column | Type | Description | Rule |
|---|---|---|---|
| result_id | VARCHAR2(20) | Result key | Unique |
| enrolment_id | VARCHAR2(20) | Attempt reference | FK |
| score | NUMBER(5,2) | Final score | 0–100 or blank |
| result_date | DATE | Publication date | ISO date or blank |

All identifiers are synthetic.
