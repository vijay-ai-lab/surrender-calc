"""Acceptance tests for issue #15. Expected amounts are worked by hand from docs/requirements.md."""

import subprocess
import sys
from decimal import Decimal
from pathlib import Path

import pytest

from app_core.surrender import calculate, main, surrender_rate

SRC = Path(__file__).resolve().parents[1] / "src"


def test_ac15_1_command_prints_charge_and_value():
    result = subprocess.run(  # noqa: S603
        [sys.executable, "-m", "app_core.surrender", "1234.5", "3"],
        cwd=SRC,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    # 5% of 1234.50 is 61.725, which rounds to 61.73.
    assert result.stdout == "Surrender charge: 61.73\nSurrender value: 1172.77\n"


@pytest.mark.parametrize(
    ("year", "percent"), [(1, 7), (2, 6), (3, 5), (4, 4), (5, 3), (6, 2), (7, 1)]
)
def test_ac15_2_rate_for_years_1_to_7(year, percent):
    assert surrender_rate(year) == Decimal(percent) / 100
    assert calculate(Decimal("100"), year) == (percent, 100 - percent)


@pytest.mark.parametrize("year", [8, 9, 100])
def test_ac15_3_no_charge_from_year_8(year):
    assert calculate(Decimal("1234.56"), year) == (0, Decimal("1234.56"))


@pytest.mark.parametrize(
    ("account", "year", "charge", "value"),
    [
        ("0.50", 7, "0.01", "0.49"),  # exact charge 0.005
        ("2.50", 7, "0.03", "2.47"),  # exact charge 0.025
        # Exact charge ends in .005; more digits than the default decimal precision holds.
        ("1" + "0" * 30 + ".50", 7, "1" + "0" * 28 + ".01", "99" + "0" * 28 + ".49"),
    ],
)
def test_ac15_4_half_cent_rounds_up(account, year, charge, value):
    assert calculate(Decimal(account), year) == (Decimal(charge), Decimal(value))


@pytest.mark.parametrize("account", ["0", "0.00", "-0"])
@pytest.mark.parametrize("year", ["1", "8"])
def test_ac15_5_zero_account_value(account, year, capsys):
    assert main([account, year]) == 0
    assert capsys.readouterr().out == "Surrender charge: 0.00\nSurrender value: 0.00\n"


@pytest.mark.parametrize(
    ("argv", "message"),
    [
        ([], "account value is missing"),
        (["", "1"], "account value is missing"),
        (["1000"], "policy year is missing"),
        (["abc", "1"], "account value must be a number"),
        (["NaN", "1"], "account value must be a number"),
        (["1,000", "1"], "account value must be a number"),
        (["1000", "two"], "policy year must be a number"),
        (["-0.01", "1"], "account value must be zero or more"),
        (["1000", "0"], "policy year must be 1 or more"),
        (["1000", "-1"], "policy year must be 1 or more"),
        (["1000", "1.5"], "policy year must be a whole number"),
        (["10.001", "1"], "account value must have at most two decimal places"),
        (["1000", "1", "2"], "expected one account value and one policy year"),
    ],
)
def test_ac15_6_bad_input_names_input_and_rule(argv, message, capsys):
    assert main(argv) != 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert f"error: {message}" in captured.err
