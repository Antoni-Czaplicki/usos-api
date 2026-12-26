"""Print the notes of a release, after checking that everything agrees on its version.

    uv run scripts/release_notes.py 0.6.0

The version stands in pyproject.toml only. The tag has the same text, without a "v", and CHANGELOG.md has a section for
it with the date: ``## 0.6.0 - 2027-01-31``.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def project_version(project: str) -> str:
    """Read the version from the text of pyproject.toml."""
    found = re.search(r'^version = "(.+)"$', project, re.MULTILINE)
    if not found:
        raise ValueError("pyproject.toml has no version")
    return found[1]


def release_notes(tag: str, project: str, changelog: str) -> str:
    """Find the section of a version in the changelog, or raise an error that says what does not fit."""
    version = project_version(project)
    if tag != version:
        raise ValueError(f"The tag is {tag}, but pyproject.toml has {version}")
    heading = re.search(rf"^## {re.escape(version)}\b(.*)$", changelog, re.MULTILINE)
    if not heading:
        raise ValueError(f"CHANGELOG.md has no section for {version}")
    if not re.fullmatch(r" - \d{4}-\d\d-\d\d", heading[1]):
        raise ValueError(f"The section for {version} in CHANGELOG.md has no date")
    notes = re.split(r"^## ", changelog[heading.end() :], flags=re.MULTILINE)[0]
    return notes.strip()


def main() -> int:
    try:
        notes = release_notes(
            sys.argv[1],
            (ROOT / "pyproject.toml").read_text(encoding="utf-8"),
            (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"),
        )
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    print(notes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
