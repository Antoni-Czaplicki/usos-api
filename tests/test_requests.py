import asyncio
import ssl
import stat
from datetime import date, datetime

import aiohttp
import pytest

from usos_api import ConnectionFailedException, USOSAPIException, USOSClient
from usos_api.auth import AuthManager
from usos_api.connection import USOSAPIConnection
from usos_api.transport import send

from .conftest import REQUEST_TOKEN, REQUEST_TOKEN_SECRET, TOKEN, TOKEN_SECRET


@pytest.mark.parametrize(
    ("value", "sent"),
    [
        (True, "true"),
        (False, "false"),
        (["id", "name"], "id|name"),
        (("id", "users[id|email]"), "id|users[id|email]"),
        ([1, 2], "1|2"),
        (date(2026, 10, 1), "2026-10-01"),
        (datetime(2026, 10, 1, 8, 15, 30, 123), "2026-10-01 08:15:30"),
        ({"pl": "Zażółć", "en": "x"}, '{"pl": "Zażółć", "en": "x"}'),
        ("a|b & c", "a|b & c"),
        (7, "7"),
    ],
)
@pytest.mark.parametrize("http_method", ["get", "post"])
async def test_parameters_are_written_the_way_the_reference_asks(
    client, usos, http_method, value, sent
):
    usos.answer("services/x/y", {})
    await getattr(client.connection, http_method)("services/x/y", value=value, no=None)
    assert usos.last.params == {"value": sent}


async def test_get_without_parameters(client, usos):
    usos.answer("services/x/y", {"ok": True})
    assert await client.connection.get("services/x/y") == {"ok": True}


async def test_calls_without_a_token_are_signed_with_the_consumer_key(anonymous, usos):
    usos.answer("services/apiref/scopes", [{"key": "studies"}])
    scopes = await anonymous.api_documentation_service.get_scopes()
    assert scopes[0].key == "studies"
    assert usos.last.token is None


async def test_sign_in(anonymous, usos):
    usos.answer(
        "services/oauth/request_token",
        f"oauth_token={REQUEST_TOKEN}&oauth_token_secret={REQUEST_TOKEN_SECRET}",
    )
    usos.answer(
        "services/oauth/access_token",
        f"oauth_token={TOKEN}&oauth_token_secret={TOKEN_SECRET}",
    )
    usos.answer("services/apisrv/now", "2026-10-01 08:15:30")
    usos.answer("services/oauth/revoke_token", {"success": True})
    anonymous.set_scopes(["studies", "grades"])

    url = await anonymous.get_authorization_url(confirm_user=True)
    assert url.endswith(f"?oauth_token={REQUEST_TOKEN}&interactivity=confirm_user")
    assert usos.last.params["scopes"] == "studies|grades"

    # A request token must not be used for ordinary calls.
    usos.answer("services/apiref/scopes", [])
    await anonymous.api_documentation_service.get_scopes()
    assert usos.last.token is None

    assert await anonymous.authorize("12345") == (TOKEN, TOKEN_SECRET)
    assert usos.last.oauth["oauth_verifier"] == "12345"

    await anonymous.api_documentation_service.get_scopes()
    assert usos.last.token == TOKEN

    await anonymous.connection.auth_manager.logout()
    await anonymous.api_documentation_service.get_scopes()
    assert usos.last.token is None


async def test_error_details(client, usos):
    usos.answer(
        "services/grades/latest",
        {
            "message": "Access to method denied.",
            "error": "method_forbidden",
            "reason": "scope_missing",
            "missing_scopes": ["grades"],
        },
        status=400,
    )
    with pytest.raises(USOSAPIException, match="HTTP 400: Bad request: .*denied") as e:
        await client.connection.post("services/grades/latest")
    assert e.value.status == 400
    assert e.value.error == "method_forbidden"
    assert e.value.reason == "scope_missing"
    assert e.value.details["missing_scopes"] == ["grades"]


async def test_error_without_json(client, usos):
    usos.answer("services/x/y", "<html>" + "x" * 5000, status=500)
    with pytest.raises(USOSAPIException, match="HTTP 500") as e:
        await client.connection.post("services/x/y")
    assert e.value.status == 500
    assert e.value.error is None
    assert e.value.details == {}
    assert len(str(e.value)) < 1000


async def test_expired_token(usos):
    async with USOSClient(usos.base_url, "consumer-key", "wrong") as client:
        client.load_access_token(TOKEN, TOKEN_SECRET)
        with pytest.raises(USOSAPIException, match="HTTP 401: Unauthorized") as e:
            await client.connection.post("services/x/y")
        assert e.value.status == 401


async def test_client_that_is_not_open():
    client = USOSClient("https://usos.example/", "key", "secret")
    client.load_access_token(TOKEN, TOKEN_SECRET)
    with pytest.raises(USOSAPIException, match="open"):
        await client.connection.post("services/x/y")
    with pytest.raises(USOSAPIException, match="open"):
        await client.get_authorization_url()


@pytest.fixture
async def silent_server():
    """The address of a server that accepts connections and never answers."""
    finished = asyncio.Event()

    async def wait(reader, writer):
        await finished.wait()
        writer.close()

    server = await asyncio.start_server(wait, "127.0.0.1", 0)
    yield f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}/"
    finished.set()
    server.close()


