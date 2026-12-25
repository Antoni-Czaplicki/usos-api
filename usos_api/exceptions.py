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


def error_from_response(status: int, text: str) -> USOSAPIException:
    """
    Describe an unsuccessful answer of the server.

    :param status: The HTTP status.
    :param text: The body of the answer.
    :return: The exception to raise.
    """
    try:
        details = json.loads(text)
    except ValueError:
        details = None
    if not isinstance(details, dict):
        details = {}
        text = text[:_MAX_TEXT_LENGTH]
    if status == 401:
        message = f"HTTP 401: Unauthorized. Your access key probably expired. {text}"
    elif status == 400:
        message = f"HTTP 400: Bad request: {text}"
    else:
        message = f"HTTP {status}: {text}"
    return USOSAPIException(message.strip(), status=status, details=details)
