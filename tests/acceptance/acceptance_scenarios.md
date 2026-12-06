# Acceptance Scenarios

The executable version of these scenarios is `features/booking.feature`,
run automatically by `pytest` through `pytest-bdd`.

| # | Scenario | Rule | Type |
|---|----------|------|------|
| 1 | Adult customer books 2 of 20 seats → 18 remain | 4 | Success |
| 2 | Customer books the last 5 seats → sold out | 3, 4, 5 | Success |
| 3 | Customer aged exactly 13 can book | 1 (boundary) | Success |
| 4 | 12-year-old is rejected, seats unchanged | 1 | Failure |
| 5 | 0 or -3 tickets are rejected (outline, 2 examples) | 2 | Failure |
| 6 | 5 tickets with 3 seats left are rejected | 3 | Failure |
| 7 | Sold-out movie rejects a booking | 5 | Failure |
