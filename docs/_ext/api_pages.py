"""Writes the pages of the services and the models from the code and the saved reference.

The pages are made at the start of every build in ``docs/api/services`` and ``docs/api/models``, which are not in git.
"""

import inspect
import re
import sys
import types
from collections import defaultdict
from collections.abc import Iterator
from enum import Enum
from pathlib import Path
from typing import (
    Annotated,
    Any,
    ForwardRef,
    TypeVar,
    Union,
    get_args,
    get_origin,
    is_typeddict,
)

from pydantic import BaseModel
from sphinx.application import Sphinx

from usos_api import USOSClient, models
from usos_api.models.base import Unconfirmed

DOCS = Path(__file__).parents[1]
sys.path.insert(0, str(DOCS.parent / "scripts"))

import reference  # noqa: E402

#: The order of the services in the documentation.
SERVICES = {
    "Studies": {
        "course_service": "Courses",
        "term_service": "Terms",
        "timetable_service": "Timetables",
        "grade_service": "Grades",
        "exam_service": "Exams",
        "exam_report_service": "Exam reports",
        "course_test_service": "Course tests",
        "attendance_service": "Attendance",
        "group_service": "Class groups",
        "registration_service": "Registrations",
        "programme_service": "Programmes",
        "placement_test_service": "Placement tests",
        "thesis_service": "Theses",
        "survey_service": "Surveys",
        "mobility_service": "Exchanges",
    },
    "University": {
        "user_service": "Users",
        "faculty_service": "Faculties",
        "building_service": "Buildings and rooms",
        "calendar_service": "Academic calendar",
        "news_service": "News",
        "guide_service": "Guide",
        "committee_service": "Committees",
        "housing_service": "Dormitories",
    },
    "Messages": {
        "mail_service": "USOSmail",
        "meeting_service": "Meetings",
        "notification_service": "Notifications",
        "user_group_service": "Groups of people",
    },
    "Personal matters": {
        "payment_service": "Payments",
        "card_service": "Student cards",
        "document_service": "Documents",
        "file_service": "Files",
        "slip_service": "Slips",
        "preference_service": "Preferences",
    },
    "About the API": {
        "api_server_service": "Server",
        "api_documentation_service": "Reference",
    },
}

#: The names of the pages where the name of the module is not enough.
MODEL_PAGES = {
    "api_documentation": "Reference of the API",
    "attendance": "Attendance",
    "base": "Common",
    "calendar": "Academic calendar",
    "card": "Student cards",
    "consumer": "Server",
    "file": "Files",
    "geo": "Buildings and rooms",
    "group": "Class groups",
    "guide": "Guide",
    "housing": "Dormitories",
    "lang_dict": "Common",
    "mail": "USOSmail",
    "mobility": "Exchanges",
    "news": "News",
    "phone": "Buildings and rooms",
    "programme": "Programmes and faculties",
    "thesis": "Theses",
    "timetable": "Timetables",
    "user_group": "Groups of people",
}

TYPE_WORDS = re.compile(
    r"^(an? )?(boolean|bool|integer|int|string|str|datetime|date|float|langdict|dictionary)"
    r"( object| string)?( with)?( an?| the)?\s*([,:-]\s*|\.?$)",
    re.IGNORECASE,
)


def escape(text: str) -> str:
    return re.sub(r"([\\*`|_])", r"\\\1", text)


def title(text: str, line: str = "=") -> list[str]:
    return [text, line * len(text), ""]


def table(header: tuple[str, ...], rows: list[tuple[str, ...]], widths: str) -> str:
    lines = [".. list-table::", "   :header-rows: 1", f"   :widths: {widths}", ""]
    for row in [header, *rows]:
        for number, cell in enumerate(row):
            lines.append(f"   {'* -' if number == 0 else '  -'} {cell}")
    return "\n".join([*lines, ""])


def summary(documented: Any) -> str:
    """The first paragraph of a docstring, without the parameters."""
    text = re.split(r"\n\s*\n|\n:", inspect.getdoc(documented) or "")[0]
    return re.sub(r":meth:(`\w+`)", r"`\1`", " ".join(text.split()))


def link_page(annotation: Any, config: Any) -> str | None:
    """Link both parts of ``Page[Course]``. Pydantic makes a class of its own for it, which has no description."""
    generic = getattr(annotation, "__pydantic_generic_metadata__", None)
    if not generic or generic["origin"] is not models.Page:
        return None
    name = generic["args"][0].__name__
    page, model = (f":py:class:`~usos_api.models.{n}`" for n in ("Page", name))
    return f"{page}\\ [{model}]"


