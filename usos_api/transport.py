"""What every request has in common: the address, the time limit and the errors."""

import asyncio
import ssl
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from ipaddress import ip_address
from typing import Any
from urllib.parse import urlsplit

import aiohttp
import certifi

from .exceptions import ConnectionFailedException

#: The time in seconds after which a request is given up, unless the client gets another value.
DEFAULT_TIMEOUT = 300.0


def check_base_address(address: str) -> str:
    """
    Check the address of a USOS API server and write it with a slash at the end.

    The access token travels in the headers, so the address has to start with ``https://``. Only a server on the same
    computer may be used without encryption.

    :param address: The base address of the USOS API.
    :return: The address with one slash at the end.
    :raises ValueError: If the address is not a full address or is not encrypted.
    """
    parts = urlsplit(address)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError(
            f"{address!r} is not the address of a USOS API server. It should look like https://apps.usos.edu.pl/."
        )
    if parts.scheme == "http" and not _is_this_computer(parts.hostname):
        raise ValueError(
            f"{address!r} is not encrypted. Use the address that starts with https://. "
            "Addresses with http:// are allowed only for localhost."
        )
    return address.rstrip("/") + "/"


def _is_this_computer(host: str) -> bool:
    if host == "localhost" or host.endswith(".localhost"):
        return True
    try:
        return ip_address(host).is_loopback
    except ValueError:
        return False


def new_ssl_context() -> ssl.SSLContext:
    """
    Make the settings for checking the certificates of servers.

    The authorities of the computer are accepted (also those from ``SSL_CERT_FILE`` and ``SSL_CERT_DIR``) and in
    addition the list of ``certifi``: the list of macOS, which some builds of Python use, lacks authorities of several
    USOS API servers.
    """
    context = ssl.create_default_context()
    context.load_verify_locations(cafile=certifi.where())
    return context


def check_ssl_context(context: ssl.SSLContext | None) -> ssl.SSLContext:
    """
    Return the given SSL context, or a new one in place of ``None``.

    :raises TypeError: If it is something else. For aiohttp ``False`` would mean not to check certificates at all.
    """
    if context is None:
        return new_ssl_context()
    if not isinstance(context, ssl.SSLContext):
        raise TypeError(f"ssl_context has to be an ssl.SSLContext, not {context!r}.")
    return context


def new_session(
    trust_env: bool, timeout: float | None, ssl_context: ssl.SSLContext
) -> aiohttp.ClientSession:
    """Open a session in which every request has the same time limit and the same check of certificates."""
    return aiohttp.ClientSession(
        connector=aiohttp.TCPConnector(ssl=ssl_context),
        trust_env=trust_env,
        timeout=aiohttp.ClientTimeout(total=timeout),
    )


@asynccontextmanager
async def send(
    session: aiohttp.ClientSession, http_method: str, url: Any, **kwargs: Any
) -> AsyncIterator[aiohttp.ClientResponse]:
    """
    Send one request. It is not repeated when it fails.

    :raises ConnectionFailedException: If there is no complete answer.
    """
    # Without the part before "@", which could be a password.
    server = urlsplit(str(url)).netloc.rpartition("@")[2]
    try:
        async with session.request(http_method, url, **kwargs) as response:
            yield response
    except asyncio.TimeoutError as error:
        raise ConnectionFailedException(
            f"{server} did not answer in time (the limit is {session.timeout.total} s)."
        ) from error
    except (aiohttp.ClientError, OSError) as error:
        message = (
            f"The connection to {server} failed: {str(error) or type(error).__name__}"
        )
        if isinstance(error, aiohttp.ClientConnectorCertificateError):
            message += (
                " How certificates are checked: "
                "https://usos-api.readthedocs.io/en/latest/quickstart.html#certificates"
            )
        raise ConnectionFailedException(message) from error