@pytest.fixture
async def address_without_a_server():
    server = await asyncio.start_server(lambda reader, writer: None, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    server.close()
    await server.wait_closed()
    return f"http://localhost:{port}/"


async def test_server_that_cannot_be_reached(address_without_a_server):
    async with USOSClient(address_without_a_server, "key", "secret") as client:
        assert await client.connection.test_connection() is False
        client.load_access_token(TOKEN, TOKEN_SECRET)
        for call in (
            client.user_service.get_user(),
            client.connection.get("services/x/y"),
            client.get_authorization_url(),
            client.authorize("12345"),
            client.connection.auth_manager.logout(),
        ):
            with pytest.raises(ConnectionFailedException, match="localhost") as e:
                await call
            assert isinstance(e.value, USOSAPIException)
            assert e.value.status is None
            assert e.value.__cause__ is not None


async def test_server_that_does_not_answer_in_time(silent_server):
    async with USOSClient(silent_server, "key", "secret", timeout=0.05) as client:
        assert await client.connection.test_connection() is False
        with pytest.raises(ConnectionFailedException, match="0.05 s"):
            await client.connection.post("services/x/y")
        with pytest.raises(ConnectionFailedException, match="0.05 s"):
            await client.get_authorization_url()


async def test_a_failed_request_is_sent_once(client, usos):
    usos.answer("services/x/y", {"message": "Busy."}, status=503)
    with pytest.raises(USOSAPIException, match="Busy"):
        await client.connection.post("services/x/y")
    assert len(usos.calls) == 1


async def test_certificate_that_is_not_accepted():
    key = aiohttp.client_reqrep.ConnectionKey(
        "usos.example", 443, True, True, None, None, None
    )
    error = aiohttp.ClientConnectorCertificateError(key, ssl.SSLError("self-signed"))

    class Session:
        def request(self, *args, **kwargs):
            raise error

    with pytest.raises(ConnectionFailedException, match="self-signed.*#certificates"):
        async with send(Session(), "GET", "https://usos.example/services/x/y"):
            pass


@pytest.mark.parametrize("page", ["<html>Welcome</html>", "", "oauth_token=only"])
async def test_sign_in_at_an_address_that_is_not_usos(anonymous, usos, page):
    usos.answer("services/oauth/request_token", page)
    usos.answer("services/oauth/access_token", page)
    with pytest.raises(USOSAPIException, match="request_token has no token"):
        await anonymous.get_authorization_url()
    with pytest.raises(USOSAPIException, match="access_token has no token"):
        await anonymous.authorize("12345", REQUEST_TOKEN, REQUEST_TOKEN_SECRET)


@pytest.mark.parametrize("http_method", ["get", "post"])
async def test_answer_that_is_not_json(client, usos, http_method):
    usos.answer("services/x/y", "<html>Maintenance</html>")
    with pytest.raises(USOSAPIException, match="services/x/y is not JSON"):
        await getattr(client.connection, http_method)("services/x/y")


@pytest.mark.parametrize(
    "address",
    [
        "http://apps.usos.example/",
        "HTTP://apps.usos.example",
        "http://localhost.usos.example/",
        "http://127.0.0.1.usos.example/",
        "http://localhost@usos.example/",
    ],
)
def test_addresses_without_encryption_are_refused(address):
    for kind in (USOSClient, USOSAPIConnection, AuthManager):
        with pytest.raises(ValueError, match="not encrypted.*https://"):
            kind(address, "key", "secret")


@pytest.mark.parametrize("address", ["apps.usos.example", "", None, "ftp://a.example/"])
def test_addresses_that_are_not_addresses(address):
    with pytest.raises(ValueError, match="is not the address of a USOS API server"):
        USOSClient(address, "key", "secret")


@pytest.mark.parametrize(
    "address",
    [
        "https://apps.usos.example",
        "https://api.usos.example/usosapps/",
        "http://localhost:8080",
        "http://127.0.0.1:8080/",
        "http://[::1]:8080/",
    ],
)
def test_addresses_that_are_accepted(address):
    client = USOSClient(address, "key", "secret")
    assert client.connection.base_address == address.rstrip("/") + "/"


async def test_token_file_is_private(client, tmp_path):
    path = tmp_path / "token.json"
    path.write_text("old")
    path.chmod(0o644)
    await client.save_access_token_to_file(str(path))
    assert stat.S_IMODE(path.stat().st_mode) == 0o600

    other = USOSClient("https://usos.example/", "key", "secret")
    await other.load_access_token_from_file(str(path))
    assert other.connection.auth_manager.get_access_token() == (TOKEN, TOKEN_SECRET)


async def test_call_any_method(client, usos):
    usos.answer("services/tt/student", [{"name": {"en": "Lecture"}}])
    for name in ("tt/student", "services/tt/student"):
        answer = await client.call(
            name, start=date(2026, 10, 1), days=3, fields=["name", "url"], lang=None
        )
        assert answer == [{"name": {"en": "Lecture"}}]
        assert usos.last.params == {
            "start": "2026-10-01",
            "days": "3",
            "fields": "name|url",
        }


async def test_parameter_named_method(client, usos):
    usos.answer("services/attendance/register_attendance", {})
    await client.call("attendance/register_attendance", method="qr")
    assert usos.last.params == {"method": "qr"}


async def test_download(client, usos):
    usos.answer("services/tt/upcoming_ical", "BEGIN:VCALENDAR")
    assert await client.download("tt/upcoming_ical", user_id="1") == b"BEGIN:VCALENDAR"
    with pytest.raises(USOSAPIException, match="tt/upcoming_ical is not JSON"):
        await client.call("tt/upcoming_ical", user_id="1")
