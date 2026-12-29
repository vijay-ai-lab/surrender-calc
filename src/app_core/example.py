"""Placeholder calculation so that a new project passes every gate. Replace it with real work."""


def simple_interest(amount: float, rate: float, years: int) -> float:
    if amount < 0 or rate < 0 or years < 0:
        raise ValueError("amount, rate and years must not be negative")
    return amount * rate * years
