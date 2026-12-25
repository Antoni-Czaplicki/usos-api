"""What every request has in common: the address, the time limit and the errors."""

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from ipaddress import ip_address
from typing import Any
from urllib.parse import urlsplit

import aiohttp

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


def new_session(trust_env: bool, timeout: float | None) -> aiohttp.ClientSession:
    """Open a session in which every request has the same time limit."""
    return aiohttp.ClientSession(
        trust_env=trust_env, timeout=aiohttp.ClientTimeout(total=timeout)
    )


@asynccontextmanager
async def send(
    session: aiohttp.ClientSession, http_method: str, url: Any, **kwargs: Any
) -> AsyncIterator[aiohttp.ClientResponse]:
    """
    Send one request. It is not repeated when it fails.

    :raises ConnectionFailedException: If there is no complete answer.
    """
    server = urlsplit(str(url)).netloc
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
                " Your Python may have an old list of certificate authorities, see "
                "https://usos-api.readthedocs.io/en/latest/quickstart.html#certificates"
            )
        raise ConnectionFailedException(message) from error
