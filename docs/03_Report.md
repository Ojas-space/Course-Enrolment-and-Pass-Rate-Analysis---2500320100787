# Final Project Report

## Abstract
A reproducible education analytics workflow using synthetic data, Python/Pandas, Oracle SQL and a Power BI reporting design.

## Problem
Duplicate enrolments, withdrawals, repeat attempts and missing results can distort pass-rate reporting.

## Data and cleaning
The seeded generator creates course, enrolment and result CSVs. Cleaning removes duplicate keys, standardises statuses, validates attempt numbers and scores, and writes a quality log and orphan quarantine.

## Design
Oracle dimensions are DimCourse, DimTerm and DimStudent. FactEnrolment stores one row per attempt. Pass threshold is 40/100.

## Implementation
Python generates, cleans and analyses data. Oracle scripts create tables, load staged records, expose KPI views and answer seven business questions. Power BI DAX and a three-page report specification are included.

## Results
Run the pipeline to create reports/term_summary.csv, course_term_pass_rate.csv, top_5_courses.csv and bottom_5_courses.csv. Insert numerical findings from those calculated files; no unexecuted KPI values are asserted here.

## Insights and recommendations
Interpret pass rate with completed-attempt counts. Review withdrawals and pending results separately. Compare attempt-based and latest-attempt views before making progression claims.

## Testing
Run the cleaner and pytest. Reconcile Oracle view totals with Python exports after loading the same cleaned data.

## Limitations
Synthetic data does not represent institutional performance. A native PBIX must be saved from Power BI Desktop. Oracle loading requires a staging/import step.

## Conclusion
The workflow documents transparent handling of withdrawals, missing results and repeat attempts.

## References
Pandas: https://pandas.pydata.org/docs/
Oracle: https://docs.oracle.com/en/database/
Power BI: https://learn.microsoft.com/power-bi/
