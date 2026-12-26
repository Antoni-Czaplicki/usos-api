"""
Compare the library with the saved copy of the USOS API reference.

    uv run scripts/reference.py check             # used by the tests workflow
    uv run scripts/reference.py docs              # write the three generated pages again
    uv run scripts/reference.py show tt/student   # read the reference of a method

It needs no network. ``scripts/update_reference.py`` refreshes the copy.
"""

import argparse
import ast
import inspect
import json
import re
import sys
import textwrap
from collections import defaultdict
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from datetime import date, datetime
from enum import Enum
from functools import cache
from pathlib import Path
from types import UnionType
from typing import Annotated, Any, Union, get_args, get_origin, get_type_hints

from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import usos_api.models as models  # noqa: E402
import usos_api.services as services  # noqa: E402
from usos_api import USOSClient  # noqa: E402
from usos_api.models.base import Unconfirmed, USOSModel  # noqa: E402

COVERAGE = ROOT / "docs" / "coverage.rst"
UNCONFIRMED = ROOT / "docs" / "unconfirmed-types.rst"
INSTALLATIONS = ROOT / "docs" / "installations.rst"
PAGES = "https://apps.usos.pwr.edu.pl/developers/api"

# Fields that the library adds itself.
LOCAL_FIELDS = {
    "ExamReport2ClassGroup.student_grades",
    "Grade.value",
    "Grade.weight",
}

# Fields that the reference does not name, and how we know them.
_ANSWERS = "in the public answers, see scripts/observe_types.py"
_OLD = "was in 0.5.0"
_SEEN = "in the answers of the Wrocław Tech server"
NOT_IN_REFERENCE = {
    "Group.relationship_type": "in the text about the answer of groups/user",
    "CourseAttribute2.value_type": _ANSWERS,
    "CourseAttributeValue.label": _ANSWERS,
    "FacultyMatch.match": "in the default value of the argument fields",
    "SlipTemplateMatch.match": "in the text about the argument fields",
    "Currency.id": _SEEN,
    "Currency.name": _SEEN,
    "PaymentType.id": _SEEN,
    "PaymentType.description": _SEEN,
    "ProgrammeStage.code": _OLD,
    "ProgrammeStage.description": _OLD,
} | {
    f"{name}.{field}": "in the text about the module crstests"
    for name, fields in {
        "NodePoints": "node_id student_id grader_id points last_changed comment",
        "NodeGrade": "node_id student_id grader_id grade last_changed private_comment"
        " public_comment",
    }.items()
    for field in fields.split()
}

# Fields whose type is not the one of the reference, and why.
_0_5_0 = "text according to the reference, but it was a number in 0.5.0"
_BY_USER = "a dictionary with the grades by user, as in 0.5.0"
_AUTHOR = "an ID according to the reference, read as a user with this ID"
DIFFERENT = {
    "GradeValue.decimal_value": "a text in grades/grade_type, with the word None for no number; read as a number",
    "User.id": _0_5_0,
    "Grade.exam_id": _0_5_0,
    "Grade.modification_author": _AUTHOR,
    "ExamReportIssuerGrade.modification_author": _AUTHOR,
    "ExamReport2ClassGroup.grades": _BY_USER,
    "ExamReport2Session.all_grades": _BY_USER,
    "EmploymentPosition.faculty": "a faculty; the word LangDict is about its name",
    "CourseEdition.grades": "one grade according to the reference; the server sends the grades of the course and its units",
    "CourseUnit.profile_url": "courses/unit sends a list with one address, the address is used",
    "ExamReportCourseUnit.profile_url": "as in CourseUnit",
}

# The same for arguments.
_ID = "an ID is text everywhere else, and it is sent as text anyway"
DIFFERENT_ARGUMENTS = {
    "course_service.get_course.course_id": "one course; the reference repeats the text of courses/courses",
    "group_service.get_group_by_id.group_id": _ID,
    "group_service.get_group_by_id.course_unit_id": _ID,
}

