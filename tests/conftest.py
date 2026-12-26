"""A local stand-in for a USOS API server.

It checks the OAuth 1.0a signature of every call the way the real server does and
answers with what the test has prepared. No test talks to a real server and all
people, courses and grades in the tests are made up.
"""

from collections.abc import AsyncIterator
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import parse_qsl

import pytest
from aiohttp import web
from aiohttp.test_utils import TestServer
from oauthlib.oauth1.rfc5849 import signature

from usos_api import USOSClient

CONSUMER_KEY = "consumer-key"
CONSUMER_SECRET = "consumer-secret"
TOKEN = "access-token"
TOKEN_SECRET = "access-token-secret"
REQUEST_TOKEN = "request-token"
REQUEST_TOKEN_SECRET = "request-token-secret"

SECRETS = {
    None: "",
    TOKEN: TOKEN_SECRET,
    REQUEST_TOKEN: REQUEST_TOKEN_SECRET,
}


@dataclass
class Call:
    method: str
    service: str
    params: dict[str, str]
    token: str | None
    oauth: dict[str, str]
    files: dict[str, tuple[str, bytes]] = field(default_factory=dict)


@dataclass
class FakeUSOS:
    base_url: str = ""
    calls: list[Call] = field(default_factory=list)
    answers: dict[str, tuple[int, Any]] = field(default_factory=dict)

    def answer(self, service: str, body: Any, status: int = 200) -> None:
        self.answers[service] = (status, body)

    @property
    def last(self) -> Call:
        return self.calls[-1]

    async def handle(self, request: web.Request) -> web.Response:
        files = {}
        if request.content_type == "multipart/form-data":
            body = ""  # OAuth does not sign it
            for name, part in (await request.post()).items():
                files[name] = (part.filename, part.file.read())
        else:
            body = await request.text()
        sent = signature.collect_parameters(
            uri_query=request.rel_url.raw_query_string,
            body=body,
            headers=dict(request.headers),
            exclude_oauth_signature=False,
            with_realm=False,
        )
        oauth = {k: v for k, v in sent if k.startswith("oauth_")}
        unsigned = [(k, v) for k, v in sent if k != "oauth_signature"]
        base_string = signature.signature_base_string(
            request.method,
            f"{self.base_url}{request.path[1:]}",
            signature.normalize_parameters(unsigned),
        )
        token = oauth.get("oauth_token")
        expected = signature.sign_hmac_sha1(
            base_string, CONSUMER_SECRET, SECRETS.get(token, "?")
        )
        if oauth.get("oauth_signature") != expected:
            return web.json_response({"message": "Invalid signature."}, status=401)

        params = dict(
            parse_qsl(request.rel_url.raw_query_string, keep_blank_values=True)
            + parse_qsl(body, keep_blank_values=True)
        )
        service = request.path[1:]
        self.calls.append(Call(request.method, service, params, token, oauth, files))
        status, answer = self.answers.get(service, (404, ""))
        if isinstance(answer, str):
            return web.Response(text=answer, status=status, content_type="text/html")
        return web.json_response(answer, status=status)


@pytest.fixture
async def usos() -> AsyncIterator[FakeUSOS]:
    fake = FakeUSOS()
    app = web.Application()
    app.router.add_route("*", "/{service:.*}", fake.handle)
    async with TestServer(app) as server:
        fake.base_url = str(server.make_url("/"))
        yield fake


@pytest.fixture
async def anonymous(usos: FakeUSOS) -> AsyncIterator[USOSClient]:
    """A client without an access token."""
    async with USOSClient(usos.base_url, CONSUMER_KEY, CONSUMER_SECRET) as client:
        yield client


@pytest.fixture
async def client(anonymous: USOSClient) -> USOSClient:
    """A client with an access token."""
    anonymous.load_access_token(TOKEN, TOKEN_SECRET)
    return anonymous
