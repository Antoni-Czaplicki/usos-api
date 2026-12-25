import subprocess
import sys
from pathlib import Path

import pytest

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


def test_lists_in_arguments_are_found():
    for text in ("List of programme IDs.", "Pipe-separated list of course IDs."):
        argument = {"type": None, "default": None, "text": text}
        assert reference.stated_argument_type(argument) == "list"


def test_unknown_methods_are_found():
    methods = reference.load()
    del methods["services/terms/term"]
    assert "services/terms/term is not in the reference" in "\n".join(
        reference.check_calls(methods)
    )


def model_problems(method, field, text):
    """Change the description of a field and look what the check says."""
    methods = reference.load()
    methods[f"services/{method}"]["fields"].setdefault(field, {})["text"] = text
    return "\n".join(reference.check_models(methods, {})[0])


def test_changed_types_are_found():
    found = model_problems("courses/course", "name", "string, name of the course")
    assert "Course.name is {'LangDict'}, should be str" in found


def test_new_fields_are_found():
    found = model_problems("courses/course", "colour", "a string")
    assert "Course: the field colour is missing" in found


def test_types_that_are_confirmed_now_are_found():
    found = model_problems("users/user", "first_name", "a string")
    assert "User.first_name: the type is confirmed, remove Unconfirmed" in found


def test_wrong_argument_types_are_found():
    found = problems(
        "services/terms/term",
        lambda m: m["arguments"]["term_id"].update(text="Pipe-separated list of IDs"),
    )
    assert "term_service.get_term: term_id should be list" in found


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        ("a LangDict object with the name", "LangDict"),
        ("list of IDs", "list"),
        ("BETA boolean, true if it is so", "bool"),
        ("True if student passes", "bool"),
        ('datetime string ("yyyy-mm-dd hh:mm:ss" format)', "datetime"),
        ("a Date string, the first day", "date"),
        ("ID of a course", "str"),
        ("user's homepage URL (or null if none)", "str"),
        ("integer (0, 1 or 2), or null", "int"),
        ("number of exam session", None),
        ("comment of the lecturer", None),
    ],
)
def test_wordings_of_types(text, kind):
    assert reference.stated_type(text) == kind
