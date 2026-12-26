from datetime import date
from typing import Any, ClassVar


from .base import USOSModel, Unconfirmed
from .lang_dict import LangDict


class FacultyPhoneNumber(USOSModel):
    """
    Class representing a phone number of a faculty.
    """

    described_by = ("fac/faculty.phone_numbers2",)

    number: str | None = None
    comment: str | None = None
    type: str | None = None


class FacultyStats(USOSModel):
    """
    Class representing approximate numbers about a faculty and the faculties below it.
    """

    described_by = ("fac/faculty.stats",)

    course_count: int | None = None
    programme_count: int | None = None
    staff_count: int | None = None
    subfaculty_count: int | None = None
    public_subfaculty_count: int | None = None


class Faculty(USOSModel):
    """
    Class representing a faculty.
    """

    described_by: ClassVar[tuple[str, ...]] = ("fac/faculty",)

    id: str | None = None
    name: LangDict | None = None
    profile_url: str | None = None
    homepage_url: str | None = None
    postal_address: str | None = None
    email: str | None = None
    is_public: bool | None = None
    phone_numbers: list[str] | None = None
    phone_numbers2: list[FacultyPhoneNumber] | None = None
    stats: FacultyStats | None = None
    path: list["Faculty"] | None = None
    static_map_urls: dict[str, str | None] | None = None
    logo_urls: dict[str, str | None] | None = None
    cover_urls: dict[str, str | None] | None = None
    pdf_factsheet_url: str | None = None


class FacultyMatch(Faculty):
    """
    Class representing a faculty that was found in a search.
    """

    described_by: ClassVar[tuple[str, ...]] = ("fac/faculty", "fac/search.items")

    match: str | None = None  # HTML with the found text in <b>


class Programme(USOSModel):
    """
    Class representing a study programme.
    """

    described_by = ("progs/programme",)

    id: str | None = None
    name: LangDict | None = None
    description: LangDict | None = None
    faculty: Faculty | None = None
    all_faculties: list[Faculty] | None = None
    mode_of_studies: LangDict | None = None
    level_of_studies: LangDict | None = None
    duration: LangDict | None = None
    professional_status: LangDict | None = None
    level: str | None = None


class ProgrammeStage(USOSModel):
    """
    Class representing a stage of a programme a student is enrolled in.
    """

    described_by = ("progs/stage",)

    id: str | None = None
    name: LangDict | None = None
    code: str | None = None
    description: LangDict | None = None


class StudentProgramme(USOSModel):
    """
    Class representing a student programme a user is enrolled in.
    """

    described_by = ("progs/student_programme",)

    id: str | None = None
    user: dict[str, Any] | None = None
    programme: Programme | None = None
    status: str | None = None
    admission_date: Unconfirmed[date] | None = None
    stages: list[ProgrammeStage] | None = []
    is_primary: bool | None = None


class ProgrammeMatch(USOSModel):
    """
    Class representing a study programme that was found in a search.
    """

    described_by = ("progs/search.items",)

    programme: Programme | None = None
    match: str | None = None


class FacultyPermission(USOSModel):
    """
    Class representing a permission that employees can have in a faculty.
    """

    described_by = ("facperms/fpclass",)

    id: str | None = None
    title: LangDict | None = None
    summary: LangDict | None = None
