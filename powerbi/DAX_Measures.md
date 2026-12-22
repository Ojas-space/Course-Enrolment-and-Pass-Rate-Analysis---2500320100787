# DAX Measures

Assumed model: FactEnrolment has many-to-one relationships to DimCourse, DimTerm and DimStudent. Use single-direction filtering from dimensions to fact.

Total Attempts = COUNTROWS(FactEnrolment)

Withdrawals = CALCULATE([Total Attempts], FactEnrolment[EnrolmentStatus] = "WITHDRAWN")

Pending Results = CALCULATE([Total Attempts], FactEnrolment[EnrolmentStatus] = "ENROLLED", ISBLANK(FactEnrolment[Score]))

Completed Attempts = CALCULATE([Total Attempts], FactEnrolment[EnrolmentStatus] = "ENROLLED", NOT ISBLANK(FactEnrolment[Score]))

Passed Attempts = CALCULATE([Total Attempts], FactEnrolment[EnrolmentStatus] = "ENROLLED", FactEnrolment[Score] >= 40)

Failed Attempts = CALCULATE([Total Attempts], FactEnrolment[EnrolmentStatus] = "ENROLLED", NOT ISBLANK(FactEnrolment[Score]), FactEnrolment[Score] < 40)

Pass Rate % = DIVIDE([Passed Attempts], [Completed Attempts], 0)

Withdrawal Rate % = DIVIDE([Withdrawals], [Total Attempts], 0)

Repeat Attempts = CALCULATE([Total Attempts], FactEnrolment[AttemptNo] > 1)

Format rate measures as percentages. Withdrawals and blank scores are excluded from the pass-rate denominator.
