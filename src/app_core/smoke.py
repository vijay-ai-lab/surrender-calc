"""Post-deploy smoke check: run after installing the built wheel in a clean environment."""

from __future__ import annotations

import sys

from app_core import simple_interest


def main() -> int:
    if simple_interest(1000.0, 0.05, 2) != 100.0:
        print("SMOKE FAIL: known example is wrong")
        return 1
    print("SMOKE OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
