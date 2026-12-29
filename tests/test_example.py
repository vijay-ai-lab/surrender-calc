import pytest

from app_core import simple_interest, smoke


@pytest.mark.parametrize("args", [(-1, 0.1, 1), (1, -0.1, 1), (1, 0.1, -1)])
def test_negative_input_is_rejected(args):
    with pytest.raises(ValueError):
        simple_interest(*args)


def test_smoke_passes(capsys):
    assert smoke.main() == 0
    assert "SMOKE OK" in capsys.readouterr().out


def test_smoke_fails_when_answer_is_wrong(monkeypatch, capsys):
    monkeypatch.setattr(smoke, "simple_interest", lambda *args: 0.0)
    assert smoke.main() == 1
    assert "SMOKE FAIL" in capsys.readouterr().out
