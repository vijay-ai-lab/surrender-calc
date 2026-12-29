# Intent

Source: issue #6, written and approved by a person.

## Title
[Intent] Surrender value calculator

## Requirements covered
Non

## Problem or goal
Working out a surrender value by hand is slow and easy to get wrong. I want a small calculator that takes the account value and policy year and returns the surrender charge and surrender value. It is for a person checking a single case. This is a learning project using a made-up product.

## Acceptance criteria
 
- Given any case in my known answers, when the calculator runs, then the surrender value matches to the cent.
- Given a policy year in the charge period, when the calculator runs, then the charge for that year is deducted.
- Given a policy year after the charge period, when the calculator runs, then no charge is deducted.
- Given a negative account value or a policy year below 1, when the calculator runs, then it rejects the input with a clear message.

## 5. Data touched: choose Synthetic only
## 6. Risk tier: choose Low (this step only adds a document)

## 7. Out of scope
Market value adjustment, free withdrawals, minimum guaranteed values, taxes, real products, real customer data and any user interface beyond the command line.
