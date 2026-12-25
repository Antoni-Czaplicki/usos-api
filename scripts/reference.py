"""
Compare the library with the saved copy of the USOS API reference.

    uv run scripts/reference.py check             # used by the tests workflow
    uv run scripts/reference.py coverage          # write docs/coverage.rst again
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
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import usos_api.services as services  # noqa: E402
from usos_api import USOSClient  # noqa: E402

COVERAGE = ROOT / "docs" / "coverage.rst"
PAGES = "https://apps.usos.pwr.edu.pl/developers/api"

# Methods that are used by something else than a service.
OTHER = {
    "services/oauth/request_token": "get_authorization_url",
    "services/oauth/authorize": "get_authorization_url",
    "services/oauth/access_token": "authorize",
    "services/oauth/revoke_token": "connection.auth_manager.logout",
    "services/apisrv/now": "test_connection",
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
    arguments: set[str]
    where: str  # for example user_service.get_user
    function: Callable[..., Any] = field(repr=False)


def find_calls() -> Iterator[Call]:
    """Find every ``self.connection.post("services/…", …)`` in the services."""
    client = USOSClient("https://usos.example/", "", "")
    attributes = {type(value): name for name, value in vars(client).items()}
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
                        arguments={keyword.arg or "**" for keyword in node.keywords},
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
        for argument in sorted(call.arguments - set(method["arguments"])):
            yield f"{call.where}: {call.method} has no argument {argument}"
        for argument, description in method["arguments"].items():
            if description["required"] and argument not in call.arguments:
                yield f"{call.where}: {call.method} needs the argument {argument}"
        line = reference_line(call.method, method)
        if line not in (call.function.__doc__ or ""):
            yield f"{call.where}: the docstring needs the line\n    {line}"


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
        ".. Written by scripts/reference.py coverage, do not edit.",
        "",
        "Coverage",
        "========",
        "",
        f"The reference of {saved['source']} (version {saved['version']}, "
        f"{saved['date']}) has {len(methods)} methods.",
        f"{len(usable)} of them can be used by an ordinary application and are not "
        "deprecated.",
        f"{len(usable & set(functions))} of these have their own function. "
        "Every other method can be called with",
        ":meth:`client.call() <usos_api.client.USOSClient.call>`.",
        "",
        "Notes: *beta* methods may change; *administrator* methods need a consumer "
        "key with administrative rights;",
        f"*n* / {len(installations)} is the number of installations that have the "
        "method, given when some do not have it.",
        "",
    ]
    for module, names in sorted(modules.items()):
        lines += [module, "-" * len(module), "", ".. list-table::"]
        lines += ["   :widths: 35 45 20", "   :header-rows: 1", ""]
        lines += ["   * - Method", "     - Function", "     - Notes"]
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
            where = ", ".join(f"``{f}``" for f in sorted(functions[name]))
            lines += [
                f"   * - `{short} <{PAGES}/services/{module}/#{short}>`__",
                f"     - {where}".rstrip(),
                f"     - {', '.join(notes)}".rstrip(),
            ]
        lines.append("")
    return "\n".join(lines)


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
    parser.add_argument("command", choices=["check", "coverage", "show"])
    parser.add_argument("method", nargs="?", help="only for show")
    options = parser.parse_args()
    methods = load()

    if options.command == "show":
        name = f"services/{str(options.method).removeprefix('services/')}"
        if name not in methods:
            parser.error(f"{name} is not in the reference")
        show(name, methods[name])
        return 0
    if options.command == "coverage":
        COVERAGE.write_text(coverage(methods))
        return 0

    problems = list(check_calls(methods))
    if COVERAGE.read_text() != coverage(methods):
        problems.append("docs/coverage.rst is old, run scripts/reference.py coverage")
    for problem in problems:
        print(problem)
    print(f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
