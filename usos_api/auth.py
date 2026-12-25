import ssl
from typing import Any, Literal
from urllib.parse import parse_qsl

import aiohttp
from oauthlib.oauth1 import Client

from .exceptions import USOSAPIException, error_from_response
from .logger import get_logger
from .transport import (
    DEFAULT_TIMEOUT,
    check_base_address,
    check_ssl_context,
    new_session,
    send,
)

_LOGGER = get_logger("AuthManager")


class AuthManager:
    """
    A manager for the USOS API authentication.
    """

    REQUEST_TOKEN_SUFFIX = "services/oauth/request_token"
    AUTHORIZE_SUFFIX = "services/oauth/authorize"
    ACCESS_TOKEN_SUFFIX = "services/oauth/access_token"
    REVOKE_TOKEN_SUFFIX = "services/oauth/revoke_token"
    # List of available scopes can be found at https://apps.usos.edu.pl/developers/api/authorization/#scopes
    SCOPES = "|".join(["offline_access", "studies"])

    def __init__(
        self,
        api_base_address: str,
        consumer_key: str,
        consumer_secret: str,
        trust_env: bool = False,
        *,
        timeout: float | None = DEFAULT_TIMEOUT,
        ssl_context: ssl.SSLContext | None = None,
    ):
        """
        Initialize the authentication manager.

        :param api_base_address: The base address of the USOS API.
        :param consumer_key: Consumer key obtained from the USOS API.
        :param consumer_secret: Consumer secret obtained from the USOS API.
        :param trust_env: Whether to trust the environment variables for the connection, see https://docs.aiohttp.org/en/stable/client_reference.html#aiohttp.ClientSession for more information.
        :param timeout: The time in seconds after which a request is given up, None for no limit.
        :param ssl_context: Your own settings for checking the certificate of the server. Without them the authorities of the computer and of certifi are accepted.
        """
        self.base_address = check_base_address(api_base_address)
        self.consumer_key = consumer_key
        self.consumer_secret = consumer_secret
        self.access_token: str | None = None
        self.access_token_secret: str | None = None
        self._request_token: str | None = None
        self._request_token_secret: str | None = None
        self._session: aiohttp.ClientSession | None = None
        self.trust_env = trust_env
        self.timeout = timeout
        self.ssl_context = check_ssl_context(ssl_context)
        self._oauth_client = Client(consumer_key, consumer_secret)

    async def __aenter__(self) -> "AuthManager":
        """
        Enter the manager.

        :return: The manager.
        """
        await self.open()
        return self

    async def __aexit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
        """
        Exit the manager.

        :param exc_type: The exception type.
        :param exc_value: The exception value.
        :param traceback: The traceback.
        """
        await self.close()

    async def open(self) -> None:
        """
        Open the manager.
        """
        self._session = new_session(self.trust_env, self.timeout, self.ssl_context)

    async def close(self) -> None:
        """
        Close the manager.
        """
        if self._session:
            await self._session.close()

    @property
    def _open_session(self) -> aiohttp.ClientSession:
        if self._session is None:
            raise USOSAPIException("The client is not open. Did you forget to open it?")
        return self._session

    async def _generate_request_token(self, callback_url: str) -> None:
        """
        Generate a new request token.

        :param callback_url:
        """
        url = f"{self.base_address}{self.REQUEST_TOKEN_SUFFIX}"
        params = {
            "oauth_callback": callback_url,
            "scopes": self.SCOPES,
        }
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        url, headers, body = Client(
            self.consumer_key, client_secret=self.consumer_secret
        ).sign(
            url, http_method="POST", body=params, headers=headers
        )  # Use a new client to avoid using the access token if it's set
        async with send(
            self._open_session, "POST", url, data=body, headers=headers
        ) as response:
            await self._handle_response_errors(response)
            data = await self._read_token(response)
            self._request_token = data["oauth_token"]
            self._request_token_secret = data["oauth_token_secret"]
            self._oauth_client.resource_owner_key = self._request_token
            self._oauth_client.resource_owner_secret = self._request_token_secret
            _LOGGER.debug("New request token generated")

    async def get_authorization_url(
        self, callback_url: str, confirm_user: bool = False
    ) -> str:
        """
        Get the authorization URL.

        :param callback_url: The callback URL.
        :param confirm_user: Whether to confirm the user.
        :return: The authorization URL.
        """
        await self._generate_request_token(callback_url)
        if confirm_user:
            return f"{self.base_address}{self.AUTHORIZE_SUFFIX}?oauth_token={self._request_token}&interactivity=confirm_user"
        return f"{self.base_address}{self.AUTHORIZE_SUFFIX}?oauth_token={self._request_token}"

    async def authorize(
        self,
        verifier: str,
        request_token: str | None = None,
        request_token_secret: str | None = None,
    ) -> tuple[str, str]:
        """
        Authorize the client with verifier and optionally token and token secret.

        :param verifier: The verifier to authorize the client with.
        :param token: The OAuth token obtained from the previous step.
        :param token_secret: The OAuth token secret obtained from the previous step.
        :return: The access token and secret.
        """
        self._oauth_client.verifier = verifier
        if request_token:
            self._oauth_client.resource_owner_key = request_token
        if request_token_secret:
            self._oauth_client.resource_owner_secret = request_token_secret
        url = f"{self.base_address}{self.ACCESS_TOKEN_SUFFIX}"
        url, headers, body = self._oauth_client.sign(url, http_method="POST")
        async with send(
            self._open_session, "POST", url, data=body, headers=headers
        ) as response:
            await self._handle_response_errors(response)
            data = await self._read_token(response)
            token, token_secret = data["oauth_token"], data["oauth_token_secret"]
            self.load_access_token(token, token_secret)
            _LOGGER.debug("Authorization successful, received access token")
            return token, token_secret

    def load_access_token(self, access_token: str, access_token_secret: str) -> None:
        """
        Load the access token and secret into the manager.

        :param access_token: The access token.
        :param access_token_secret: The access token secret.
        """
        self.access_token = access_token
        self.access_token_secret = access_token_secret
        self._oauth_client = Client(
            self.consumer_key,
            client_secret=self.consumer_secret,
            resource_owner_key=self.access_token,
            resource_owner_secret=self.access_token_secret,
        )

    def get_access_token(self) -> tuple[str | None, str | None]:
        return self.access_token, self.access_token_secret

    def get_request_token(self) -> tuple[str | None, str | None]:
        return self._request_token, self._request_token_secret

    def sign_request(
        self, url: str, http_method: Literal["GET", "POST"] = "GET", **kwargs: Any
    ) -> tuple[str, dict[str, str], Any]:
        """
        Sign a request with the OAuth client.

        Without an access token the request is signed with the consumer key only, which is enough for the methods that
        do not need a user.

        :param url: The URL to sign.
        :param http_method: The HTTP method to use.
        :param kwargs: Additional parameters to pass.
        :return: The signed URL, headers, and body.
        """
        client = (
            self._oauth_client
            if self.access_token
            else Client(self.consumer_key, client_secret=self.consumer_secret)
        )
        url, headers, body = client.sign(url, http_method=http_method, **kwargs)
        return url, headers, body

    async def _handle_response_errors(self, response: aiohttp.ClientResponse) -> None:
        """
        Handle errors in the response.

        :param response: The response to handle.
        :raises USOSAPIException: If an error occurred.
        """
        if response.status != 200:
            text = await response.text()
            if response.status == 401:
                _LOGGER.error(
                    f"HTTP 401: Unauthorized. Your access key probably expired. Response: {text}"
                )
            raise error_from_response(response.status, text)

    async def _read_token(self, response: aiohttp.ClientResponse) -> dict[str, str]:
        """
        Read the token from an answer.

        :param response: The response to read.
        :return: The answer, with ``oauth_token`` and ``oauth_token_secret``.
        :raises USOSAPIException: If the answer has no token, for example because it is an ordinary page.
        """
        data = dict(parse_qsl((await response.read()).decode(errors="replace")))
        if not data.get("oauth_token") or not data.get("oauth_token_secret"):
            raise USOSAPIException(
                f"The answer of {response.url.path} has no token. "
                f"Is {self.base_address} the address of a USOS API server?",
                status=response.status,
            )
        return data

    async def _revoke_token(self) -> None:
        """
        Revoke the current access token.
        """
        url = f"{self.base_address}{self.REVOKE_TOKEN_SUFFIX}"
        url, headers, body = self._oauth_client.sign(url, http_method="POST")
        async with send(
            self._open_session, "POST", url, data=body, headers=headers
        ) as response:
            await self._handle_response_errors(response)
            _LOGGER.info("Token revoked successfully.")

    async def logout(self) -> None:
        """
        Log out the user.
        """
        if not self.access_token:
            return
        await self._revoke_token()
        self.access_token = None
        self.access_token_secret = None
        self._oauth_client = Client(
            self.consumer_key, client_secret=self.consumer_secret
        )
