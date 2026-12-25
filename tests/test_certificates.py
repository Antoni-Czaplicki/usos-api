"""Which servers the library trusts. The servers of these tests run on this computer."""

import logging
import ssl

import pytest
import trustme
from aiohttp import web
from aiohttp.test_utils import TestServer

from usos_api import ConnectionFailedException, USOSClient
from usos_api.auth import AuthManager
from usos_api.connection import USOSAPIConnection
from usos_api.transport import new_ssl_context


@pytest.fixture(scope="module")
def authority():
    return trustme.CA(organization_name="Test University")


@pytest.fixture
def computer(monkeypatch, tmp_path):
    """Let the computer know only the given authorities, whatever is installed on the real one."""
    (tmp_path / "certs").mkdir()
    file = tmp_path / "authorities.pem"
    monkeypatch.setenv("SSL_CERT_DIR", str(tmp_path / "certs"))
    monkeypatch.setenv("SSL_CERT_FILE", str(file))

    def knows(*authorities):
        file.write_bytes(b"".join(a.cert_pem.bytes() for a in authorities))

    knows()
    return knows


@pytest.fixture
async def serve():
    servers = []

    async def start(certificate: trustme.LeafCert | trustme.CA) -> str:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        if isinstance(certificate, trustme.CA):  # a certificate signed by itself
            pem = certificate.private_key_pem.bytes() + certificate.cert_pem.bytes()
            with trustme.Blob(pem).tempfile() as file:
                context.load_cert_chain(file)
        else:
            certificate.configure_cert(context)
        app = web.Application()
        app.router.add_get(
            "/services/apisrv/now", lambda request: web.json_response("now")
        )
        server = TestServer(app, host="localhost", scheme="https")
        await server.start_server(ssl=context)
        servers.append(server)
        return f"https://localhost:{server.port}/"

    yield start
    for server in servers:
        await server.close()


def names(context: ssl.SSLContext) -> set[str]:
    return {
        value
        for certificate in context.get_ca_certs()
        for part in certificate["subject"]
        for key, value in part
        if key in ("commonName", "organizationName")
    }


def test_certificates_and_host_names_are_checked():
    context = new_ssl_context()
    assert context.verify_mode is ssl.CERT_REQUIRED
    assert context.check_hostname is True


def test_authorities_of_the_computer_and_of_certifi(computer, authority):
    computer(authority)
    assert names(ssl.create_default_context()) == {"Test University"}
    known = names(new_ssl_context())
    assert "Test University" in known
    # It signs the certificates of many Polish universities, and the list of macOS lacks it.
    assert "HARICA TLS RSA Root CA 2021" in known


async def test_server_with_an_authority_of_the_computer(computer, authority, serve):
    computer(authority)
    address = await serve(authority.issue_cert("localhost"))
    async with USOSClient(address, "key", "secret") as client:
        assert await client.test_connection() is True


async def test_other_certificates_are_refused(computer, authority, serve, caplog):
    computer(authority)
    stranger = trustme.CA()
    for certificate, reason in (
        (stranger, "self-signed certificate"),
        (stranger.issue_cert("localhost"), "CERTIFICATE_VERIFY_FAILED"),
        (authority.issue_cert("other.example"), "Hostname mismatch"),
    ):
        caplog.clear()
        address = await serve(certificate)
        async with USOSClient(address, "key", "secret") as client:
            assert await client.test_connection() is False
            assert reason in caplog.text
            assert "#certificates" in caplog.text
            for call in (
                client.connection.post("services/apisrv/now"),
                client.get_authorization_url(),
            ):
                with pytest.raises(ConnectionFailedException, match=reason):
                    await call


async def test_own_ssl_context(computer, authority, serve):
    address = await serve(authority.issue_cert("localhost"))
    context = ssl.create_default_context()
    authority.configure_trust(context)
    async with USOSClient(address, "key", "secret", ssl_context=context) as client:
        assert client.connection.ssl_context is context
        assert client.connection.auth_manager.ssl_context is context
        assert await client.test_connection() is True
    async with USOSClient(address, "key", "secret") as client:
        assert await client.test_connection() is False


@pytest.mark.parametrize("made", [USOSClient, USOSAPIConnection, AuthManager])
@pytest.mark.parametrize("wrong", [False, True, "ca.pem"])
def test_only_an_ssl_context_is_accepted(made, wrong):
    with pytest.raises(TypeError, match="ssl.SSLContext"):
        made("https://usos.example/", "key", "secret", ssl_context=wrong)


async def test_failed_connection_test_is_logged_without_secrets(client, caplog):
    # The stand-in for the server refuses calls without a signature.
    assert await client.test_connection() is False
    [record] = caplog.records
    assert record.levelno == logging.WARNING
    assert "answered with HTTP 401" in record.getMessage()

    caplog.clear()
    address = "https://someone:password@localhost:1/"
    async with USOSClient(address, "my-key", "my-secret") as other:
        assert await other.test_connection() is False
    [record] = caplog.records
    assert "The connection to localhost:1 failed" in record.getMessage()
    for secret in ("someone", "password", "my-key", "my-secret"):
        assert secret not in caplog.text
