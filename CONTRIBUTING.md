# Contributing

You need [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
uv run black . && uv run ruff check . && uv run mypy
uv run scripts/reference.py check   # compares the code with the saved reference of the USOS API
```

The tests need no key and send nothing to USOS.

[How the library is built](https://usos-api.readthedocs.io/en/latest/design.html) explains the structure of the code and
how to add a method.

Never put answers with the data of real people in an issue, a test or a commit.

## Documentation

```bash
uv run --group docs sphinx-build docs docs/_build
```

The pages of the services and the models are made from the code during the build. `coverage.rst`, `installations.rst` and
`unconfirmed-types.rst` come from `uv run scripts/reference.py docs`.

## Release

1. Set `version` in `pyproject.toml`, run `uv lock`, and write the date next to the version in `CHANGELOG.md`.
2. Merge this to `master`.
3. `git tag 0.6.0 && git push origin 0.6.0`. The tag is the version without a "v".

The tag starts the [Publish](.github/workflows/publish.yml) workflow. It stops if the tag, the version and the changelog
do not agree. Otherwise it runs the tests, publishes to PyPI and makes the release on GitHub.