# Fields whose type the reference gives in other words than WORDINGS knows: the type and those words.
_USER_TITLES = ("str", "either plain-text string or null")
_NAME = ("str", "fields: first_name, last_name and until")
_CONDUCTED = ("object", "id|course[id|name]|term[id|name]")
_GROUP_NUMBER = ("int", "number of the group unique with regard to the course unit")
_FACULTY = ("object", "services/fac/faculty method")
_HIGHLIGHTED = ("str", "matching fragments highlighted with HTML")
IN_OTHER_WORDS = {
    "Activity.room_number": ("str", "or empty string if unknown"),
    "AdmissionCondition.grade_value": (
        "object",
        "Null or dictionary of the following structure",
    ),
    "Article.faculty": _FACULTY,
    "Card.user": ("object", "primary section in {method_link 'services/users/user'}"),
    "ClassGroup.number": _GROUP_NUMBER,
    "Country.id": ("str", "an ISO 3166-1 code of the country"),
    "CourseMatch.course_id": ("str", "same as id"),
    "CourseEditionConducted.course": _CONDUCTED,
    "CourseEditionConducted.term": _CONDUCTED,
    "EmploymentFunction.faculty": ("object", "faculty (id and name fields only)"),
    "Group.group_number": _GROUP_NUMBER,
    "GuideEntry.image_urls": (
        "object",
        "URLs of the main image for the guide entry in various dimensions",
    ),
    "Link.programme": ("object", "as in services/progs/programme"),
    "Link.stage": ("object", "may contain following fields"),
    "Preference.list_items": ("list", "A list of dictionaries"),
    "PreviousName.first_name": _NAME,
    "PreviousName.last_name": _NAME,
    "PreviousName.until": ("date", "until - a date on which the name was changed"),
    "ProgrammeMatch.match": _HIGHLIGHTED,
    "SlipTemplate.name": ("str", "in plaintext (note, that this is NOT a LangDict"),
    "SlipTemplateMatch.name": (
        "str",
        "in plaintext (note, that this is NOT a LangDict",
    ),
    "Survey.faculty": _FACULTY,
    "Thesis.faculty": _FACULTY,
    "ThesisMatch.match": _HIGHLIGHTED,
    "Title.after": _USER_TITLES,
    "Title.before": _USER_TITLES,
    "UserMatch.match": _HIGHLIGHTED,
    "User.sex": ("str", "capital M for male, F for female"),
}
_UNKNOWN = {"type": None, "default": None, "text": ""}

# Methods that are used by something else than a service.
OTHER = {
    "services/oauth/request_token": "get_authorization_url",
    "services/oauth/authorize": "get_authorization_url",
    "services/oauth/access_token": "authorize",
    "services/oauth/revoke_token": "connection.auth_manager.logout",
    "services/apisrv/now": "test_connection",
    "services/apisrv/installation": "detect_installation",
}


def load() -> dict[str, dict[str, Any]]:
    """Read the saved reference: the name of a method -> its description."""
    methods: dict[str, dict[str, Any]] = {}
    for file in sorted((ROOT / "reference" / "methods").glob("*.json")):
        methods.update(json.loads(file.read_text()))
    return methods


def load_installations() -> dict[str, Any]:
    answer: dict[str, Any] = json.loads(
        (ROOT / "reference" / "installations.json").read_text()
    )
    return answer


@dataclass
class Call:
    """A call of an API method that was found in the source of a service."""

    method: str
    arguments: dict[str, str | None]  # argument -> parameter of the function
    where: str  # for example user_service.get_user
    function: Callable[..., Any] = field(repr=False)


def parameter_in(value: ast.expr) -> str | None:
    """Find the parameter in ``name`` or ``name or None``."""
    if isinstance(value, ast.BoolOp):
        value = value.values[0]
    return value.id if isinstance(value, ast.Name) else None


def stated_argument_type(argument: dict[str, Any]) -> str | None:
    """Find out the type of an argument, None if the reference does not state one."""
    if argument["type"]:
        name = argument["type"].removesuffix("_id")
        return {"boolean": "bool", "[str]": "list"}.get(name, name)
    if argument["default"] in ("true", "false"):
        return "bool"
    if "pipe-separated" in argument["text"].lower():
        return "list"
    kind = stated_type(argument["text"])
    return kind if kind in ("bool", "date", "datetime", "list") else None


@cache
def service_attributes() -> dict[type, str]:
    """The name that each service has in the client."""
    client = USOSClient("https://usos.example/", "", "")
    return {type(value): name for name, value in vars(client).items()}