def scopes(function: Any) -> str:
    found = re.search(r"scopes?: (``.*``)", inspect.getdoc(function) or "")
    return found[1] if found else ""


def functions(service: type) -> list[tuple[str, Any]]:
    return [
        (name, value)
        for name, value in vars(service).items()
        if inspect.isfunction(value) and not name.startswith("_")
    ]


def other_types(service: type) -> list[str]:
    """Describe the dictionaries with known keys that the functions of a service return."""
    module = inspect.getmodule(service)
    names = [
        name
        for name, value in vars(module).items()
        if is_typeddict(value) and value.__module__ == service.__module__
    ]
    if not names:
        return []
    lines = title("Types", "-")
    for name in names:
        lines += [f".. autoclass:: {service.__module__}.{name}", "   :members:"]
        lines += ["   :undoc-members:", "   :no-show-inheritance:", ""]
    return lines


def service_pages(folder: Path) -> Iterator[tuple[Path, str]]:
    client = USOSClient("https://usos.example/", "", "")
    listed = {name for names in SERVICES.values() for name in names}
    missing = {name for name in vars(client) if name.endswith("_service")} ^ listed
    if missing:
        raise ValueError(f"Add to SERVICES in {__file__}, or remove: {missing}")

    index = [*title("Services")]
    index.append(
        "The functions are grouped in services, which are attributes of the client: "
        "``await client.grade_service.get_latest_grades()``.\n"
    )
    for area, services in SERVICES.items():
        rows = []
        index += title(area, "-")
        for attribute, name in services.items():
            service = type(getattr(client, attribute))
            page = attribute.removesuffix("_service").replace("_", "-")
            rows.append(
                (f":doc:`{name} <{page}>`", f"``{attribute}``", summary(service))
            )
            overview = [
                (
                    f":py:meth:`{function_name} <usos_api.services.{service.__name__}.{function_name}>`",
                    summary(function),
                    scopes(function),
                )
                for function_name, function in functions(service)
            ]
            text = [
                *title(name),
                f"``client.{attribute}``: {summary(service)}",
                "",
                (
                    table(("Function", "What it does", "Scopes"), overview, "38 47 15")
                    if any(row[2] for row in overview)
                    else table(
                        ("Function", "What it does"),
                        [row[:2] for row in overview],
                        "38 62",
                    )
                ),
                *title("Functions", "-"),
                ".. py:currentmodule:: usos_api.services",
                "",
            ]
            for function_name, _ in functions(service):
                text += [f".. automethod:: {service.__name__}.{function_name}", ""]
            text += other_types(service)
            yield folder / f"{page}.rst", "\n".join(text)
        index.append(table(("Topic", "Service", "Contents"), rows, "22 28 50"))
        index += [".. toctree::", "   :hidden:", ""]
        index += [
            f"   {name.removesuffix('_service').replace('_', '-')}" for name in services
        ]
        index.append("")
    yield folder / "index.rst", "\n".join(index)


def type_text(annotation: Any) -> str:
    """Write a type for people: links to the models, and no word about None, which every field can be."""
    origin, arguments = get_origin(annotation), get_args(annotation)
    if origin is Annotated:
        return type_text(arguments[0])
    if origin in (Union, types.UnionType):
        texts = [type_text(a) for a in arguments if a is not type(None)]
        return " or ".join(dict.fromkeys(texts))
    if origin is list:
        return f"list of {type_text(arguments[0])}" if arguments else "list"
    if origin is dict:
        return f"dict of {type_text(arguments[0])} to {type_text(arguments[1])}"
    if annotation is Any:
        return "anything"
    if isinstance(annotation, TypeVar):
        return "objects found"
    if isinstance(annotation, ForwardRef):
        return annotation.__forward_arg__
    if inspect.isclass(annotation) and annotation.__module__.startswith("usos_api"):
        name = annotation.__name__.partition("[")[0]
        return f":py:class:`{name} <usos_api.models.{name}>`"
    return str(getattr(annotation, "__name__", annotation))


def is_unconfirmed(annotation: Any, metadata: list[Any]) -> bool:
    mark = get_args(Unconfirmed)[1]
    if mark in metadata:
        return True
    return any(
        mark in get_args(argument) or is_unconfirmed(argument, [])
        for argument in get_args(annotation)
        if get_origin(argument) is not None
    )


