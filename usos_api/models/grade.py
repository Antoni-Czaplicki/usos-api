from datetime import datetime
from typing import TYPE_CHECKING, Any, Optional

from pydantic import Field, field_validator

from . import CourseEdition
from .course import CourseUnit
from .usos_bool import USOSBool

if TYPE_CHECKING:
    from .user import User

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class Grade(USOSModel):
    described_by = ("grades/grade",)

    value: float | None = Field(
        default=None,
        description="The grade as a number, made from value_symbol; None for grades like NK or zal",
    )
    value_symbol: Unconfirmed[str] | None = None
    passes: USOSBool | None = None
    value_description: LangDict | None = None
    exam_id: int | None = None
    exam_session_number: Unconfirmed[int] | None = None
    counts_into_average: USOSBool | None = None
    comment: Unconfirmed[str] | None = None
    private_comment: Unconfirmed[str] | None = None
    grade_type_id: str | None = None
    date_modified: datetime | None = None
    date_acquisition: datetime | None = None
    modification_author: Optional["User"] = None
    course_edition: CourseEdition | None = None
    unit: CourseUnit | None = None
    exam_report: dict[str, Any] | None = None
    user: Optional["User"] = None
    weight: float | None = Field(
        default=None,
        description="ECTS points of the course. Only client.helper fills it in, the USOS API does not send it",
    )

    def __init__(self, **data: Any):
        super().__init__(**data)
        if self.value_symbol:
            try:
                self.value = float(self.value_symbol.replace(",", "."))
            except ValueError:
                pass  # Invalid value, ignore it

    @field_validator("modification_author", mode="before")
    @classmethod
    def _parse_modification_author(cls, value: Any) -> Optional["User"]:
        from .user import User

        if value is None or isinstance(value, User):
            return value
        if isinstance(value, dict):
            return User.model_validate(value)
        if isinstance(value, str | int):
            return User.model_validate({"id": value})
        raise ValueError("Expected user object, user id or None.")


class CourseEditionGrades(USOSModel):
    """
    Class representing the grades of a user from a course edition.
    """

    described_by = ("grades/course_edition2",)

    course_grades: list[Grade] = []
    course_units_grades: dict[str, list[Grade]] = {}  # By the ID of the course unit

    @field_validator("course_grades", mode="before")
    @classmethod
    def _join_sessions(cls, value: Any) -> Any:
        """
        The API sends a dictionary for each exam report: the grades by session number.

        ``courses/course_edition`` sends only one such dictionary, without a list around it.
        """
        return _grades(value)

    @field_validator("course_units_grades", mode="before")
    @classmethod
    def _join_sessions_of_units(cls, value: Any) -> Any:
        return {unit: _grades(reports) for unit, reports in (value or {}).items()}


def _grades(reports: list[dict[str, Any]] | dict[str, Any] | None) -> list[Any]:
    """Join the grades from the sessions of several exam reports; sessions without a grade are left out."""
    if isinstance(reports, dict):
        reports = [reports]
    return [grade for report in reports or [] for grade in report.values() if grade]