def find_calls() -> Iterator[Call]:
    """Find every ``self.connection.post("services/…", …)`` in the services."""
    attributes = service_attributes()
    for name in services.__all__:
        service = getattr(services, name)
        for _, function in inspect.getmembers(service, inspect.isfunction):
            tree = ast.parse(textwrap.dedent(inspect.getsource(function)))
            for node in ast.walk(tree):
                if (
                    isinstance(node, ast.Call)
                    and node.args
                    and isinstance(node.args[0], ast.Constant)
                    and re.fullmatch(r"services/\w+/\w+", str(node.args[0].value))
                ):
                    yield Call(
                        method=str(node.args[0].value),
                        arguments={
                            keyword.arg or "**": parameter_in(keyword.value)
                            for keyword in node.keywords
                        },
                        where=f"{attributes[service]}.{function.__name__}",
                        function=function,
                    )


def reference_line(name: str, method: dict[str, Any]) -> str:
    """The line that the docstring of a function has to contain."""
    module, short = name.split("/", 1)[1].rsplit("/", 1)
    line = f"USOS API: `{module}/{short} <{PAGES}/services/{module}/#{short}>`__"
    if method["scopes"]:
        scopes = ", ".join(f"``{scope}``" for scope in method["scopes"])
        line += f", scopes: {scopes}"
    return line + "."


def check_calls(methods: dict[str, dict[str, Any]]) -> Iterator[str]:
    """Compare the calls in the services with the reference."""
    for call in find_calls():
        method = methods.get(call.method)
        if method is None:
            yield f"{call.where}: {call.method} is not in the reference"
            continue
        if "**" in call.arguments:
            yield f"{call.where}: write the arguments out, ** cannot be checked"
            continue
        for argument in sorted(set(call.arguments) - set(method["arguments"])):
            yield f"{call.where}: {call.method} has no argument {argument}"
        for argument, description in method["arguments"].items():
            if description["required"] and argument not in call.arguments:
                yield f"{call.where}: {call.method} needs the argument {argument}"
        hints = get_type_hints(call.function)
        for argument, parameter in call.arguments.items():
            wanted = stated_argument_type(method["arguments"].get(argument, _UNKNOWN))
            if f"{call.where}.{parameter}" in DIFFERENT_ARGUMENTS or not wanted:
                continue
            if parameter in hints and not fits(
                wanted, read_annotation(hints[parameter])
            ):
                yield f"{call.where}: {parameter} should be {wanted}"
        line = reference_line(call.method, method)
        if line not in (call.function.__doc__ or ""):
            yield f"{call.where}: the docstring needs the line\n    {line}"


# How the reference words the types that it does give, the first match counts.
WORDINGS = {
    "list": r"(an? |the )?(ordered |sorted )?(list|array)\b",
    "LangDict": r"(?!string).*\blan[dgi]+(uage)? ?dict",
    "bool": r"(true|false) (if|when)\b|.*\bboolean\b",
    "datetime": r"(an? )?date ?time\b|.*yyyy-mm-dd hh|.*\bdate ?time string",
    "date": r".*yyyy-mm-dd|.*\bdate string|.*a date on which",
    "int": r"(an? )?(long |positive )?int(eger)?\b",
    "float": r"(an? )?(float|decimal)\b",
    "object": r"((an?|the) )?(\"?\w+\"? )?(dictionary|dict|object)\b",
    "str": r"((an?|either|the) )?(html |plain-text )?string\b|.*\burl\b(?! (of|with) a list)"
    r"|((an?|the) )?(unique )?(id|identifier) (of|o a)\b|(\S+ ){0,2}id(,? or null.*)?$",
}

# A field with a list of possible values is a text: the values are codes like ``active``.
POSSIBLE_VALUES = re.compile(
    r"possible (values|vlaues)|(one|any) of (the )?following (values|codes)|\bone of: '"
    r"|\beither (be )?\w+(, \w+)*,? or \w+(\.|$)",
    re.IGNORECASE | re.MULTILINE,
)


def stated_type(text: str) -> str | None:
    """Find out the type that the description of a field states, None if it does not state one.

    The type stands in the first line or, after a few general words, at the beginning of the second.
    """
    for line in text.lower().split("\n")[:2]:
        if line.startswith((" ", "- ")):
            break
        for name, wording in WORDINGS.items():
            if re.match(wording, line.rstrip(" .,;")):
                if name == "str" and "yyyy-mm-dd" in text:
                    return "date"
                return name
    return "str" if POSSIBLE_VALUES.search(text) else None


