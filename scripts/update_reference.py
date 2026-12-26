"""
Save a copy of the USOS API reference in ``reference/``.

The baseline is the mother server, https://apps.usos.edu.pl/, where the authors of the USOS API publish the reference. They
ask not to call API methods there, so this script reads the pages of the documentation, one for each module.

    uv run scripts/update_reference.py

Look at ``git diff reference/`` afterwards: it shows what has changed since the last copy.
"""

import datetime
import html
import json
import re
import time
import urllib.request
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from usos_api.transport import new_ssl_context

REFERENCE = Path(__file__).resolve().parents[1] / "reference"
MOTHER_SERVER = "https://apps.usos.edu.pl/"
# Methods that the library uses and the mother server does not describe.
OTHER_SERVER = "https://apps.usos.pwr.edu.pl/"
ONLY_ON_OTHER_SERVER = {
    "attendance": (
        "attendance_registration_config",
        "get_qr_code",
        "register_attendance",
        "update_attendance_registration_config",
    ),
    "credits": ("used_sum",),
}
PAUSE = 0.3  # seconds between two requests
# Every method takes these two, and this library always uses JSON.
COMMON_ARGUMENTS = {"format", "callback"}
SSL_CONTEXT = new_ssl_context()


def get_page(server: str, path: str = "") -> str:
    """Read a page of the documentation."""
    request = urllib.request.Request(
        f"{server}developers/api/{path}",
        headers={"User-Agent": "usos-api-reference-copy"},
    )
    with urllib.request.urlopen(request, timeout=30, context=SSL_CONTEXT) as response:
        text: str = response.read().decode()
    time.sleep(PAUSE)
    return text


def plain(text: str | None) -> str:
    """Turn the HTML of a description into plain text with one indented line per list item."""
    lines = [""]
    indents = [0]
    depth = 0
    for part in re.split(r"(<[^>]+>)", re.sub(r"\s+", " ", text or "")):
        tag = re.match(r"<(/?)(ul|ol|li|p|div|br|tr|pre)\b", part)
        if not part.startswith("<"):
            lines[-1] += html.unescape(part)
        elif tag:
            if tag[2] in ("ul", "ol"):
                depth += -1 if tag[1] else 1
            item = tag[2] == "li" and not tag[1]
            if item or lines[-1].strip() not in ("", "-"):
                lines.append("- " if item else "")
                indents.append(max(depth - 1, 0) if item else depth)
    return "\n".join(
        "  " * indent + re.sub(r"\s+", " ", line).strip()
        for indent, line in zip(indents, lines, strict=True)
        if line.strip() not in ("", "-")
    )


def between(text: str, start: str, end: str) -> str:
    """Cut out the text between two others, empty if the first one is not there."""
    return text.partition(start)[2].partition(end)[0]


def list_items(text: str) -> Iterator[tuple[int, str, str]]:
    """Read the items of nested HTML lists: the level, the text and the beginning of the item above."""
    starts: list[int] = []  # where the open items begin, one for each level
    level = 0
    tags = list(re.finditer(r"<(/?)(ul|ol|li)\b[^>]*>", text))
    for number, tag in enumerate(tags):
        if tag[2] != "li":
            level += -1 if tag[1] else 1
        elif not tag[1]:
            starts[level - 1 :] = [tag.end()]
            inner = 0
            end = len(text)
            for later in tags[number + 1 :]:  # an item may lack its closing tag
                if inner == 0 and (later[2] == "li" or later[1]):
                    end = later.start()
                    break
                if later[2] != "li":
                    inner += -1 if later[1] else 1
            above = text[starts[level - 2] :][:40] if level > 1 else ""
            yield level, text[tag.end() : end], above


