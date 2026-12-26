"""The examples in the documentation use functions and parameters that exist."""

import ast
import inspect
import re
import textwrap
from pathlib import Path

import pytest

from usos_api import USOSClient

ROOT = Path(__file__).parents[1]


def examples() -> list[str]:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    blocks = []
    for page in sorted((ROOT / "docs").glob("*.rst")):
        text = page.read_text(encoding="utf-8")
        blocks += re.findall(r"\.\. code-block:: python\n\n((?:[ ]+.*\n|\n)+)", text)
    blocks += re.findall(r"```python\n(.*?)```", readme, re.DOTALL)
    return [textwrap.dedent(block) for block in blocks]


@pytest.mark.parametrize("example", examples())
def test_example(example):
    client = USOSClient("https://usos.example/", "", "")
    # The examples use await, so they stand in a function here
    tree = ast.parse("async def example():\n" + textwrap.indent(example, "    "))
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
            continue
        *_, owner, name = ast.unparse(node.func).split(".")
        owner = {"mail": "mail_service"}.get(owner, owner)
        if owner == "client" or owner.endswith("_service"):
            target = client if owner == "client" else getattr(client, owner)
            names = {keyword.arg: keyword.value for keyword in node.keywords}
            inspect.signature(getattr(target, name)).bind(*node.args, **names)
