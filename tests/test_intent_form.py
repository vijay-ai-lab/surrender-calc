"""The intent form must use option names GitHub accepts."""

import re
from pathlib import Path

FORM = Path(__file__).resolve().parents[1] / ".github" / "ISSUE_TEMPLATE" / "intent.yml"


def test_ac11_1_no_option_named_none():
    text = FORM.read_text(encoding="utf-8")
    assert not re.search(r"(?im)^\s*-\s*[\"']?none[\"']?\s*$", text)
