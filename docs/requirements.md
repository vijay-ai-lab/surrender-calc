# Requirements

- REQ-001: The system shall accept one account value and one policy year as the inputs for a single case.
- REQ-002: The system shall use a surrender charge rate of 7%, 6%, 5%, 4%, 3%, 2% and 1% for policy years 1, 2, 3, 4, 5, 6 and 7 respectively.
- REQ-003: The system shall use a surrender charge rate of 0% for policy year 8 and every later policy year.
- REQ-004: The system shall calculate the surrender charge as the account value multiplied by the surrender charge rate, rounded half-up to the cent.
- REQ-005: The system shall calculate the surrender value as the account value minus the rounded surrender charge.
- REQ-006: The system shall return both the surrender charge and the surrender value for a valid case.
- REQ-007: The system shall return a surrender value that matches the known answer to the cent for every case in the known answers.
- REQ-008: The system shall reject an account value below zero with a clear message.
- REQ-009: The system shall accept an account value of zero.
- REQ-010: The system shall reject a policy year below 1 with a clear message.
- REQ-011: The system shall reject a policy year that is not a whole number with a clear message.
- REQ-012: The system shall reject an account value with more than two decimal places with a clear message.
- REQ-013: The system shall name the rejected input and the rule it broke in every clear message.
- REQ-014: The system shall reject a missing account value or policy year with a clear message.
- REQ-015: The system shall reject a non-numeric account value or policy year with a clear message.
- REQ-016: The system shall provide a command-line interface as its only user interface.
