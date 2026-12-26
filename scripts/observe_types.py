"""
Look which types the fields have in public answers of two servers.

The reference does not give a type for every field. This script calls methods that need no key for a few courses,
buildings, faculties and so on, and saves the *types* of the values in ``reference/observed.json``. The values
themselves are not saved.

    uv run scripts/observe_types.py --cache /tmp/usos-observed
"""

import argparse
import itertools
import json
import re
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path
from typing import Any
from urllib.error import HTTPError

from reference import load
from update_reference import OTHER_SERVER, PAUSE, REFERENCE, SSL_CONTEXT, write

METHODS = load()
SECOND_SERVER = "https://usosapps.uw.edu.pl/"
SAMPLE = 4  # objects per method
# Fields that are about the user of a token, or about other people.
PRIVATE = {"grades", "participants", "passing_status", "staff", "user_groups"}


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


def kind(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, dict):
        return "LangDict" if set(value) == {"pl", "en"} else "object"
    if isinstance(value, str):
        if re.fullmatch(r"\d{4}-\d\d-\d\d", value):
            return "date"
        if re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d(\.\d+)?", value):
            return "datetime"
    return type(value).__name__


class Observer:
    def __init__(self, cache: Path) -> None:
        self.server = OTHER_SERVER
        self.cache = cache
        self.kinds: dict[str, dict[str, set[str]]] = defaultdict(
            lambda: defaultdict(set)
        )

    def call(self, method: str, **params: str) -> Any:
        try:
            return get(self.server, f"services/{method}", self.cache, **params)
        except HTTPError as error:
            if error.code not in (400, 404):
                raise  # leave a server alone that has problems
            answer = error.read().decode()
            print(f"{method} {params.get('fields', '')[:60]}: {answer[:200]}")
            if '"object_' in answer:
                raise LookupError(method) from None
            return None

    def note(self, name: str, answer: Any) -> None:
        """Note the types of an object, and of the objects in it.

        ``name`` is the method that describes it, or ``method.field`` for an object without a method.
        """
        if isinstance(answer, list):
            for item in answer:
                self.note(name, item)
        if not isinstance(answer, dict):
            return
        fields = METHODS[name]["fields"] if name in METHODS else {}
        for key, value in answer.items():
            if fields and key not in fields or not key.isidentifier():
                continue
            found = kind(value)
            if found:
                self.kinds[name][key].add(found)
            described_by = fields.get(key, {}).get("object")
            if described_by in METHODS:
                self.note(described_by, value)
            elif not described_by and found in ("object", "list"):
                self.note(f"{name}.{key}", value)

    def objects(
        self, method: str, all_params: Iterable[dict[str, str]], fields: str = ""
    ) -> list[Any]:
        """Get a few objects with all fields that need no token."""
        full = f"services/{method}"
        names = fields.split() or [
            f for f in METHODS[full]["fields"] if f not in PRIVATE
        ]
        found = []
        for params in itertools.islice(all_params, SAMPLE):
            try:
                answer = self.call(method, **params, fields="|".join(names))
            except LookupError:
                continue
            if answer is None:  # some field is not public: find the ones that are
                parts = {f: self.call(method, **params, fields=f) for f in names}
                names = [f for f, part in parts.items() if part is not None]
                answer = {
                    k: v for part in parts.values() for k, v in (part or {}).items()
                }
            if not names:
                break
            self.note(full, answer)
            found.append(answer)
        return found

    def index(self, method: str, described_by: str, **params: str) -> list[Any]:
        """Get a list of objects that are described by another method."""
        answer = self.call(method, **params) or []
        items = list(answer.values()) if isinstance(answer, dict) else answer
        self.note(f"services/{described_by}", items)
        return [item for item in items if item]


def observe_faculties(o: Observer, ids: list[str]) -> None:
    o.objects(
        "fac/faculty",
        ({"fac_id": i} for i in ids),
        fields="id name profile_url homepage_url phone_numbers phone_numbers2 postal_address email is_public"
        " stats[course_count|programme_count|staff_count|subfaculty_count|public_subfaculty_count]"
        " path[id|name|profile_url] static_map_urls[100x100] logo_urls[100x100] cover_urls[screen]"
        " pdf_factsheet_url",
    )


