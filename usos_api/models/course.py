from typing import TYPE_CHECKING, Any, ClassVar, Optional

from pydantic import field_validator


from .group import ClassGroup, Group
from .term import Term

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict

if TYPE_CHECKING:
    from .grade import CourseEditionGrades


class CourseAttribute(USOSModel):
    """
    Class representing a course attribute.
    """

    described_by = ("courses/course.attributes",)

    name: LangDict | None = None
    values: list[LangDict] | None = None


class CourseAttributeValue(USOSModel):
    """
    Class representing a value of a course attribute.
    """

    described_by = ("courses/course.attributes2.values",)

    # The reference leaves the fields out; this one is in the answers.
    label: LangDict | None = None


class CourseAttribute2(USOSModel):
    """
    Class representing a course attribute whose values are objects.
    """

    described_by = ("courses/course.attributes2",)

    name: LangDict | None = None
    value_type: str | None = None
    values: list[CourseAttributeValue] | None = None


class Course(USOSModel):
    """
    Class representing a course.
    """

    described_by: ClassVar[tuple[str, ...]] = ("courses/course", "courses/course2")

    id: str | None = None
    name: LangDict | None = None
    homepage_url: str | None = None
    profile_url: str | None = None
    is_currently_conducted: bool | None = None
    terms: list[Term] | None = None
    fac_id: str | None = None
    lang_id: str | None = None
    ects_credits_simplified: float | None = None
    description: LangDict | None = None
    bibliography: LangDict | None = None
    learning_outcomes: LangDict | None = None
    assessment_criteria: LangDict | None = None
    practical_placement: LangDict | None = None
    attributes: list[CourseAttribute] | None = None
    attributes2: list[CourseAttribute2] | None = None


class CourseMatch(Course):
    """
    Class representing a course that was found in a search.
    """

    described_by: ClassVar[tuple[str, ...]] = ("courses/course", "courses/search.items")

    course_id: str | None = None  # The same as id
    match: str | None = None  # HTML with the found text in <b>


class CourseUnit(USOSModel):
    """
    Class representing a course unit.
    """

    described_by = ("courses/unit", "courses/course_unit")

    id: str | None = None
    course_id: str | None = None
    course_name: LangDict | None = None
    term_id: str | None = None
    classtype_id: str | None = None
    homepage_url: str | None = None
    profile_url: str | None = None
    learning_outcomes: LangDict | None = None
    assessment_criteria: LangDict | None = None
    topics: LangDict | None = None
    teaching_methods: LangDict | None = None
    bibliography: LangDict | None = None
    course_edition: Optional["CourseEdition"] = None
    class_groups: list[ClassGroup] | None = None
    groups: list[Group] | None = None

    @field_validator("profile_url", mode="before")
    @classmethod
    def _take_first_address(cls, value: Any) -> Any:
        """``courses/unit`` sends a list with one address, although the reference says it is text."""
        if isinstance(value, list):
            return value[0] if value else None
        return value


class CourseEdition(USOSModel):
    """
    Class representing a course edition.
    """

    described_by = ("courses/course_edition", "courses/course_edition2")

    course_id: str | None = None
    course_name: LangDict | None = None
    term_id: str | None = None
    homepage_url: str | None = None
    profile_url: str | None = None
    coordinators: list[dict[str, Any]] | None = None
    lecturers: list[dict[str, Any]] | None = None
    passing_status: str | None = None  # passed, failed, not_yet_passed
    user_groups: list[Group] | None = None

    description: LangDict | None = None
    bibliography: LangDict | None = None
    notes: LangDict | None = None
    course_units_ids: list[str] | None = None
    course: Course | None = None
    term: Term | None = None
    course_units: list[CourseUnit] | None = None
    participants: list[dict[str, Any]] | None = None
    grades: Optional["CourseEditionGrades"] = None
    attributes: list[CourseAttribute] | None = None


class CourseEditionConducted(USOSModel):
    """
    Class representing a conducted course edition.
    """

    described_by = ("users/user.course_editions_conducted",)

    id: Unconfirmed[str] | None = None
    course: Course | None = None
    term: Term | None = None


class ClassType(USOSModel):
    """
    Class representing a type of classes, for example a lecture.
    """

    described_by = ("courses/classtype",)

    id: str | None = None
    name: LangDict | None = None