def listed_fields(text: str, path: list[str]) -> dict[str, Any]:
    """Read the fields from a list in a text: ``- name - what it is`` or ``- name: what it is``.

    With a path only the items below the item with that name are read. Without it the items at the top are the fields,
    and those further down are kept as possible ones, because some lists depend on the type of the object.
    """
    fields: dict[str, Any] = {}
    parents: list[str] = []
    for line in text.split("\n"):
        item = re.match(r" *- (.+)", line)
        level = (len(line) - len(line.lstrip())) // 2
        if not item:
            continue
        name, _, description = (
            part.strip() for part in re.sub(r"^(\w+):", r"\1 -", item[1]).partition("-")
        )
        if parents[:level] == path or not path:
            if re.fullmatch(r"\w+", name):
                fields.setdefault(
                    name, {"text": description, "optional": level > len(path)}
                )
        parents[level:] = [name]
    return fields


def described_fields(
    methods: dict[str, dict[str, Any]], name: str
) -> tuple[dict[str, Any], str]:
    """Find the fields of an object and, as a last resort, the text that describes it.

    ``name`` is a method, or a method and a field that is an object itself: ``services/users/user.titles``.
    """
    method_name, *path = name.split(".")
    method = methods[method_name]
    if not method["fields"]:
        return listed_fields(method["returns"], path), method["returns"]
    if not path:
        return method["fields"], ""
    text = method["fields"][path[0]]["text"]
    return listed_fields(text, path[1:]), text


def find_models() -> dict[str, type[USOSModel]]:
    """Find the models that belong to an object of the API."""
    return {
        name: model
        for name in models.__all__
        if inspect.isclass(model := getattr(models, name))
        and issubclass(model, USOSModel)
        and model is not USOSModel
    }


@dataclass
class Annotation:
    """The type of a field of a model, in the terms of the reference."""

    kinds: set[str] = field(default_factory=set)
    models: list[type[USOSModel]] = field(default_factory=list)
    unconfirmed: bool = False


KINDS = {
    bool: "bool",
    int: "int",
    float: "float",
    str: "str",
    date: "date",
    datetime: "datetime",
    dict: "object",
    models.LangDict: "LangDict",
}


def read_annotation(annotation: Any, found: Annotation | None = None) -> Annotation:
    found = found or Annotation()
    origin, arguments = get_origin(annotation), get_args(annotation)
    if origin is Annotated:
        found.unconfirmed |= get_args(Unconfirmed)[1] in arguments
        read_annotation(arguments[0], found)
    elif origin in (Union, UnionType):
        for argument in arguments:
            read_annotation(argument, found)
    elif origin is list or origin is dict:
        found.kinds.add("list" if origin is list else "object")
        found.models += read_annotation(arguments[-1]).models
    elif annotation is Any:
        found.kinds.update(KINDS.values(), {"list"})
    elif annotation in KINDS:
        found.kinds.add(KINDS[annotation])
    elif inspect.isclass(annotation) and issubclass(annotation, Enum):
        found.kinds |= {type(member.value).__name__ for member in annotation}
    elif inspect.isclass(annotation) and issubclass(annotation, BaseModel):
        found.kinds.add("object")
        if issubclass(annotation, USOSModel):
            found.models.append(annotation)
    return found


def fits(kind: str, annotation: Annotation) -> bool:
    """Tell if a value of a kind can be read by a field."""
    if kind == "int" and "float" in annotation.kinds:
        return True
    return kind in annotation.kinds


