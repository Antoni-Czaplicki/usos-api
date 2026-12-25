from typing import Any

from .programme import Faculty
from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class Thesis(USOSModel):
    """
    Class representing a thesis.
    """

    described_by = ("theses/thesis",)

    id: str | None = None
    type: Unconfirmed[str] | None = None
    title: str | None = None
    titles: LangDict | None = None
    language: dict[str, Any] | None = None
    authors: list[User] | None = None
    supervisors: list[User] | None = None
    faculty: Unconfirmed[Faculty] | None = None


class ThesisMatch(USOSModel):
    """
    Class representing a thesis that was found in a search.
    """

    described_by = ("theses/search.items",)

    thesis: Thesis | None = None
    match: Unconfirmed[str] | None = None


class DiplomaExamReport(USOSModel):
    """
    Class representing the report of a diploma exam.
    """

    described_by = ("theses/exam_report",)

    id: str | None = None
    name: LangDict | None = None
    status: Unconfirmed[str] | None = None
    theses: list[Thesis] | None = None
