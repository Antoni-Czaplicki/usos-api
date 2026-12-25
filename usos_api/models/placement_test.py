from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class PlacementTest(USOSModel):
    """
    Class representing a placement test, for example in a foreign language.
    """

    described_by = ("plctests/test",)

    id: str | None = None
    name: LangDict | None = None


class PlacementTestResult(USOSModel):
    """
    Class representing the result of a placement test.
    """

    described_by = ("plctests/test_result",)

    user_id: str | None = None
    test: PlacementTest | None = None
    value: Unconfirmed[float] | None = None