def check_models(
    methods: dict[str, dict[str, Any]], observed: dict[str, dict[str, list[str]]]
) -> tuple[list[str], list[str]]:
    """Compare the fields of the models with the reference.

    Returns the problems and the fields whose type is not confirmed.
    """
    problems: list[str] = []
    unconfirmed: list[str] = []
    for model_name, model in find_models().items():
        names = [name.removeprefix("services/") for name in model.described_by]
        if not names:
            problems.append(f"{model_name}: say in described_by what describes it")
            continue
        described: dict[str, Any] = {}
        texts = ""
        kinds: dict[str, set[str]] = defaultdict(set)
        for name in names:
            fields, text = described_fields(methods, f"services/{name}")
            described = fields | described
            texts += text
            for key, seen in observed.get(f"services/{name}", {}).items():
                kinds[key].update(seen)
        for name, description in described.items():
            known = name in model.model_fields or description.get("optional")
            if not known and name.isidentifier():
                problems.append(f"{model_name}: the field {name} is missing")
        for name, info in model.model_fields.items():
            where = f"{model_name}.{name}"
            if where in LOCAL_FIELDS | set(NOT_IN_REFERENCE):
                continue
            if name not in described and not re.search(rf"\b{name}\b", texts):
                problems.append(f"{where} is not in the reference of {names}")
                continue
            description = described.get(name, {"text": ""})
            annotation = read_annotation(info.annotation)
            for metadata in info.metadata:
                annotation.unconfirmed |= metadata is get_args(Unconfirmed)[1]
            stated = stated_type(description["text"])
            if where in IN_OTHER_WORDS:
                stated, words = IN_OTHER_WORDS[where]
                if words not in description["text"] + texts:
                    problems.append(f"{where}: the reference does not say {words!r}")
            wanted = kinds[name] or ({stated} if stated else set())
            if where in DIFFERENT:
                continue
            for kind in sorted(wanted):
                if not fits(kind, annotation):
                    problems.append(f"{where} is {annotation.kinds}, should be {kind}")
            target = description.get("object")
            if target and not (annotation.kinds & {"object", "list"}):
                problems.append(f"{where} should be an object of {target}")
            if target and annotation.models:
                references = {
                    f"services/{name}" if "/" in name else name
                    for found in annotation.models
                    for name in found.described_by
                }
                if target not in references:
                    problems.append(f"{where} should be an object of {target}")
            confirmed = bool(wanted or target)
            if annotation.unconfirmed == confirmed:
                problems.append(
                    f"{where}: the type is {'' if confirmed else 'not '}confirmed, "
                    f"{'remove' if confirmed else 'use'} Unconfirmed[…]"
                )
            if not confirmed:
                unconfirmed.append(where)
    return problems, unconfirmed


def function_link(where: str) -> str:
    """Link ``grade_service.get_grade`` to its description; other names stay as they are."""
    attribute, _, function = where.rpartition(".")
    for name in services.__all__:
        service = getattr(services, name)
        if attribute and attribute == service_attributes()[service]:
            path = f"usos_api.services.{name}.{function}"
            return f":py:meth:`{where} <{path}>`"
    return f"``{where}``"


def coverage(methods: dict[str, dict[str, Any]]) -> str:
    """Describe in a table which function covers which method."""
    functions: dict[str, set[str]] = defaultdict(set)
    for call in find_calls():
        functions[call.method].add(call.where)
    for name, where in OTHER.items():
        functions[name].add(where)

    saved = load_installations()
    installations = saved["installations"]
    missing: dict[str, int] = defaultdict(int)
    for installation in installations:
        for name in installation["missing"]:
            missing[name] += 1

    modules: dict[str, list[str]] = defaultdict(list)
    for name in methods:
        modules[name.split("/")[1]].append(name)
    usable = {
        name
        for name, method in methods.items()
        if not method["administrative_only"] and not method["deprecated"]
    }

    lines = [
        ".. Written by scripts/reference.py docs, do not edit.",
        "",
        "Coverage",
        "========",
        "",
        "Which function calls which method of the USOS API. A method without a function "
        "can be called with",
        ":py:meth:`client.call() <usos_api.client.USOSClient.call>`.",
        "",
        f"The USOS API has {len(methods)} methods (version {saved['version']}, "
        f"{saved['source']}, {saved['date']}).",
        f"{len(usable)} of them are open to ordinary applications and not deprecated, "
        f"and {len(usable & set(functions))} of those have a function.",
        "",
        "Notes in the tables:",
        "",
        "- *beta*: may change without notice",
        "- *administrator*: needs a consumer key with administrative rights",
        f"- *38 / {len(installations)}*: only 38 of the {len(installations)} servers "
        "we asked have the method",
        "",
    ]
    for module, names in sorted(modules.items()):
        lines += [module, "-" * len(module), "", ".. csv-table::"]
        lines += ["   :header: Method, Function, Notes", "   :widths: 28 54 18", ""]
        for name in names:
            method = methods[name]
            notes = []
            if method["administrative_only"]:
                notes.append("administrator")
            if method["deprecated"]:
                notes.append("deprecated")
            elif method["beta"]:
                notes.append("beta")
            if missing[name]:
                have = len(installations) - missing[name]
                notes.append(f"{have} / {len(installations)}")
            short = name.split("/", 2)[2]
            where = ", ".join(function_link(f) for f in sorted(functions[name]))
            link = f"`{short} <{PAGES}/services/{module}/#{short}>`__"
            lines.append(f'   "{link}","{where}","{", ".join(notes)}"')
        lines.append("")
    return "\n".join(lines)


