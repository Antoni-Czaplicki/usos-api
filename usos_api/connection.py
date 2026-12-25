import json
from typing import Any
from urllib.parse import urlencode, urlparse

import aiohttp
from yarl import URL

from .auth import AuthManager
from .encoding import encode_params
from .exceptions import (
    MethodNotAvailableException,
    USOSAPIException,
    error_from_response,
)
from .installation import Installation
from .logger import get_logger

_LOGGER = get_logger("usos-api")
_DOWNLOAD_LOGGER = get_logger("usos-api-download")


class USOSAPIConnection:
    """
    A connection to the USOS API.
    """

    def __init__(
        self,
        api_base_address: str,
        consumer_key: str,
        consumer_secret: str,
        trust_env: bool = False,
    ):
        """
        Initialize the USOS API connection.

        :param api_base_address: The base address of the USOS API.
        :param consumer_key: Consumer key obtained from the USOS API.
        :param consumer_secret: Consumer secret obtained from the USOS API.
        :param trust_env: Whether to trust the environment variables for the connection, see https://docs.aiohttp.org/en/stable/client_reference.html#aiohttp.ClientSession for more information.
        """
        self.base_address = api_base_address.rstrip("/") + "/"
        self.auth_manager = AuthManager(
            self.base_address, consumer_key, consumer_secret, trust_env
        )
        self.installation: Installation | None = None
        self._session: aiohttp.ClientSession | None = None
        self.trust_env = trust_env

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

    async def open(self) -> None:
        """
        Open the connection.
        """
        self._session = aiohttp.ClientSession(trust_env=self.trust_env)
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
        Test the connection to the USOS API.
        :return: True if the connection is successful, False otherwise.
        """
        url = f"{self.base_address}services/apisrv/now"
        async with self._open_session.get(url) as response:
            return response.status == 200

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
        async with self._open_session.get(
            URL(url, encoded=True), headers=headers
        ) as response:
            await self._handle_response_errors(response, service)
            return await response.json()

    async def post(self, service: str, **kwargs: Any) -> Any:
        """
        Perform a POST request to the USOS API.

        From the USOS API documentation:
        You may call all the services with GET or POST methods (POST preferred).

        :param service: The service to call.
        :param kwargs: The parameters to pass.
        :return: The response data.
        """
        body = await self._post(service, kwargs)
        try:
            return json.loads(body)
        except ValueError:
            raise USOSAPIException(
                f"The answer of {service} is not JSON, use download() to get it."
            ) from None

    async def download(self, service: str, **kwargs: Any) -> bytes:
        """
        Call a method that answers with a file, for example a calendar or a photo.

        :param service: The service to call.
        :param kwargs: The parameters to pass.
        :return: The content of the file.
        """
        return await self._post(service, kwargs)

    async def _post(self, service: str, params: dict[str, Any]) -> bytes:
        self._check_method(service)
        url, headers, body = self.auth_manager.sign_request(
            f"{self.base_address}{service}",
            http_method="POST",
            body=encode_params(params),
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        async with self._open_session.post(url, data=body, headers=headers) as response:
            await self._handle_response_errors(response, service)
            return await response.read()

    def _check_method(self, service: str) -> None:
        """
        Refuse a method that the server is known not to have.
        """
        if self.installation and self.installation.has_method(service) is False:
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
                str(self.installation or self.base_address),
            )
