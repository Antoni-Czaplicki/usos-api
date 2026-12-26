"""Applications written for version 0.5.0 have to keep working.

``public_interface.json`` lists the public functions of 0.5.0 with their parameters
(``name=`` has a default value), the fields of the models and the members of the enums.
"""

import inspect
import json
from enum import Enum
from pathlib import Path

import pytest
from pydantic import BaseModel

import usos_api.auth
import usos_api.connection
import usos_api.helper
import usos_api.models
import usos_api.services
from usos_api import USOSClient

INTERFACE = json.loads(Path(__file__).with_name("public_interface.json").read_text())


def find(name: str):
    found = usos_api
    for part in name.split(".")[1:]:
        found = getattr(found, part)
    return found


@pytest.mark.parametrize("name", [name for name in INTERFACE if " " not in name])
def test_interface_of_0_5_0(name):
    found, expected = find(name), INTERFACE[name]
    if inspect.isclass(found) and issubclass(found, Enum):
        assert set(expected) <= {member.name for member in found}
    elif inspect.isclass(found) and issubclass(found, BaseModel):
        assert set(expected) <= set(found.model_fields)
    elif inspect.isfunction(found):
        parameters = list(inspect.signature(found).parameters.values())
        names = [parameter.name for parameter in parameters]
        # The same parameters in the same order, so that positional calls work too.
        assert names[: len(expected)] == [name.strip("*=") for name in expected]
        for parameter in parameters:
            if f"{parameter.name}=" in expected or parameter.name not in {
                name.strip("*=") for name in expected
            }:
                assert parameter.default is not inspect.Parameter.empty or (
                    parameter.kind is inspect.Parameter.VAR_KEYWORD
                )


async def test_services_of_0_5_0():
    client = USOSClient("https://usos.example/", "key", "secret")
    assert set(INTERFACE["usos_api.USOSClient services"]) <= set(vars(client))