def unconfirmed_page(unconfirmed: list[str]) -> str:
    """List the fields for which the reference gives no exact type."""
    fields: dict[str, list[str]] = defaultdict(list)
    for where in unconfirmed:
        model, name = where.split(".")
        fields[model].append(name)
    lines = [
        ".. Written by scripts/reference.py docs, do not edit.",
        "",
        "Unconfirmed types",
        "=================",
        "",
        f"The reference of the USOS API does not say what type these {len(unconfirmed)} "
        "fields have. The type in the code is the most likely one.",
        "If a server sends something else, you get that value as it came and no error.",
        "",
    ]
    lines += [
        f"- :py:class:`~usos_api.models.{model}`: {', '.join(names)}"
        for model, names in sorted(fields.items())
    ]
    lines += ["", "Other types than in the reference", "-" * 33, ""]
    different = NOT_IN_REFERENCE | DIFFERENT | DIFFERENT_ARGUMENTS
    lines += [f"- ``{where}``: {why}" for where, why in different.items()]
    return "\n".join(lines) + "\n"


def installations_page() -> str:
    """List the known servers and the methods that some of them do not have."""
    saved = load_installations()
    installations = saved["installations"]
    lacking: dict[str, set[str]] = defaultdict(set)
    for installation in installations:
        for name in installation["missing"]:
            lacking[name].add(installation["version"])
    count = {
        name: sum(name not in i["missing"] for i in installations) for name in lacking
    }
    lines = [
        ".. Written by scripts/reference.py docs, do not edit.",
        "",
        "Servers of the universities",
        "===========================",
        "",
        f"What {len(installations)} servers answered on {saved['date']}. "
        f"Another {len(saved['not_answering'])} from the list of {saved['source']} "
        "did not answer.",
        "",
        ":doc:`universities` explains how to work with several of them.",
        "",
        ".. csv-table::",
        "   :header: University, Address, Version, Missing methods, Own methods",
        "   :widths: 40 30 12 9 9",
        "",
    ]
    for i in installations:
        row = (i["name"], i["base_url"], i["version"], len(i["missing"]))
        lines.append("   " + ",".join(f'"{cell}"' for cell in (*row, i["additional"])))
    lines += [
        "",
        "Methods that some servers do not have",
        "-------------------------------------",
        "",
        ".. csv-table::",
        "   :header: Method, Servers that have it, Versions without it",
        "   :widths: 45 15 40",
        "",
    ]
    for name, versions in sorted(lacking.items()):
        have = f"{count[name]} / {len(installations)}"
        short = name.removeprefix("services/")
        lines.append(f'   "{short}","{have}","{", ".join(sorted(versions))}"')
    return "\n".join(lines) + "\n"


def show(name: str, method: dict[str, Any]) -> None:
    """Print the reference of one method."""
    print(name, "-", method["brief"])
    for key in ("beta", "deprecated", "administrative_only"):
        if method[key]:
            print(f"  {key}: {method[key]}")
    print(f"  consumer: {method['consumer']}, token: {method['token']}")
    print(f"  scopes: {', '.join(method['scopes']) or 'none'}")
    for argument, description in method["arguments"].items():
        need = "required" if description["required"] else description["default"]
        print(f"\n  argument {argument} ({need})")
        print(textwrap.indent(description["text"], "    "))
    for name, description in method["fields"].items():
        print(f"\n  field {name} {description.get('object', '')}")
        print(textwrap.indent(description["text"], "    "))
    if "returns" in method:
        print("\n  returns")
        print(textwrap.indent(method["returns"], "    "))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "docs", "show"])
    parser.add_argument("method", nargs="?", help="only for show")
    options = parser.parse_args()
    methods = load()

    if options.command == "show":
        name = f"services/{str(options.method).removeprefix('services/')}"
        if name not in methods:
            parser.error(f"{name} is not in the reference")
        show(name, methods[name])
        return 0
    observed = json.loads((ROOT / "reference" / "observed.json").read_text())
    problems, unconfirmed = check_models(methods, observed)
    pages = {
        COVERAGE: coverage(methods),
        UNCONFIRMED: unconfirmed_page(unconfirmed),
        INSTALLATIONS: installations_page(),
    }
    if options.command == "docs":
        for file, text in pages.items():
            file.write_text(text)
        return 0

    problems += check_calls(methods)
    for file, text in pages.items():
        if not file.exists() or file.read_text() != text:
            problems.append(f"{file.name} is old, run scripts/reference.py docs")
    for problem in problems:
        print(problem)
    print(f"{len(problems)} problems, {len(unconfirmed)} types not confirmed")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
