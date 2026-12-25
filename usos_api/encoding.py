import json
from collections.abc import Mapping
from datetime import datetime
from enum import Enum
from typing import Any


def encode_value(value: Any) -> str:
    """
    Write a value the way the USOS API expects it in a request.

    See the `datatypes <https://apps.usos.pwr.edu.pl/developers/api/definitions/datatypes/>`_ in the reference.

    :param value: The value of a parameter.
    :return: ``true`` or ``false`` for a boolean, ``a|b`` for a list, ``yyyy-mm-dd hh:mm:ss`` for a datetime, JSON for
        a dictionary, and the plain text for everything else.
    """
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, Enum):
        return encode_value(value.value)
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(value, Mapping):
        return json.dumps(value, ensure_ascii=False, default=encode_value)
    if isinstance(value, list | tuple | set | frozenset):
        return "|".join(encode_value(item) for item in value)
    return str(value)


def encode_params(params: Mapping[str, Any]) -> dict[str, str]:
    """
    Write the parameters of a request the way the USOS API expects them.

    :param params: The parameters; those that are None are left out.
    :return: The parameters as text.
    """
    return {k: encode_value(v) for k, v in params.items() if v is not None}
