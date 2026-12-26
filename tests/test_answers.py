"""Read answers that do not come from the models themselves.

The first part builds an answer for every object from the saved reference: complete, with
null in place of each field, and without each field. The second part reads real public
answers. They are about courses, rooms, faculties and grades, never about people.
"""

import copy
import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any, get_args, get_origin

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

import reference  # noqa: E402

from usos_api.models import GradeType  # noqa: E402

METHODS = reference.load()
MODELS = reference.find_models()
OBJECTS = [
    (name, described_by)
    for name, model in MODELS.items()
    for described_by in model.described_by
    if reference.described_fields(METHODS, f"services/{described_by}")[0]
]
OBSERVED = json.loads((reference.ROOT / "reference" / "observed.json").read_text())
OTHER_WORDS = {
    f"services/{described_by}.{where.split('.')[1]}": kind
    for where, (kind, _) in reference.IN_OTHER_WORDS.items()
    for described_by in MODELS[where.split(".")[0]].described_by
} | {"services/exams/condition.grade_value.decimal_value": "str"}
# Objects for which the wording does not show if there is one or a list of them.
MANY = {
    "services/attendance/student_attendances.list": False,
    "services/mobility/decision.decision_points": True,
    "services/slips/slip.questions": False,
}
VALUES = {
    "LangDict": {"pl": "tekst", "en": None},
    "bool": False,
    "date": "2026-10-01",
    "datetime": "2026-10-01 08:15:00",
    "float": 2.5,
    "int": 1,
    "str": "7",  # some IDs are numbers in the models
    None: "a value of a type that the reference does not state",
}


def kind_of(name: str, text: str) -> str | None:
    """Find the type in the public answers that were looked at or in the reference."""
    method, field = name.rsplit(".", 1)
    seen = OBSERVED.get(method, {}).get(field, [])
    if len(seen) == 1:
        return str(seen[0])
    return OTHER_WORDS.get(name) or reference.stated_type(text)


def build(name: str, depth: int = 0) -> dict[str, Any]:
    """Make up an object with all the fields that the reference lists."""
    fields, _ = reference.described_fields(METHODS, name)
    return {
        field: value_of(f"{name}.{field}", description, depth)
        for field, description in fields.items()
        if field.isidentifier()
    }


def value_of(name: str, description: dict[str, Any], depth: int) -> Any:
    text, target = description["text"], description.get("object")
    kind = kind_of(name, text)
    if target not in METHODS and kind not in ("list", "object"):
        return VALUES[kind]
    if kind == "list" and re.search("possible (values|roles)", text.lower()):
        return ["CODE"]
    try:
        value = build(target or name, depth + 1) if depth < 2 else {}
    except KeyError:  # an object without a list of its fields
        value = {}
    if name == "services/courses/course_edition.grades":  # as the server sends it
        return {
            "course_grades": {"1": value},
            "course_units_grades": {"1": {"1": value}},
        }
    in_a_list = [value] if value else []
    if "mapping" in text:
        return {"1": in_a_list if re.search(r"\b(arrays|lists) of", text) else value}
    # Often only the plural of the name says that it is a list.
    plural = re.search(r"([^s]s(?<!_details)(?<!_points)|_access)$", name) and (
        kind != "object"
    )
    many = kind == "list" or plural or re.search(r"(?i)\b(list|array) of\b", text)
    many = MANY.get(name, many)
    return in_a_list if many else value


def paths(answer: Any, path: tuple[Any, ...] = ()) -> Iterator[tuple[Any, ...]]:
    """Find every key of an answer, also those in the objects inside."""
    if isinstance(answer, list):
        for index, item in enumerate(answer):
            yield from paths(item, (*path, index))
    elif isinstance(answer, dict):
        for key, value in answer.items():
            yield (*path, key)
            yield from paths(value, (*path, key))


@pytest.mark.parametrize(("model_name", "name"), OBJECTS)
def test_answers_built_from_the_reference(model_name, name):
    model, answer = MODELS[model_name], build(f"services/{name}")
    result = model.model_validate(answer)
    lost = [
        field
        for field, value in answer.items()
        if field in model.model_fields and value and not getattr(result, field)
    ]
    assert not lost

    for *parents, key in paths(answer):
        changed = copy.deepcopy(answer)
        place = changed
        for parent in parents:
            place = place[parent]
        place[key] = None
        model.model_validate(changed)
        del place[key]
        model.model_validate(changed)


@pytest.mark.parametrize(
    ("model_name", "field"),
    [
        (name, field)
        for name, model in MODELS.items()
        for field, info in model.model_fields.items()
        if any(
            get_origin(part) is dict and get_args(part)[1] in (str, str | None)
            for part in (info.annotation, *get_args(info.annotation))
        )
    ],
)
def test_null_inside_a_dictionary(model_name, field):
    """Pictures have a null for every size when there is no picture."""
    result = MODELS[model_name].model_validate({field: {"100x100": None}})
    assert getattr(result, field) == {"100x100": None}


REAL_ANSWERS = sorted((Path(__file__).parent / "answers").glob("*.json"))


@pytest.mark.parametrize("file", REAL_ANSWERS, ids=lambda file: file.stem)
def test_real_answers(file):
    saved = json.loads(file.read_text())
    models = [
        model
        for name, model in MODELS.items()
        if saved["method"].removeprefix("services/") in model.described_by
    ]
    assert models
    for model in models:
        result = model.model_validate(saved["answer"])
        for field, value in saved["answer"].items():
            assert getattr(result, field) is not None or value is None, field


def test_grades_without_a_number():
    """One method sends 2.0 and null, the other "2.00" and "None"."""

    def read(name: str) -> dict[str | None, float | None]:
        file = Path(__file__).parent / "answers" / f"{name}.json"
        grades = GradeType.model_validate(json.loads(file.read_text())["answer"])
        return {grade.symbol: grade.decimal_value for grade in grades.values}

    grades = read("grade_type")
    assert (grades["NK"], grades["2"], grades["3,5"]) == (None, 2.0, 3.5)
    grades = read("grade_type_of_reports")
    assert (grades["zal"], grades["2,0"], grades["3,5"]) == (None, 2.0, 3.5)
