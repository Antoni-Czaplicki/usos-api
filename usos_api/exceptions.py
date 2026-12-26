import json
from typing import Any

_MAX_TEXT_LENGTH = 500


class USOSAPIException(Exception):
    """
    An error reported by the USOS API or by this library.

    :ivar status: The HTTP status of the answer, or None if there was no answer.
    :ivar details: The error description sent by the server, empty if it sent none. The keys are explained in the
        `USOS API reference <https://apps.usos.pwr.edu.pl/developers/api/definitions/errors/>`_.
    """

    def __init__(
        self,
        message: str = "",
        *,
        status: int | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.details = details or {}

    @property
    def error(self) -> str | None:
        """The code of the error, for example ``param_invalid`` or ``object_not_found``."""
        return self.details.get("error")

    @property
    def reason(self) -> str | None:
        """The code of the reason, for example ``scope_missing``."""
        return self.details.get("reason")


class ConnectionFailedException(USOSAPIException):
    """
    There was no complete answer: the server could not be reached, its certificate was not accepted, or the time limit
    was over. The library does not repeat the request. The original error is in ``__cause__``.
    """


def decode_answer(service: str, body: bytes) -> Any:
    """
    Read the JSON of a successful answer.

    :param service: The service that was called.
    :param body: The body of the answer.
    :return: The answer.
    :raises USOSAPIException: If the answer is not JSON.
    """
    try:
        return json.loads(body)
    except ValueError:
        raise USOSAPIException(
            f"The answer of {service} is not JSON, use download() to get it.",
            status=200,
        ) from None


class MethodNotAvailableException(USOSAPIException):
    """
    The server does not have the method. Servers run different versions of the USOS API.

    :ivar method: The name of the method.
    """

    def __init__(self, method: str, server: str, *, status: int | None = None) -> None:
        super().__init__(f"{method} is not available on {server}.", status=status)
        self.method = method


class FieldNotAvailableException(USOSAPIException):
    """
    The server does not know a field that was asked for.

    :ivar method: The name of the method.
    :ivar field: The name of the field.
    """

    def __init__(self, method: str, server: str, details: dict[str, Any]) -> None:
        self.method = method
        self.field: str = details.get("field_name", "")
        super().__init__(
            f"{method} has no field {self.field!r} on {server}. "
            f"HTTP 400: Bad request: {details.get('message', '')}",
            status=400,
            details=details,
        )


def error_from_response(
    status: int, text: str, method: str | None = None, server: str = "this server"
) -> USOSAPIException:
    """
    Describe an unsuccessful answer of the server.

    :param status: The HTTP status.
    :param text: The body of the answer.
    :param method: The name of the method that was called.
    :param server: The server that was asked.
    :return: The exception to raise.
    """
    try:
        details = json.loads(text)
    except ValueError:
        details = None
    if method and status == 404 and details is None:
        # An unknown method is answered with an empty page. Errors of a method are JSON.
        return MethodNotAvailableException(method, server, status=status)
    if not isinstance(details, dict):
        details = {}
        text = text[:_MAX_TEXT_LENGTH]
    if method and details.get("error") == "field_not_found":
        return FieldNotAvailableException(method, server, details)
    if status == 401:
        message = f"HTTP 401: Unauthorized. Your access key probably expired. {text}"
    elif status == 400:
        message = f"HTTP 400: Bad request: {text}"
    else:
        message = f"HTTP {status}: {text}"
    return USOSAPIException(message.strip(), status=status, details=details)
