import ssl
from typing import Any
from urllib.parse import urlencode, urlparse

import aiohttp
from yarl import URL

from .auth import AuthManager
from .encoding import encode_params
from .exceptions import (
    ConnectionFailedException,
    MethodNotAvailableException,
    USOSAPIException,
    decode_answer,
    error_from_response,
)
from .installation import Installation
from .logger import get_logger
from .transport import DEFAULT_TIMEOUT, new_session, send

_LOGGER = get_logger("usos-api")
_DOWNLOAD_LOGGER = get_logger("usos-api-download")


class USOSAPIConnection:
    """
    A connection to the USOS API.
    """

    def __init__(
        self,
        api_base_address: str | Installation,
        consumer_key: str,
        consumer_secret: str,
        trust_env: bool = False,
        *,
        timeout: float | None = DEFAULT_TIMEOUT,
        ssl_context: ssl.SSLContext | None = None,
    ):
        """
        Initialize the USOS API connection.

        :param api_base_address: The base address of the USOS API, or the description of the server.
        :param consumer_key: Consumer key obtained from the USOS API.
        :param consumer_secret: Consumer secret obtained from the USOS API.
        :param trust_env: Whether to trust the environment variables for the connection, see https://docs.aiohttp.org/en/stable/client_reference.html#aiohttp.ClientSession for more information.
        :param timeout: The time in seconds after which a request is given up, None for no limit.
        :param ssl_context: Your own settings for checking the certificate of the server. Without them the authorities of the computer and of certifi are accepted.
        """
        self._installation = (
            api_base_address
            if isinstance(api_base_address, Installation)
            else Installation(api_base_address)
        )
        self.auth_manager = AuthManager(
            self.base_address,
            consumer_key,
            consumer_secret,
            trust_env,
            timeout=timeout,
            ssl_context=ssl_context,
        )
        self._session: aiohttp.ClientSession | None = None
        self.trust_env = trust_env
        self.timeout = timeout
        # The same one for both: reading the lists of authorities takes about 15 ms.
        self.ssl_context = self.auth_manager.ssl_context

    async def __aenter__(self) -> "USOSAPIConnection":
        """
        Enter the connection.

        :return: The connection.
        """
        await self.open()
        return self

    async def __aexit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
        """
        Exit the connection.

        :param exc_type: The exception type.
        :param exc_value: The exception value.
        :param traceback: The traceback.
        """
        await self.close()

    @property
    def installation(self) -> Installation:
        """What is known about the server, at least its address."""
        return self._installation

    @installation.setter
    def installation(self, installation: Installation) -> None:
        if installation.base_url != self.base_address:
            raise ValueError(
                f"This is the description of {installation.base_url}, but the client is for {self.base_address}. "
                "Make a new client for another server."
            )
        self._installation = installation

    @property
    def base_address(self) -> str:
        """The base address of the USOS API, with a slash at the end."""
        return self._installation.base_url

    async def open(self) -> None:
        """
        Open the connection.
        """
        self._session = new_session(self.trust_env, self.timeout, self.ssl_context)
        await self.auth_manager.open()

    async def close(self) -> None:
        """
        Close the connection.
        """
        if self._session:
            await self._session.close()
        await self.auth_manager.close()

    async def test_connection(self) -> bool:
        """
        Test the connection to the USOS API. The reason of a failure is logged as a warning.

        :return: True if the server answers, False if it reports an error or cannot be reached.
        """
        url = f"{self.base_address}services/apisrv/now"
        try:
            async with send(self._open_session, "GET", url) as response:
                if response.status == 200:
                    return True
                reason = f"{response.url.host} answered with HTTP {response.status}."
        except ConnectionFailedException as error:
            reason = str(error)
        _LOGGER.warning("The connection test failed. %s", reason)
        return False

    @property
    def _open_session(self) -> aiohttp.ClientSession:
        if self._session is None:
            raise USOSAPIException("The client is not open. Did you forget to open it?")
        return self._session

    async def get(self, service: str, **kwargs: Any) -> Any:
        """
        Perform a GET request to the USOS API.

        From the USOS API documentation:
        You may call all the services with GET or POST methods (POST preferred).

        :param service: The service to call.
        :param kwargs: The parameters to pass.
        :return: The response data.
        """
        self._check_method(service)
        url = f"{self.base_address}{service}"
        params = encode_params(kwargs)
        if params:
            url += ("&" if urlparse(url).query else "?") + urlencode(params)
        url, headers, body = self.auth_manager.sign_request(url)
        # The signature covers the query, so it has to be sent exactly as it was signed.
        async with send(
            self._open_session, "GET", URL(url, encoded=True), headers=headers
        ) as response:
            await self._handle_response_errors(response, service)
            return decode_answer(service, await response.read())

    async def post(self, service: str, **kwargs: Any) -> Any:
        """
        Perform a POST request to the USOS API.

        From the USOS API documentation:
        You may call all the services with GET or POST methods (POST preferred).

        :param service: The service to call.
        :param kwargs: The parameters to pass.
        :return: The response data.
        """
        return decode_answer(service, await self._post(service, kwargs))

    async def download(self, service: str, **kwargs: Any) -> bytes:
        """
        Call a method that answers with a file, for example a calendar or a photo.

        :param service: The service to call.
        :param kwargs: The parameters to pass.
        :return: The content of the file.
        """
        return await self._post(service, kwargs)

    async def upload(self, service: str, data: bytes, **kwargs: Any) -> Any:
        """
        Call a method that takes a file, for example ``mailclient/put_attachment``.

        :param service: The service to call.
        :param data: The content of the file.
        :param kwargs: The other parameters. The server also gets ``filename`` as the name of the file.
        :return: The response data.
        """
        self._check_method(service)
        # OAuth does not sign the body of a form with a file, so the other parameters travel in the signed address.
        url, headers, _ = self.auth_manager.sign_request(
            f"{self.base_address}{service}?{urlencode(encode_params(kwargs))}",
            http_method="POST",
        )
        form = aiohttp.FormData(quote_fields=False)
        form.add_field(
            "data",
            data,
            filename=kwargs.get("filename") or "file",
            content_type="application/octet-stream",
        )
        async with send(
            self._open_session,
            "POST",
            URL(url, encoded=True),
            data=form,
            headers=headers,
        ) as response:
            await self._handle_response_errors(response, service)
            return decode_answer(service, await response.read())

    async def _post(self, service: str, params: dict[str, Any]) -> bytes:
        self._check_method(service)
        url, headers, body = self.auth_manager.sign_request(
            f"{self.base_address}{service}",
            http_method="POST",
            body=encode_params(params),
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        async with send(
            self._open_session, "POST", url, data=body, headers=headers
        ) as response:
            await self._handle_response_errors(response, service)
            return await response.read()

    def _check_method(self, service: str) -> None:
        """
        Refuse a method that the server is known not to have.
        """
        if self.installation.has_method(service) is False:
            raise MethodNotAvailableException(service, str(self.installation))

    async def _handle_response_errors(
        self, response: aiohttp.ClientResponse, service: str
    ) -> None:
        """
        Handle errors in the response.

        :param response: The response to handle.
        :param service: The service that was called.
        :raises USOSAPIException: If an error occurred.
        """
        if response.status != 200:
            raise error_from_response(
                response.status,
                await response.text(),
                service,
                str(self.installation),
            )
