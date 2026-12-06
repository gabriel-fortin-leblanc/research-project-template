#!/usr/bin/env python3
"""Check the two line limits PEP 8 asks for, not just the first.

flake8 applies a single limit to every line, so it will happily pass
a 79-column docstring that PEP 8 rejects: the standard asks for 79
columns of code but only 72 for comments and docstrings. This script
runs the prose limit as a separate pass over the token stream, which
is the only way to tell a comment or a string from code.

Usage::

    python scripts/check_style.py            # the whole project
    python scripts/check_style.py src/projectname/core.py
"""

import io
import sys
import tokenize
from pathlib import Path

CODE_LIMIT = 79
PROSE_LIMIT = 72

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ("src", "scripts", "tests")


def prose_violations(path):
    """Lines of comment or docstring longer than the prose limit.

    Parameters
    ----------
    path : pathlib.Path
        File to read.

    Returns
    -------
    list
        One ``(line number, length, text)`` per offending line.
    """
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines()
    flagged = set()

    readline = io.StringIO(source).readline
    for token in tokenize.generate_tokens(readline):
        if token.type == tokenize.COMMENT:
            flagged.add(token.start[0])
        elif token.type == tokenize.STRING and (
            token.string.startswith('"""')
            or token.string.startswith("'''")
        ):
            flagged.update(
                range(token.start[0], token.end[0] + 1)
            )

    return [
        (number, len(lines[number - 1]), lines[number - 1])
        for number in sorted(flagged)
        if len(lines[number - 1]) > PROSE_LIMIT
    ]


def code_violations(path):
    """Lines longer than the code limit, of any kind."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return [
        (number, len(line), line)
        for number, line in enumerate(lines, start=1)
        if len(line) > CODE_LIMIT
    ]


def main():
    targets = sys.argv[1:] or [str(ROOT / name) for name in DEFAULT]
    paths = []
    for target in targets:
        path = Path(target)
        paths.extend(
            sorted(path.rglob("*.py")) if path.is_dir() else [path]
        )

    failures = 0
    for path in paths:
        for kind, found in (
            ("code >79", code_violations(path)),
            ("prose >72", prose_violations(path)),
        ):
            for number, length, line in found:
                failures += 1
                print(
                    f"{path.relative_to(ROOT)}:{number}: "
                    f"{kind} ({length}) {line.strip()[:60]}"
                )

    print(
        f"{len(paths)} files checked, {failures} violations."
    )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
