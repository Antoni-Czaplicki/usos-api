import pytest

from usos_api import (
    FieldNotAvailableException,
    Installation,
    MethodNotAvailableException,
    USOSAPIException,
    USOSClient,
)

from .conftest import CONSUMER_KEY, CONSUMER_SECRET


@pytest.fixture
def older_server(usos):
    """A server without the committees module."""
    usos.answer(
        "services/apisrv/installation",
        {
            "institution_name": {"pl": "Uczelnia", "en": "University"},
            "machine_version": "7.3.1.0-1",
        },
    )
    usos.answer(
        "services/apiref/method_index",
        [
            {"name": f"services/{name}", "brief_description": ""}
            for name in ("apisrv/installation", "apiref/method_index", "terms/term")
        ],
    )
    return usos


async def test_nothing_is_detected_by_itself(client, usos):
    usos.answer("services/terms/term", {"id": "2026-Z"})
    await client.term_service.get_term("2026-Z")
    assert len(usos.calls) == 1
    assert client.installation == Installation(usos.base_url)
    assert client.installation.has_method("terms/term") is None


async def test_missing_method_without_a_description(client, usos):
    with pytest.raises(MethodNotAvailableException) as error:
        await client.call("committees/committee", id="1")
    assert str(error.value) == (
        f"services/committees/committee is not available on {usos.base_url}."
    )
    assert error.value.status == 404
    assert error.value.method == "services/committees/committee"


async def test_missing_method_after_detection(anonymous, older_server):
    installation = await anonymous.detect_installation()
    assert installation.version == "7.3.1.0-1"
    assert installation.has_method("terms/term") is True
    assert installation.has_method("services/committees/committee") is False
    requests = len(older_server.calls)
    with pytest.raises(MethodNotAvailableException) as error:
        await anonymous.call("committees/committee", id="1")
    assert "(University, version 7.3.1.0-1)" in str(error.value)
    assert len(older_server.calls) == requests


async def test_saved_description(anonymous, older_server, tmp_path):
    file = tmp_path / "usos.json"
    (await anonymous.detect_installation()).save(file)
    installation = Installation.load(file)
    assert installation == anonymous.installation
    async with USOSClient(installation, CONSUMER_KEY, CONSUMER_SECRET) as client:
        assert client.connection.base_address == older_server.base_url
        assert client.connection.auth_manager.base_address == older_server.base_url
        with pytest.raises(MethodNotAvailableException):
            await client.connection.get("services/committees/committee")


async def test_description_by_hand(anonymous, usos):
    """A description without a list of methods must not block anything."""
    anonymous.connection.installation = Installation(usos.base_url, version="8.0")
    assert anonymous.installation.version == "8.0"
    assert anonymous.installation.has_method("terms/term") is None
    usos.answer("services/terms/term", {"id": "2026-Z"})
    assert (await anonymous.term_service.get_term("2026-Z")).id == "2026-Z"


def test_the_address_and_the_description_cannot_disagree():
    client = USOSClient("https://usos.example", "key", "secret")
    client.connection.installation = Installation("https://usos.example/", "Uczelnia")
    assert client.installation.name == "Uczelnia"
    with pytest.raises(ValueError, match="https://other.example/.*https://usos.exampl"):
        client.connection.installation = Installation("https://other.example/")
    with pytest.raises(AttributeError):
        client.connection.base_address = "https://other.example/"
    assert client.connection.base_address == "https://usos.example/"


def test_descriptions_have_a_checked_address(tmp_path):
    assert Installation("https://usos.example").base_url == "https://usos.example/"
    with pytest.raises(ValueError, match="not encrypted"):
        Installation("http://usos.example/")
    file = tmp_path / "old.json"
    file.write_text(
        '{"base_url": "http://usos.example/", "name": null, "version": null, "methods": null}'
    )
    with pytest.raises(ValueError, match="not encrypted"):
        Installation.load(file)


async def test_missing_field(client, usos):
    usos.answer(
        "services/crstests/test",
        {
            "message": "Field 'colour' does not exist.",
            "error": "field_not_found",
            "field_name": "colour",
        },
        status=400,
    )
    with pytest.raises(FieldNotAvailableException, match="has no field 'colour'") as e:
        await client.call("crstests/test", fields=["id", "colour"])
    assert e.value.field == "colour"
    assert e.value.status == 400
    assert usos.base_url in str(e.value)


async def test_objects_that_do_not_exist_are_another_error(client, usos):
    usos.answer(
        "services/terms/term",
        {"message": "Object not found.", "error": "object_not_found"},
        status=400,
    )
    with pytest.raises(USOSAPIException) as error:
        await client.term_service.get_term("NOPE")
    assert type(error.value) is USOSAPIException


async def test_list_of_all_servers(anonymous, usos):
    usos.answer(
        "services/apisrv/installations",
        [
            {
                "base_url": "http://usos.example/",
                "version": None,
                "institution_name": {"pl": "Uczelnia", "en": "University"},
                "contact_emails": [],
            }
        ],
    )

    [server] = await anonymous.api_server_service.get_installations()

    assert server == Installation("https://usos.example/", name="University")
    client = USOSClient(server, "key", "secret")
    assert client.connection.base_address == "https://usos.example/"
