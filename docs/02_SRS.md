# Software Requirements Specification

## Introduction
Analyse course enrolment and result records to produce reliable pass-rate metrics.

## Overall description
Users: academic coordinators, analysts and evaluators. Assumptions: scores are out of 100 and 40 is the pass threshold. Constraints: Oracle SQL is the target dialect; Power BI Desktop is required for PBIX authoring; data is synthetic.

## Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR1 | Load course, enrolment and result files | High |
| FR2 | Detect duplicate keys | High |
| FR3 | Standardise statuses, dates and numbers | High |
| FR4 | Exclude withdrawals from pass-rate denominator | High |
| FR5 | Treat missing results as pending | High |
| FR6 | Preserve repeat attempts | High |
| FR7 | Calculate pass rates by course and term | High |
| FR8 | Show top and bottom five courses | High |
| FR9 | Export data-quality log | High |
| FR10 | Provide dashboard-ready views and measures | Medium |
| FR11 | Test keys, ranges and references | High |

## Non-functional requirements
| ID | Requirement | Measurement |
|---|---|---|
| NFR1 | Reproducible | Fixed random seed |
| NFR2 | Traceable | Each cleaning rule has row count |
| NFR3 | Integrity | No duplicate keys or orphan facts |
| NFR4 | KPI consistency | SQL/Python totals reconcile |
| NFR5 | Maintainable | Modular scripts and docs |
| NFR6 | Readable | Labelled charts |

## Data requirements
Course code and enrolment ID are unique. Results reference enrolment IDs. Score is null or 0–100. Status is ENROLLED or WITHDRAWN.

## Acceptance criteria
Withdrawals and pending results are not failures; repeat attempts remain distinct; course-term rates reconcile; top/bottom five use completed attempts; tests pass.