def description(text: str) -> str:
    """The first line of the text in the reference, without the type at its beginning."""
    line = text.split("\n")[0].strip()
    line = TYPE_WORDS.sub("", line).strip()
    if len(line) > 180:
        line = re.split(r"(?<=[^.][^.]\.) ", line)[0]
    return escape(line[:1].upper() + line[1:])


def model_text(name: str, model: type, methods: dict[str, Any]) -> list[str]:
    lines = [
        *title(name, "-"),
        f".. py:class:: usos_api.models.{name}",
        f"   :canonical: {model.__module__}.{model.__name__}",
        "   :no-contents-entry:",
        "",
    ]
    text = " ".join((model.__doc__ or "").split())
    # "Class representing a room." says less than "A room."
    text = re.sub(
        r"^Class representing (\w)", lambda found: found[1].upper(), text
    ).strip()
    if text and not (issubclass(model, Enum) and "docstring" in text):
        lines += [f"   {text}", ""]
    if issubclass(model, Enum):
        values = [(f"``{item.name}``", f"``{item.value!r}``") for item in model]
        rows = table(("Name", "Value"), values, "50 50")
    elif issubclass(model, BaseModel):
        described: dict[str, Any] = {}
        for method in getattr(model, "described_by", ()):
            fields, _ = reference.described_fields(methods, f"services/{method}")
            described = fields | described
        cells = []
        for field, info in model.model_fields.items():
            kind = type_text(info.annotation)
            if is_unconfirmed(info.annotation, info.metadata):
                kind += " :ref:`? <unconfirmed>`"
            words = info.description or description(
                described.get(field, {}).get("text", "")
            )
            cells.append((f"``{field}``", kind, words))
        rows = table(("Field", "Type", "Meaning"), cells, "28 27 45") if cells else ""
    else:
        rows = ""
    return [*lines, *(f"   {line}" if line else "" for line in rows.split("\n")), ""]


def model_pages(folder: Path) -> Iterator[tuple[Path, str]]:
    methods = reference.load()
    pages: dict[str, list[str]] = defaultdict(list)
    for name in models.__all__:
        model = getattr(models, name)
        if inspect.isclass(model) and model.__module__.startswith("usos_api"):
            module = model.__module__.rpartition(".")[2]
            words = module.replace("_", " ").capitalize() + "s"
            pages[MODEL_PAGES.get(module, words)].append(name)

    index = [
        *title("Models"),
        "The functions return these objects. Every field can be ``None``: you get the fields you ask for, and the API "
        "leaves out what the user may not see.",
        "",
        "The meaning of the fields comes from the reference of the USOS API.",
        "",
        ".. _unconfirmed:",
        "",
        ".. admonition:: Types with a question mark",
        "",
        "   The reference does not say what type these fields have. The type here is the most likely one. If a server "
        "sends something else, you get that value as it came and no error. :doc:`All of them </unconfirmed-types>`.",
        "",
    ]
    rows = []
    for page, names in sorted(pages.items()):
        file = page.lower().replace(" ", "-")
        links = [f":py:class:`{n} <usos_api.models.{n}>`" for n in sorted(names)]
        rows.append((f":doc:`{page} <{file}>`", ", ".join(links)))
        text = title(page)
        for name in sorted(names):
            text += model_text(name, getattr(models, name), methods)
        yield folder / f"{file}.rst", "\n".join(text)
    index.append(table(("Topic", "Models"), rows, "25 75"))
    index += [".. toctree::", "   :hidden:", ""]
    index += [f"   {page.lower().replace(' ', '-')}" for page in sorted(pages)]
    yield folder / "index.rst", "\n".join([*index, ""])


def write_pages(app: Sphinx) -> None:
    for name, pages in {"services": service_pages, "models": model_pages}.items():
        folder = DOCS / "api" / name
        folder.mkdir(parents=True, exist_ok=True)
        written = set()
        for file, text in pages(folder):
            written.add(file)
            # Sphinx reads a page again only when the file is new
            if not file.exists() or file.read_text(encoding="utf-8") != text:
                file.write_text(text, encoding="utf-8")
        for old in set(folder.glob("*.rst")) - written:
            old.unlink()


def setup(app: Sphinx) -> dict[str, Any]:
    app.config.typehints_formatter = link_page
    app.connect("builder-inited", write_pages)
    return {"version": "1", "parallel_read_safe": True, "parallel_write_safe": True}
