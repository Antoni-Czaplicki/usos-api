import importlib
import re
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import pytest

import usos_api

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from release_notes import project_version, release_notes  # noqa: E402

PROJECT = '[project]\nname = "usos-api"\nversion = "0.6.0"\n'
CHANGELOG = """# Changelog

## 0.6.0 - 2027-01-31

- New

## 0.5.0 - 2026-11-19

- Old
"""


def test_notes_of_a_release():
    assert release_notes("0.6.0", PROJECT, CHANGELOG) == "- New"


@pytest.mark.parametrize(
    "tag, changelog, message",
    [
        ("0.6.1", CHANGELOG, "The tag is 0.6.1, but pyproject.toml has 0.6.0"),
        ("v0.6.0", CHANGELOG, "The tag is v0.6.0"),
        ("0.6.0", CHANGELOG.replace("0.6.0", "0.6.1"), "no section for 0.6.0"),
        ("0.6.0", CHANGELOG.replace("2027-01-31", "not released"), "has no date"),
    ],
)
def test_release_that_does_not_fit(tag, changelog, message):
    with pytest.raises(ValueError, match=re.escape(message)):
        release_notes(tag, PROJECT, changelog)


def test_version_stands_in_one_place():
    current = project_version((ROOT / "pyproject.toml").read_text())

    assert usos_api.__version__ == version("usos-api") == current
    assert f"\n## {current} " in (ROOT / "CHANGELOG.md").read_text()


def test_source_that_is_not_installed(monkeypatch):
    def missing(name):
        raise PackageNotFoundError(name)

    with monkeypatch.context() as patch:
        patch.setattr("importlib.metadata.version", missing)
        assert importlib.reload(usos_api).__version__ == "0+unknown"
    assert importlib.reload(usos_api).__version__ == version("usos-api")
