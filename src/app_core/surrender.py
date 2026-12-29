"""Surrender value calculator for a made-up product. Synthetic data only.

Run as: python3 -m app_core.surrender <account_value> <policy_year>
"""

from __future__ import annotations

import re
import sys
from decimal import ROUND_HALF_UP, Decimal, localcontext

USAGE = "usage: python3 -m app_core.surrender <account_value> <policy_year>"

CENT = Decimal("0.01")
RATES = {
    1: Decimal("0.07"),
    2: Decimal("0.06"),
    3: Decimal("0.05"),
    4: Decimal("0.04"),
    5: Decimal("0.03"),
    6: Decimal("0.02"),
    7: Decimal("0.01"),
}
RATE_AFTER_CHARGE_PERIOD = Decimal("0")

# Decimal() alone would also accept text such as "NaN", "Infinity" and "1_000".
NUMBER = re.compile(r"[+-]?([0-9]+\.?[0-9]*|\.[0-9]+)")


def surrender_rate(policy_year: int) -> Decimal:
    if policy_year < 1:
        raise ValueError("policy year must be 1 or more")
    return RATES.get(policy_year, RATE_AFTER_CHARGE_PERIOD)


def calculate(account_value: Decimal, policy_year: int) -> tuple[Decimal, Decimal]:
    """Return the surrender charge and the surrender value, both in cents precision."""
    if account_value < 0:
        raise ValueError("account value must be zero or more")
    if account_value.as_tuple().exponent < -2:
        raise ValueError("account value must have at most two decimal places")
    rate = surrender_rate(policy_year)
    with localcontext() as context:
        # Enough digits that only quantize rounds, however large the account value is.
        context.prec = len(account_value.as_tuple().digits) + 6
        amount = abs(account_value)  # turns "-0" into 0
        charge = (amount * rate).quantize(CENT, rounding=ROUND_HALF_UP)
        return charge, (amount - charge).quantize(CENT)


def parse_number(name: str, text: str) -> Decimal:
    text = text.strip()
    if not text:
        raise ValueError(f"{name} is missing; it is required")
    if not NUMBER.fullmatch(text):
        raise ValueError(f"{name} must be a number written with digits only, such as 1000")
    return Decimal(text)


def parse_policy_year(text: str) -> int:
    number = parse_number("policy year", text)
    year = int(number)
    if year != number:
        raise ValueError("policy year must be a whole number")
    return year


def main(argv: list[str]) -> int:
    if len(argv) > 2:
        print(f"error: expected one account value and one policy year\n{USAGE}", file=sys.stderr)
        return 2
    account_text, year_text = (*argv, "", "")[:2]
    try:
        account_value = parse_number("account value", account_text)
        charge, value = calculate(account_value, parse_policy_year(year_text))
    except ValueError as error:
        print(f"error: {error}\n{USAGE}", file=sys.stderr)
        return 2
    print(f"Surrender charge: {charge:.2f}")
    print(f"Surrender value: {value:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
