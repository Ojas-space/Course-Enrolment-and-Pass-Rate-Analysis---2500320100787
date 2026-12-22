# ER and Star Schema

Fact grain: one row per enrolment attempt.

    DIM_COURSE 1 ----- * FACT_ENROLMENT * ----- 1 DIM_TERM
                           *
                           |
                           1
                       DIM_STUDENT

FactEnrolment: enrolment_id (PK), student_key (FK), course_key (FK), term_key (FK), attempt_no, enrolment_status, enrolment_date, score and result_date.

DimCourse: course_key (PK), course_code (unique), course_name, department.
DimTerm: term_key (PK), term_code (unique), academic_year, term_number.
DimStudent: student_key (PK), student_id (unique).

Result attributes are left-joined into the fact by enrolment ID so attempts with pending results remain in the model.
