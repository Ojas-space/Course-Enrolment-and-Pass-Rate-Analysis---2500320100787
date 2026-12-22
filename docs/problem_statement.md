# Problem Statement

Academic teams need reliable course outcome reporting across terms. Raw exports may contain duplicate enrolments, inconsistent statuses, withdrawals, repeat attempts and unpublished results. These cases can distort pass rates unless treated consistently. This project builds a reproducible Python, Oracle SQL and Power BI workflow.

## Objectives
1. Clean course, enrolment and result records with an auditable quality log.
2. Calculate course-wise and term-wise pass rates using a 40/100 threshold.
3. Report withdrawals, pending results and repeat attempts separately.
4. Identify the top and bottom five courses using completed-attempt pass rates.

## Business questions
1. How many attempts, passes, failures, withdrawals and pending results occur each term?
2. What is the pass rate for each course and term?
3. Which five courses have the highest and lowest overall pass rates?
4. How many withdrawals and pending results exist by course?
5. How do attempt-based outcomes compare with latest-attempt-per-student outcomes?

## KPI definitions
Completed attempt: ENROLLED with a valid score. Pass: score >= 40. Fail: score < 40. Pass rate: passes / completed attempts × 100. Withdrawals and missing results are excluded from the denominator. Repeat attempts remain separate. No completed attempts means a null rate.
