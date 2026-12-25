from datetime import date
from enum import Enum
from typing import Any

from pydantic import ConfigDict


from .course import CourseEditionConducted
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict
from .geo import Room
from .programme import Faculty, StudentProgramme


class PreviousName(USOSModel):
    """
    Class representing a user's previous name along with the date until which it was used.
    """

    described_by = ("users/user.previous_names",)

    first_name: Unconfirmed[str] | None = None
    last_name: Unconfirmed[str] | None = None
    until: Unconfirmed[date] | None = None


class Title(USOSModel):
    """
    Class representing a user's academic titles.
    """

    described_by = ("users/user.titles",)

    before: Unconfirmed[str] | None = None
    after: Unconfirmed[str] | None = None


class EmailAccess(Enum):
    """
    Enum representing the access level to a user's email.
    """

    NO_EMAIL = "no_email"
    NO_ACCESS = "no_access"
    REQUIRE_CAPTCHA = "require_captcha"
    PLAINTEXT = "plaintext"


class EmploymentFunction(USOSModel):
    """
    Class representing an employment function of a user.
    """

    described_by = ("users/employment_functions",)

    function: LangDict | None = None
    faculty: Unconfirmed[dict[str, Any]] | None = None
    is_official: bool | None = None


class Position(USOSModel):
    """
    Class representing an employment position.
    """

    described_by = ("users/position",)

    id: str | None = None
    name: Unconfirmed[LangDict] | None = None
    employment_group: dict[str, Any] | None = None


class EmploymentPosition(USOSModel):
    """
    Class representing an employment position of a user.
    """

    described_by = ("users/employment_positions",)

    position: Position | None = None
    faculty: Faculty | None = None


class PostalAddress(USOSModel):
    """
    Class representing a postal address of a user.
    """

    described_by = ("users/user.postal_addresses",)

    type: Unconfirmed[str] | None = None
    type_name: LangDict | None = None
    address: str | None = None


class ExternalIds(USOSModel):
    """
    Class representing external IDs of a user.
    """

    described_by = ("users/user.external_ids",)

    orcid: Unconfirmed[str] | None = None
    pbn_id: str | None = None


class StaffStatus(Enum):
    """
    Enum representing the staff status of a user.
    """

    NOT_STAFF = 0
    NON_ACADEMIC_STAFF = 1
    ACADEMIC_TEACHER = 2


class StudentStatus(Enum):
    """
    Enum representing the student status of a user.
    """

    NOT_STUDENT = 0
    INACTIVE_STUDENT = 1
    ACTIVE_STUDENT = 2


class Sex(Enum):
    """
    Enum representing the gender of a user.
    """

    MALE = "M"
    FEMALE = "F"


class Country(USOSModel):
    """
    Class representing a country of which a user is a citizen.
    """

    described_by = ("users/user.citizenship",)

    id: Unconfirmed[str] | None = None  # ISO 3166-1 code


class BirthCertificateData(USOSModel):
    """
    Class representing the personal data in the official documents of a user who uses another name or sex.

    The reference does not name the fields, so all that the server sends are kept, see ``model_extra``.
    """

    model_config = ConfigDict(extra="allow")
    described_by = ("users/user.birth_certificate_data",)


class User(USOSModel):
    """
    Class representing a User with various attributes.
    """

    described_by = ("users/user", "users/user2")

    id: int | None = None
    first_name: Unconfirmed[str] | None = None
    middle_names: Unconfirmed[str] | None = None
    last_name: Unconfirmed[str] | None = None
    previous_names: list[PreviousName] = []
    sex: Unconfirmed[Sex] | None = None
    titles: Title | None = None
    student_status: StudentStatus | None = None
    staff_status: StaffStatus | None = None
    email_access: Unconfirmed[EmailAccess] | None = None
    email: Unconfirmed[str] | None = None
    email_url: str | None = None
    has_email: bool | None = None
    homepage_url: str | None = None
    profile_url: str | None = None
    phone_numbers: list[str] = []
    mobile_numbers: list[str] = []
    office_hours: LangDict | None = None
    interests: LangDict | None = None
    has_photo: bool | None = None
    photo_urls: dict[str, str] = {}
    student_number: str | None = None
    pesel: str | None = None
    birth_date: date | None = None
    revenue_office_id: str | None = None
    citizenship: Country | None = None
    room: Room | None = None
    student_programmes: list[StudentProgramme] = []
    employment_functions: list[EmploymentFunction] = []
    employment_positions: list[EmploymentPosition] = []
    course_editions_conducted: list[CourseEditionConducted] = []
    postal_addresses: list[PostalAddress] = []
    alt_email: Unconfirmed[str] | None = None
    can_i_debug: bool = False
    external_ids: ExternalIds | None = None
    phd_student_status: int | None = None
    library_card_id: str | None = None
    birth_certificate_data: BirthCertificateData | None = None


class EmploymentGroup(USOSModel):
    """
    Class representing an employment group.
    """

    described_by = ("users/employment_group",)

    id: str | None = None
    name: LangDict | None = None
    university_teachers: bool | None = None


class UserMatch(USOSModel):
    """
    Class representing a user that was found in a search.
    """

    described_by = ("users/search2.items",)

    user: User | None = None
    match: Unconfirmed[str] | None = None