def observe_grade_types(o: Observer) -> None:
    types = o.index("grades/grade_type_index", "grades/grade_type")
    o.objects("grades/grade_type", ({"grade_type_id": str(t["id"])} for t in types))
    o.objects(
        "examrep2/grade_type",
        ({"grade_type_id": str(t["id"])} for t in types),
        fields="id name values[symbol|name|order_key|passes|decimal_value]",
    )


def observe_second_server(o: Observer) -> None:
    """Look only at what the first server leaves empty, for example the phone numbers of faculties."""
    observe_grade_types(o)
    found = o.call("fac/search", lang="pl", query="wydział", num="8")
    observe_faculties(o, [str(item["id"]) for item in found["items"]])


def observe(o: Observer) -> None:
    buildings = o.index("geo/building_index", "geo/building2")
    details = o.objects(
        "geo/building2", ({"building_id": b["id"]} for b in buildings if b["id"])
    )
    rooms = [room for building in details for room in building.get("rooms") or []]
    o.objects("geo/room", ({"room_id": str(room["id"])} for room in rooms[::20]))

    found = o.call("courses/search", lang="pl", name="analiza", num="10")
    ids = [item["course_id"] for item in found["items"]]
    # courses/course2 with all of its fields makes the server fail, so it is left out.
    courses = o.objects("courses/course", ({"course_id": i} for i in ids))
    editions = [
        {"course_id": course["id"], "term_id": course["terms"][0]["id"]}
        for course in courses
        if course.get("terms")
    ]
    o.objects("courses/course_edition", editions)
    units = [
        str(unit["id"])
        for edition in o.objects("courses/course_edition2", editions)
        for unit in edition.get("course_units") or []
    ]
    details = o.objects("courses/unit", ({"unit_id": i} for i in units))
    o.objects("courses/course_unit", ({"course_unit_id": i} for i in units))
    groups = [group for unit in details for group in unit.get("groups") or []]
    o.objects(
        "groups/group",
        (
            {
                "course_unit_id": str(g["course_unit_id"]),
                "group_number": str(g["group_number"]),
            }
            for g in groups
        ),
    )

    faculties = {str(course["fac_id"]) for course in courses if course.get("fac_id")}
    observe_faculties(o, sorted(faculties))

    found = o.call("progs/search", lang="pl", query="informatyka", num="10")
    programmes = [str(item["programme"]["id"]) for item in found["items"]]
    o.objects("progs/programme", ({"programme_id": i} for i in programmes))

    observe_grade_types(o)

    o.index("terms/terms_index", "terms/term")
    o.index("committees/committees_index", "committees/committee")
    o.index("users/employment_groups_index", "users/employment_group")
    o.index("events2/event_types_index", "events2/event_type")
    o.index("housing/dormitory_index", "housing/dormitory")
    o.note(
        "services/apisrv/installation",
        o.call(
            "apisrv/installation",
            fields="|".join(METHODS["services/apisrv/installation"]["fields"]),
        ),
    )

    for name in ("terms/terms", "users/search", "grades/latest", "geo/building"):
        o.note(
            "services/apiref/method",
            o.call(
                "apiref/method",
                name=f"services/{name}",
                fields="name|short_name|description|brief_description|ref_url|auth_options|arguments"
                "|returns|errors|result_fields|beta|deprecated|is_internal",
            ),
        )
    o.note("services/apiref/module", o.call("apiref/module", name="services/tt"))
    o.note("services/apiref/method_index", o.call("apiref/method_index"))
    o.note("services/apiref/scopes", o.call("apiref/scopes"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    options = parser.parse_args()
    observer = Observer(options.cache)
    observe(observer)
    observer.server = SECOND_SERVER
    observe_second_server(observer)
    write(
        REFERENCE / "observed.json",
        {
            method: {name: sorted(kinds) for name, kinds in sorted(fields.items())}
            for method, fields in sorted(observer.kinds.items())
        },
    )
    print(sum(map(len, observer.kinds.values())), "fields")


if __name__ == "__main__":
    main()
