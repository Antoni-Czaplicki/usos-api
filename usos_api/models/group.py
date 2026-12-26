from typing import TYPE_CHECKING, Optional


from .base import USOSModel
from .lang_dict import LangDict

if TYPE_CHECKING:
    from .course import CourseUnit
    from .user import User


class ClassGroup(USOSModel):
    """
    Class representing a class group as described by the newer methods of the API.
    """

    described_by = ("groups/class_group",)

    course_unit_id: str | None = None
    number: int | None = None
    url: str | None = None
    description: LangDict | None = None
    literature: LangDict | None = None
    course_unit: Optional["CourseUnit"] = None
    lecturers: list["User"] | None = None
    participants: list["User"] | None = None


class Group(USOSModel):
    """
    Class representing a class group.

    :ivar relationship_type: What the current user is in the group, ``participant`` or ``lecturer``. Only
        ``get_groups_for_user()`` sends it.
    """

    described_by = ("groups/group",)

    course_unit_id: str | None = None
    group_number: int | None = None
    class_type: LangDict | None = None
    class_type_id: str | None = None
    group_url: str | None = None
    course_id: str | None = None
    course_name: LangDict | None = None
    course_homepage_url: str | None = None
    course_profile_url: str | None = None
    course_is_currently_conducted: bool | None = None
    course_fac_id: str | None = None
    course_lang_id: str | None = None
    term_id: str | None = None
    lecturers: list["User"] | None = None
    participants: list["User"] | None = None
    group_description: LangDict | None = None
    group_literature: LangDict | None = None
    course_learning_outcomes: LangDict | None = None
    course_description: LangDict | None = None
    course_bibliography: LangDict | None = None
    course_assessment_criteria: LangDict | None = None
    course_practical_placement: LangDict | None = None
    relationship_type: str | None = None


class CommonGroup(USOSModel):
    """
    Class representing a group that the current user shares with another user.
    """

    described_by = ("groups/common_groups",)

    group: Group | None = None
    my_role: str | None = None
    his_role: str | None = None
