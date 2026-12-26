"""
Save a copy of the public USOS API reference in ``reference/``.

The API describes itself without signing in. This script asks one server for all of its methods and every known
installation for its version and list of methods. It sends one request at a time to a server, waits between requests
and keeps the raw answers in a cache folder, so a second run asks only for what is missing.

    uv run scripts/update_reference.py --cache /tmp/usos-reference

Look at ``git diff reference/`` afterwards: it shows what has changed since the last copy.
"""

import argparse
import datetime
import html
import json
import re
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from usos_api.transport import new_ssl_context

REFERENCE = Path(__file__).resolve().parents[1] / "reference"
DEFAULT_SERVER = "https://apps.usos.pwr.edu.pl/"
PAUSE = 0.3  # seconds between two requests to the same server
METHOD_FIELDS = (
    "name|description|brief_description|auth_options|arguments|returns|errors"
    "|result_fields|beta|deprecated"
)
# Every method takes these two, and this library always uses JSON.
COMMON_ARGUMENTS = {"format", "callback"}
SSL_CONTEXT = new_ssl_context()


def get(server: str, service: str, cache: Path, **params: str) -> Any:
    """Ask a server without signing the request, or read the answer from the cache."""
    host = re.sub(r"\W+", "_", server.split("//")[1].strip("/"))
    name = "__".join([service.split("/", 1)[1], *params.values()])
    file = cache / host / (re.sub(r"[^\w.-]+", "_", name)[:120] + ".json")
    if file.exists():
        return json.loads(file.read_text())
    url = f"{server}{service}?{urllib.parse.urlencode(params)}"
    request = urllib.request.Request(
        url, headers={"User-Agent": "usos-api-reference-copy"}
    )
    with urllib.request.urlopen(request, timeout=15, context=SSL_CONTEXT) as response:
        text = response.read().decode()
    answer = json.loads(text)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)
    time.sleep(PAUSE)
    return answer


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


def result_fields(method: dict[str, Any]) -> dict[str, Any]:
    """
    Describe the fields of the returned object.

    The type is only given as text. It is the beginning of the description in ``returns``, which the separate list of
    fields leaves out.
    """
    returns = re.sub(r"\s+", " ", method["returns"] or "")
    fields = {}
    for field in method["result_fields"] or []:
        description: dict[str, Any] = {}
        start = re.search(rf"<b>{re.escape(field['name'])}</b> ?- ?", returns)
        rest = returns[start.end() :] if start else ""
        summary = plain(rest.split("</p>")[0].split("<ul>")[0]).rstrip(" .;,")
        text = plain(field["description"]).rstrip(" .;,")
        if not field["is_primary"]:
            description["secondary"] = True
        description["text"] = "\n".join(dict.fromkeys(filter(None, (summary, text))))
        reference = re.search(
            r"references objects returned by <a href='[^']*'>([^<]+)</a>",
            rest.split("<li >")[0],
        )
        if reference:
            name = reference.group(1)
            if "/" not in name:
                name = f"{method['name'].rsplit('/', 1)[0]}/{name}"
            description["object"] = name
        fields[field["name"]] = description
    return fields


def convert(method: dict[str, Any]) -> dict[str, Any]:
    """Keep what matters of a method, in a form in which changes are easy to see."""
    auth = method["auth_options"]
    converted = {
        "brief": plain(method["brief_description"]),
        "beta": bool(method["beta"]),
        "deprecated": (
            {"by": method["deprecated"].get("deprecated_by")}
            if method["deprecated"]
            else None
        ),
        "administrative_only": auth["administrative_only"],
        "consumer": auth["consumer"],
        "token": auth["token"],
        "scopes": sorted(auth["scopes"]),
        "arguments": {
            argument["name"]: {
                "required": argument["is_required"],
                "default": argument["default_value"],
                "type": argument["type"] or None,
                "text": plain(argument["description"]),
            }
            for argument in method["arguments"]
            if argument["name"] not in COMMON_ARGUMENTS
        },
        "fields": result_fields(method),
    }
    if not converted["fields"]:
        converted["returns"] = plain(method["returns"])
    return converted


def describe_installation(base_url: str, cache: Path) -> dict[str, Any] | None:
    """Ask an installation for its version and its methods; None if it does not answer."""
    base_url = base_url.replace("http://", "https://")
    try:
        about = get(base_url, "services/apisrv/installation", cache)
        index = get(base_url, "services/apiref/method_index", cache)
    except (OSError, ValueError):
        return None
    return {
        "base_url": base_url,
        "name": about["institution_name"]["en"],
        "version": about["machine_version"],
        "methods": {method["name"] for method in index},
    }


def write(file: Path, data: Any) -> None:
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server", default=DEFAULT_SERVER)
    parser.add_argument("--cache", type=Path, required=True)
    options = parser.parse_args()

    index = get(options.server, "services/apiref/method_index", options.cache)
    modules: dict[str, dict[str, Any]] = defaultdict(dict)
    for name in sorted(entry["name"] for entry in index):
        method = get(
            options.server,
            "services/apiref/method",
            options.cache,
            name=name,
            fields=METHOD_FIELDS,
        )
        modules[name.split("/")[1]][name] = convert(method)
    for old in (REFERENCE / "methods").glob("*.json"):
        old.unlink()
    for module, methods in modules.items():
        write(REFERENCE / "methods" / f"{module}.json", methods)

    known = {name for methods in modules.values() for name in methods}
    urls = [
        entry["base_url"]
        for entry in get(options.server, "services/apisrv/installations", options.cache)
    ]
    # Different servers may be asked at the same time, each gets two requests.
    with ThreadPoolExecutor(8) as pool:
        answers = list(
            pool.map(lambda url: describe_installation(url, options.cache), urls)
        )
    installations = [
        {
            "base_url": answer["base_url"],
            "name": answer["name"],
            "version": answer["version"],
            "missing": sorted(known - answer["methods"]),
            "additional": len(answer["methods"] - known),
        }
        for answer in answers
        if answer
    ]
    about = get(options.server, "services/apisrv/installation", options.cache)
    write(
        REFERENCE / "installations.json",
        {
            "source": options.server,
            "version": about["machine_version"],
            "date": datetime.date.today().isoformat(),
            "not_answering": sorted(
                url for url, answer in zip(urls, answers, strict=True) if not answer
            ),
            "installations": sorted(installations, key=lambda i: str(i["base_url"])),
        },
    )
    print(f"{len(known)} methods, {len(installations)} of {len(urls)} installations")


if __name__ == "__main__":
    main()
