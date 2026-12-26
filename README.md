# usos-api

[![PyPI](https://img.shields.io/pypi/v/usos-api)](https://pypi.org/project/usos-api/)
[![Tests](https://github.com/Antoni-Czaplicki/usos-api/actions/workflows/test.yml/badge.svg)](https://github.com/Antoni-Czaplicki/usos-api/actions/workflows/test.yml)

An asynchronous Python client for the [USOS API](https://apps.usos.edu.pl/developers/api/), through which Polish
universities share courses, grades, timetables, exams and other data from USOS.

[Documentation](https://usos-api.readthedocs.io) ·
[Examples](https://usos-api.readthedocs.io/en/latest/examples.html) ·
[Changelog](https://github.com/Antoni-Czaplicki/usos-api/blob/master/CHANGELOG.md)

```bash
pip install usos-api
```

```python
import asyncio

from usos_api import USOSClient


async def main():
    async with USOSClient(
        "https://apps.usos.pwr.edu.pl/", "consumer key", "consumer secret"
    ) as client:
        client.set_scopes(["offline_access", "studies", "grades"])
        print("Open this address:", await client.get_authorization_url())
        await client.authorize(input("PIN: "))

        for activity in await client.timetable_service.get_user_timetable(days=3):
            print(activity.start_time, activity.name.pl)

        for grade in await client.grade_service.get_latest_grades(
            days=30, fields=["value_symbol", "course_edition[course_name]"]
        ):
            print(grade.course_edition.course_name.pl, grade.value_symbol)


asyncio.run(main())
```

You need Python 3.10 or newer and a consumer key from your university.
[Getting started](https://usos-api.readthedocs.io/en/latest/quickstart.html) shows where to get one.

## What you can use

There are functions for 450 methods of the USOS API, with typed results:

| | |
| --- | --- |
| Studies | courses, terms, timetables, grades, exams, course tests, attendance, registrations, theses, exchanges |
| University | people, faculties, buildings and rooms, academic calendar, news, dormitories |
| Messages | USOSmail, meetings, notifications about new grades |
| Personal matters | payments, student cards, documents |

Other methods can be called by name: `await client.call("module/method", ...)`. The documentation has
[the full list](https://usos-api.readthedocs.io/en/latest/coverage.html).

The library works with the servers of all universities that use USOS. They run
[different versions](https://usos-api.readthedocs.io/en/latest/universities.html), so some lack a few methods.

Before version 1.0 a new second number (0.5 → 0.6) can change existing functions. The changelog says what to update.

## Contributing

[CONTRIBUTING.md](https://github.com/Antoni-Czaplicki/usos-api/blob/master/CONTRIBUTING.md) explains how to run the
tests, add a method and make a release.

## License

[MIT](https://github.com/Antoni-Czaplicki/usos-api/blob/master/LICENSE)
