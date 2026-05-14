#!/usr/bin/env python3
"""Phase 1 smoke check: verifies Python runtime and editable install."""

from __future__ import annotations

import sys


def main() -> int:
    major, minor = sys.version_info[:2]
    if major != 3 or minor < 11:
        print(
            "Expected Python >= 3.11; got "
            f"{sys.version.split()[0]}. ",
            "(See .python-version and README.)",
            file=sys.stderr,
        )
        return 2

    try:
        import tayuya
    except ImportError:
        print(
            "Cannot import tayuya.",
            file=sys.stderr,
        )
        print(
            'Run from repo root: python -m pip install -e "."',
            file=sys.stderr,
        )
        return 1

    print("ok", tayuya.__version__)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
