# usos-api

An asynchronous Python library for the [USOS API](https://apps.usos.edu.pl/developers/api/), which Polish universities
use to give applications access to courses, grades, timetables and more.

```bash
pip install usos-api
```

```python
import asyncio

from usos_api import USOSClient


async def main():
    async with USOSClient("https://apps.usos.pwr.edu.pl/", "consumer key", "consumer secret") as client:
        print(await client.get_authorization_url())  # the user signs in here and gets a PIN
        await client.authorize(input("PIN: "))

        user = await client.user_service.get_user()
        print(user.first_name)

        for activity in await client.timetable_service.get_user_timetable(days=3):
            print(activity.start_time, activity.name)


asyncio.run(main())
```

Get the keys from your university, for example at <https://apps.usos.pwr.edu.pl/developers/>.

- Typed functions for 450 methods, and `client.call("module/method", …)` for all others.
- Checked against the reference of the API: [which methods there are](https://usos-api.readthedocs.io/en/latest/coverage.html)
  and [how the servers of the universities differ](https://usos-api.readthedocs.io/en/latest/installations.html).
- Python 3.10 or newer.

[Documentation](https://usos-api.readthedocs.io) · [Changelog](https://github.com/Antoni-Czaplicki/usos-api/blob/master/CHANGELOG.md)

The version is below 1.0: a new second number (0.5 → 0.6) can change existing functions, and the changelog says how.

## Development

```bash
uv sync
uv run pytest
uv run scripts/reference.py check   # compare the code with the saved reference
```

[How the library is built](https://usos-api.readthedocs.io/en/latest/design.html) describes how to add a method.

### Release

1. Set `version` in `pyproject.toml`, run `uv lock`, and write the date next to the version in `CHANGELOG.md`.
2. Merge this to `master`.
3. `git tag 0.6.0 && git push origin 0.6.0`: the tag is the version without a "v".

The tag starts the [Publish](.github/workflows/publish.yml) workflow. It stops if the tag, the version and the changelog
do not agree, runs the tests, publishes to PyPI and makes the release on GitHub.

## License

[MIT](LICENSE)
