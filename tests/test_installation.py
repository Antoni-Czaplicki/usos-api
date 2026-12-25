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
    assert client.installation is None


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
    async with USOSClient(
        older_server.base_url,
        CONSUMER_KEY,
        CONSUMER_SECRET,
        installation=installation,
    ) as client:
        with pytest.raises(MethodNotAvailableException):
            await client.connection.get("services/committees/committee")


async def test_description_by_hand(anonymous, usos):
    """A description without a list of methods must not block anything."""
    anonymous.connection.installation = Installation(usos.base_url, version="8.0")
    assert anonymous.installation.has_method("terms/term") is None
    usos.answer("services/terms/term", {"id": "2026-Z"})
    assert (await anonymous.term_service.get_term("2026-Z")).id == "2026-Z"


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
                "base_url": "https://usos.example/",
                "version": None,
                "institution_name": {"pl": "Uczelnia", "en": "University"},
                "contact_emails": [],
            }
        ],
    )

    [server] = await anonymous.api_server_service.get_installations()

    assert server == Installation("https://usos.example/", name="University")
