import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import reference  # noqa: E402


def problems(name, change):
    """Change the saved reference of a method and look what the check says."""
    methods = reference.load()
    change(methods[name])
    return "\n".join(reference.check_calls(methods))


def test_library_agrees_with_the_reference():
    result = subprocess.run(
        [sys.executable, ROOT / "scripts" / "reference.py", "check"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_missing_and_unknown_arguments_are_found():
    def rename(method):
        method["arguments"]["ids"] = method["arguments"].pop("term_ids")

    found = problems("services/terms/terms", rename)
    assert "services/terms/terms has no argument term_ids" in found
    assert "services/terms/terms needs the argument ids" in found


def test_changed_scopes_are_found():
    found = problems("services/grades/terms2", lambda m: m["scopes"].append("new"))
    assert "grade_service.get_grades_by_terms: the docstring needs" in found


def test_unknown_methods_are_found():
    methods = reference.load()
    del methods["services/terms/term"]
    assert "services/terms/term is not in the reference" in "\n".join(
        reference.check_calls(methods)
    )
