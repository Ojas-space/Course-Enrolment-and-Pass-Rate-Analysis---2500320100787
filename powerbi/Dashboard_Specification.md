# Power BI Dashboard Specification

## Model
FactEnrolment contains one row per attempt. Dimensions are DimCourse, DimTerm and DimStudent. Create one-to-many, single-direction relationships from each dimension to the fact. Keep missing scores blank. Create and mark a calendar table if daily date analysis is needed.

## Page 1 — Enrolment Overview
Question: What is the overall outcome position?
Visuals: KPI cards for Total Attempts, Completed Attempts, Pass Rate and Withdrawals; line chart for pass rate by term; stacked columns for pass/fail/pending/withdrawn counts.
Slicers: year, term, department. Drill-through: course detail.

## Page 2 — Course Performance
Question: Which courses perform strongly or need attention?
Visuals: pass-rate bar chart by course; course-by-term matrix; top five and bottom five course tables.
Slicers: department, course and term. Drill-through: selected course.

## Page 3 — Withdrawals and Repeat Attempts
Question: Where are withdrawals, pending results and repeats concentrated?
Visuals: withdrawals and pending by term; repeat attempts by course; cards for withdrawal rate, pending results and repeat attempts.
Slicers: term, department and course. Drill-through: course-term detail.

## Build
Import cleaned CSVs in Power BI Desktop. Set key/status columns to Text, attempt to Whole Number, score to Decimal and dates to Date. Left join results to enrolments on enrolment_id to preserve pending attempts. Create distinct dimensions and one-to-many single-direction relationships. Add measures from DAX_Measures.md, then save as Course_Enrolment_Analysis.pbix.

A native PBIX must be authored in Power BI Desktop; this repository supplies the model, measures and build specification.
