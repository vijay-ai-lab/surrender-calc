"""Known answers supplied by a person. Agents may not change this file or the data."""

import csv
from pathlib import Path

import pytest

from app_core import simple_interest

ORACLE = Path(__file__).parent / "oracles" / "known_answers.csv"


def _load():
    with ORACLE.open(newline="") as handle:
        return list(csv.DictReader(handle))


@pytest.mark.parametrize("row", _load(), ids=lambda r: r["case_id"])
def test_matches_known_answer(row):
    actual = simple_interest(float(row["amount"]), float(row["rate"]), int(row["years"]))
    assert actual == pytest.approx(float(row["expected"]), abs=1e-9)
