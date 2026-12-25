from datetime import datetime
from typing import Any, Optional

from .base import Unconfirmed, USOSModel
from .course import Course
from .lang_dict import LangDict
from .programme import Faculty, Programme
from .term import Term


class Ranking(USOSModel):
    """
    Class representing a ranking that decides who gets a place.
    """

    described_by = ("registrations/ranking",)

    code: Unconfirmed[str] | None = None
    name: LangDict | None = None
    description: LangDict | None = None
    is_summary: Unconfirmed[bool] | None = None
    course_group_flag: Unconfirmed[str] | None = None
    ranking_code: Unconfirmed[str] | None = None
    faculty: Faculty | None = None
    precision: Unconfirmed[int] | None = None


class Registration(USOSModel):
    """
    Class representing a registration for courses.
    """

    described_by = ("registrations/registration",)

    id: str | None = None
    description: LangDict | None = None
    message: LangDict | None = None
    type: str | None = None
    status: str | None = None
    faculty: Faculty | None = None
    is_linkage_required: bool | None = None
    www_instance: Unconfirmed[str] | None = None

    rounds: list["RegistrationRound"] | None = None
    related_courses: list["RegistrationCourse"] | None = None


class RegistrationRound(USOSModel):
    """
    Class representing a round of a registration.
    """

    described_by = ("registrations/registration_round",)

    id: str | None = None
    name: LangDict | None = None
    status: Unconfirmed[str] | None = None
    registration_mode: Unconfirmed[str] | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    selection_limit: int | None = None
    is_dedicated: bool | None = None
    is_overflow_allowed: bool | None = None
    is_exchange: bool | None = None
    is_only_entitled: bool | None = None
    rank_code: Unconfirmed[str] | None = None
    ranking: dict[str, Any] | None = None
    is_processed: bool | None = None
    registration: Registration | None = None


class RegistrationCourse(USOSModel):
    """
    Class representing a course offered in a registration.
    """

    described_by = ("registrations/registration_course",)

    registration_id: str | None = None
    course_id: str | None = None
    term_id: str | None = None
    status: str | None = None
    limits: Unconfirmed[dict[str, Any]] | None = None
    www_instance: Unconfirmed[str] | None = None


class Stage(USOSModel):
    """
    Class representing a stage of a programme.
    """

    described_by = ("progs/stage",)

    id: str | None = None
    name: LangDict | None = None


class Link(USOSModel):
    """
    Class representing the programme and the stage that a course in the cart is linked to.
    """

    described_by = ("registrations/courses_cart.links",)

    programme: Unconfirmed[Programme] | None = None
    stage: Unconfirmed[Stage] | None = None


class CoursesCart(USOSModel):
    """
    Class representing a course in the cart of a user.
    """

    described_by = ("registrations/courses_cart",)

    links: list[Link] | None = None
    course: Course | None = None
    term: Term | None = None
    user_registration_status: Unconfirmed[str] | None = None
    is_registration_valid: bool | None = None
    choice_number: Unconfirmed[int] | None = None
    limits: int | None = None
    is_linkage_required: bool | None = None
    registrations_count: Unconfirmed[int] | None = None
    registration_status: Unconfirmed[str] | None = None
    active_registration_round_id: str | None = None


class RegistrationRoundCourse(USOSModel):
    """
    Class representing a course in a round of a registration.
    """

    described_by = ("registrations/registration_round_courses",)

    course: Course | None = None
    term_id: str | None = None
    status: Unconfirmed[str] | None = None
    limits: int | None = None
    is_linkage_required: bool | None = None
    registrations_count: Unconfirmed[int] | None = None
    user_registration_status: Unconfirmed[str] | None = None
    user_choice_number: Unconfirmed[int] | None = None
    is_registration_valid: bool | None = None


class TokenRegistration(USOSModel):
    """
    Class representing a token registration: students pay for the courses with tokens.
    """

    described_by = ("registrations/token_registration",)

    id: str | None = None
    description: LangDict | None = None
    message: LangDict | None = None
    status: str | None = None
    faculty: Faculty | None = None
    is_linkage_required: bool | None = None
    short_description: str | None = None
    rounds: Optional[list["TokenRegistrationRound"]] = None
    related_courses: Optional[list["TokenRegistrationCourse"]] = None


class TokenRegistrationRound(USOSModel):
    """
    Class representing a round of a token registration.
    """

    described_by = ("registrations/token_registration_round",)

    id: str | None = None
    name: LangDict | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    selection_limit: Unconfirmed[int] | None = None
    is_dedicated: Unconfirmed[bool] | None = None
    is_exchange: Unconfirmed[bool] | None = None
    is_only_entitled: Unconfirmed[bool] | None = None
    micro_round_length: Unconfirmed[int] | None = None
    micro_break_length: Unconfirmed[int] | None = None
    is_prioritized: Unconfirmed[bool] | None = None
    first_round_scale: Unconfirmed[float] | None = None
    registration: TokenRegistration | None = None


class TokenRegistrationCourse(USOSModel):
    """
    Class representing a course in a token registration.
    """

    described_by = ("registrations/token_registration_course",)

    registration_id: str | None = None
    course_id: str | None = None
    term_id: str | None = None
    status: str | None = None
    limits: Unconfirmed[dict[str, Any]] | None = None
    tst_code: str | None = None
    lower_limit: str | None = None
    start_date: str | None = None
