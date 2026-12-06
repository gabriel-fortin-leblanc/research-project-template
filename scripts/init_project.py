#!/usr/bin/env python3
"""Turn a fresh copy of the template into a named project.

Run it once, from the root of a repository created with GitHub's
"Use this template" button::

    python3 scripts/init_project.py my_package "My project title"

It renames ``src/projectname/`` to ``src/my_package/``, replaces the
placeholders ``projectname`` and ``PROJECT TITLE`` in every tracked
text file, removes the "Starting a project" section of the README,
and deletes itself. Review the result with ``git diff`` and commit.
"""

import keyword
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "projectname"
TITLE = "PROJECT TITLE"
TEMPLATE_BLOCK = re.compile(
    r"<!-- template:start -->.*?<!-- template:end -->\n\n?",
    re.DOTALL,
)


def tracked_files():
    """Paths of the text files under version control."""
    listed = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True,
        text=True, check=True,
    ).stdout.splitlines()
    paths = []
    for name in listed:
        path = ROOT / name
        if not path.is_file():
            continue
        try:
            path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        paths.append(path)
    return paths


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    package, title = sys.argv[1], sys.argv[2]
    if not re.fullmatch(r"[a-z_][a-z0-9_]*", package) \
            or keyword.iskeyword(package):
        sys.exit(
            f"{package!r} is not a valid package name: use "
            "lowercase letters, digits and underscores."
        )
    source = ROOT / "src" / PACKAGE
    if not source.is_dir():
        sys.exit("The project has already been initialized.")

    this = Path(__file__).resolve()
    for path in tracked_files():
        if path.resolve() == this:
            continue
        text = path.read_text(encoding="utf-8")
        new = text.replace(TITLE, title).replace(PACKAGE, package)
        if path.name == "README.md":
            new = TEMPLATE_BLOCK.sub("", new)
        if new != text:
            path.write_text(new, encoding="utf-8")
            print(f"updated {path.relative_to(ROOT)}")

    subprocess.run(
        ["git", "mv", str(source), str(ROOT / "src" / package)],
        cwd=ROOT, check=True,
    )
    print(f"renamed src/{PACKAGE} to src/{package}")
    subprocess.run(["git", "rm", "-q", str(this)], cwd=ROOT,
                   check=True)
    print("removed scripts/init_project.py")
    print("Done. Review with `git diff`, fill in the TODOs of "
          "CLAUDE.md, then commit.")


if __name__ == "__main__":
    main()
