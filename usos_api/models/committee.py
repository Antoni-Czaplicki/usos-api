from datetime import date, datetime

from .programme import Faculty
from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class CommitteeFunction(USOSModel):
    """
    Class representing a function in a committee, for example the head.
    """

    described_by = ("committees/function",)

    id: str | None = None
    name: Unconfirmed[LangDict] | None = None


class CommitteeMember(USOSModel):
    """
    Class representing a member of a committee.
    """

    described_by = ("committees/member",)

    user: User | None = None
    committee_id: str | None = None
    function_id: str | None = None
    start_date: Unconfirmed[datetime] | None = None
    end_date: Unconfirmed[datetime] | None = None
    comment: Unconfirmed[str] | None = None


class Committee(USOSModel):
    """
    Class representing a committee for one term, for example a programme council.
    """

    described_by = ("committees/committee",)

    name: LangDict | None = None
    id: str | None = None
    faculty: Faculty | str | None = None
    end_date: date | None = None
    start_date: date | None = None
    functions: list[CommitteeFunction] | None = None
    members: list[CommitteeMember] | None = None
