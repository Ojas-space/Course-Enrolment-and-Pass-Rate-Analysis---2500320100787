# Data Quality Notes

The generator intentionally creates a duplicate enrolment ID and mixed-case/whitespace status labels. It also creates withdrawals and enrolled attempts without a published result.

Cleaning rules:
- Keep the first duplicate enrolment ID and log removed rows.
- Trim and uppercase statuses; normalise unknown values and log them.
- Replace invalid attempt numbers with 1 and log affected rows.
- Retain invalid dates as missing because dates are not required for pass-rate calculations.
- Convert scores outside 0–100 to missing; these become pending.
- Quarantine orphan result rows instead of silently discarding them.

Withdrawals and pending results are not failures. Repeat attempts remain separate in attempt-based reporting. Results are synthetic and illustrative only.