def result_fields(module: str, returns: str) -> dict[str, Any]:
    """Read the fields of the returned object. They may be split into primary and secondary ones."""
    fields: dict[str, Any] = {}
    # Most lists are written by a program, which leaves a space in <li >. The others need an introduction.
    beginning = returns.partition("<ul>")[0]
    if "<li >" not in returns and not re.search(
        r"(selected|available)\s+(result\s+)?fields", beginning, re.IGNORECASE
    ):
        return fields
    for level, item, above in list_items(returns):
        group = re.match(r"\s*(?:<p>)?(Primary|Secondary)", above)
        name = re.match(r"\s*(?:<p>)?\s*<b>(\w+)</b>\s*-(.*)", item, re.DOTALL)
        if not name or level != (2 if group else 1):
            continue
        summary, end, text = re.split(r"(</p>|(?=<ul>)|$)", name[2], maxsplit=1)
        reference = re.search(
            r"<p>\s*This field references objects returned by\s*<a [^>]*>([^<]+)</a>.*?</p>",
            text,
            re.DOTALL,
        )
        description: dict[str, Any] = {}
        if group and group[1] == "Secondary":
            description["secondary"] = True
        if reference:
            text = text.replace(reference[0], "")
        lines = [plain(part).strip(" .;,\n") for part in (summary, text)]
        description["text"] = "\n".join(filter(None, lines))
        if reference:
            other = reference[1]
            description["object"] = (
                other if "/" in other else f"services/{module}/{other}"
            )
        fields[name[1]] = description
    return fields


def arguments(text: str) -> dict[str, Any]:
    found = {}
    for name, need, description in re.findall(
        r"<td class='argname'>([^<]+)</td>\s*<td class='(\w+)'>[^<]*</td>\s*<td class='argdesc'>(.*?)</td>\s*</tr>",
        text,
        re.DOTALL,
    ):
        default = re.match(
            r"\s*<p>Default value: <b>(.*?)</b></p>", description, re.DOTALL
        )
        if name not in COMMON_ARGUMENTS:
            found[name] = {
                "required": need == "required",
                "default": html.unescape(default[1]) if default else None,
                "text": plain(description[default.end() if default else 0 :]),
            }
    return found


def read_page(page: str) -> dict[str, dict[str, Any]]:
    """Read the methods of a module, in a form in which changes are easy to see."""
    briefs = dict(
        re.findall(
            r"<td class='name'><a href='#(\w+)'>.*?<td class='brief'>(.*?)</td>",
            page,
            re.DOTALL,
        )
    )
    methods = {}
    for part in re.split(r"<h3 id='\w+'>", page)[1:]:
        name = part.split()[0]
        if not name.startswith("services/"):
            continue
        access = between(part, "<table class='method", "<td class='caption'")
        description = between(
            part, "<td class='description'", "<tbody class='details'>"
        )
        returns = between(part, "<b>Returned&nbsp;value:</b></p>", "</td></tr>")
        need = dict(re.findall(r"(Consumer|Token): <span class='(\w+)'", access))
        scopes = between(access, "Scopes:", "</td>")
        replacement = re.search(
            r"Suggested replacement: <a [^>]*>([^<]+)<", description
        )
        brief = re.sub(r"<span\b.*?</span>", "", briefs[name.split("/")[2]])
        fields = result_fields(name.split("/")[1], returns)
        methods[name] = {
            "brief": plain(brief),
            "beta": "beta-warning" in description,
            "deprecated": (
                {"by": replacement[1] if replacement else None}
                if access.startswith(" deprecated")
                else None
            ),
            "administrative_only": "(administrative)" in access,
            "consumer": need["Consumer"],
            "token": need["Token"],
            "scopes": sorted(re.findall(r"<span class='(?!ignored)\w+'>(\w+)", scopes)),
            "arguments": arguments(part),
            "fields": fields,
        }
        if not fields:
            methods[name]["returns"] = plain(returns)
    return methods


def write(file: Path, data: Any) -> None:
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


def main() -> None:
    start = get_page(MOTHER_SERVER)
    names = sorted(set(re.findall(r"/developers/api/services/(\w+)/", start)))
    modules = {
        name: read_page(get_page(MOTHER_SERVER, f"services/{name}/")) for name in names
    }
    for module, only_here in ONLY_ON_OTHER_SERVER.items():
        page = read_page(get_page(OTHER_SERVER, f"services/{module}/"))
        for short in only_here:
            name = f"services/{module}/{short}"
            if name not in modules.setdefault(module, {}):
                modules[module][name] = {"server": OTHER_SERVER} | page[name]

    for old in (REFERENCE / "methods").glob("*.json"):
        old.unlink()
    for module, methods in modules.items():
        write(REFERENCE / "methods" / f"{module}.json", dict(sorted(methods.items())))
    version = re.search(r"USOS API ver\. ([\w.-]+)", start)
    write(
        REFERENCE / "source.json",
        {
            "server": MOTHER_SERVER,
            "version": version[1] if version else None,
            "date": datetime.date.today().isoformat(),
        },
    )
    print(sum(map(len, modules.values())), "methods")


if __name__ == "__main__":
    main()
