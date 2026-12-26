from datetime import date, datetime
from typing import Any, Optional

from .course import ClassType, Course
from .programme import Faculty, ProgrammeStage, StudentProgramme
from .term import Term
from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class MobilityLanguage(USOSModel):
    """
    Class representing a language of courses abroad.
    """

    described_by = ("mobility/language",)

    id: str | None = None
    name: LangDict | None = None
    iso_code: Unconfirmed[str] | None = None


class MobilityPointsType(USOSModel):
    """
    Class representing a type of points.
    """

    described_by = ("mobility/points_type",)

    id: str | None = None
    description: LangDict | None = None


class MobilityChangeReason(USOSModel):
    """
    Class representing a reason for a change in a learning agreement.
    """

    described_by = ("mobility/change_reason",)

    id: str | None = None
    type: str | None = None
    description: Unconfirmed[LangDict] | None = None


class MobilityInstitution(USOSModel):
    """
    Class representing an institution that takes part in exchanges.
    """

    described_by = ("mobility/institution",)

    id: str | None = None
    name: LangDict | None = None
    type: str | None = None
    erasmus_code: Unconfirmed[str] | None = None
    country_name: Unconfirmed[str] | None = None
    assigned_users: Optional[list["MobilityExternalUser"]] = None


class MobilityExternalUser(USOSModel):
    """
    Class representing a person from another institution.
    """

    described_by = ("mobility/external_user",)

    id: str | None = None
    first_name: Unconfirmed[str] | None = None
    last_name: Unconfirmed[str] | None = None
    email: Unconfirmed[str] | None = None
    institution: MobilityInstitution | None = None


class LearningAgreementApproval(USOSModel):
    """
    Class representing the approval of a version of a learning agreement by one side.
    """

    described_by = ("mobility/approval",)

    id: str | None = None
    la_version_id: str | None = None
    side: str | None = None
    full_name: Unconfirmed[str] | None = None
    position: Unconfirmed[str] | None = None
    email: Unconfirmed[str] | None = None
    timestamp: datetime | None = None


class LearningAgreementComponent(USOSModel):
    """
    Class representing one entry of a learning agreement, for example a course.
    """

    described_by = ("mobility/component",)

    id: str | None = None
    la_version_id: str | None = None
    number: Unconfirmed[int] | None = None
    type: str | None = None
    course: Course | None = None
    points_count: Unconfirmed[float] | None = None
    points_type: MobilityPointsType | None = None
    la_table: str | None = None
    los_id: Unconfirmed[str] | None = None
    los_code: Unconfirmed[str] | None = None
    course_name: Unconfirmed[str] | None = None
    loi_id: str | None = None
    courses_time: str | None = None
    ects_credits: Unconfirmed[float] | None = None
    recognition_conditions: str | None = None
    short_description: str | None = None
    added_reason: MobilityChangeReason | None = None
    removed_reason: MobilityChangeReason | None = None
    changes_description: Unconfirmed[str] | None = None


class LearningAgreementVersion(USOSModel):
    """
    Class representing a version of a learning agreement.
    """

    described_by = ("mobility/la_version",)

    id: str | None = None
    la_id: str | None = None
    date_created: datetime | None = None
    status: str | None = None
    status_description: Unconfirmed[str] | None = None
    approvals: list[LearningAgreementApproval] | None = None
    components: list[LearningAgreementComponent] | None = None
    comment: Unconfirmed[str] | None = None
    allowed_actions: list[Any] | None = None
    diff_from: Unconfirmed[str] | None = None
    is_significant: bool | None = None


class MobilityDecisionPoints(USOSModel):
    """
    Class representing points that a decision recognises.
    """

    described_by = ("mobility/decision_points",)

    id: str | None = None
    points_type_id: str | None = None
    count: Unconfirmed[float] | None = None
    decision_type: Unconfirmed[str] | None = None
    comment: Unconfirmed[str] | None = None


class MobilityDecisionCourse(USOSModel):
    """
    Class representing a course that a decision recognises.
    """

    described_by = ("mobility/decisions_course",)

    id: str | None = None
    course: Course | None = None
    decision_type: Unconfirmed[str] | None = None
    credits: Unconfirmed[float] | None = None
    achievements: Unconfirmed[str] | None = None
    comment: Unconfirmed[str] | None = None


class ExternalCourseUnit(USOSModel):
    """
    Class representing the classes of one type in a course abroad.
    """

    described_by = ("mobility/external_course_unit",)

    grade: Unconfirmed[str] | None = None
    hours_count: Unconfirmed[int] | None = None
    classtype: ClassType | None = None


class ExternalCourse(USOSModel):
    """
    Class representing a course that a student took abroad.
    """

    described_by = ("mobility/external_course",)

    id: str | None = None
    name: Unconfirmed[str] | None = None
    name_en: Unconfirmed[str] | None = None
    language: MobilityLanguage | None = None
    comment: Unconfirmed[str] | None = None
    term: Term | None = None
    is_passed: bool | None = None
    code: Unconfirmed[str] | None = None
    ects_credits: Unconfirmed[float] | None = None
    status: Unconfirmed[str] | None = None
    grade: Unconfirmed[str] | None = None
    grades_count: Unconfirmed[int] | None = None
    grades_sum: Unconfirmed[float] | None = None
    units: list[ExternalCourseUnit] | None = None


class MobilityDecision(USOSModel):
    """
    Class representing a decision about what is recognised after a stay abroad.
    """

    described_by = ("mobility/decision",)

    id: str | None = None
    students_programme: StudentProgramme | None = None
    stage: ProgrammeStage | None = None
    term: Term | None = None
    state: Unconfirmed[str] | None = None
    decision_type: Unconfirmed[str] | None = None
    decision_date: Unconfirmed[date] | None = None
    deadline_date: Unconfirmed[date] | None = None
    substate: Unconfirmed[str] | None = None
    mobility: Optional["Mobility"] = None
    why_cannot_import: LangDict | None = None
    comment: Unconfirmed[str] | None = None
    is_empty: bool | None = None
    external_courses: list[ExternalCourse] | None = None
    decision_points: list[MobilityDecisionPoints] | None = None
    decisions_courses: list[MobilityDecisionCourse] | None = None


class LearningAgreement(USOSModel):
    """
    Class representing a learning agreement: what a student is going to study abroad.
    """

    described_by = ("mobility/la",)

    id: str | None = None
    mobility_id: str | None = None
    mobility_type: str | None = None
    academic_year: Unconfirmed[str] | None = None
    eqf_level: Unconfirmed[str] | None = None
    learning_outcomes_url: str | None = None
    provisions_url: str | None = None
    versions: list[LearningAgreementVersion] | None = None
    final_version: LearningAgreementVersion | None = None
    allowed_actions: list[str] | None = None
    latest_significant_version_id: Unconfirmed[str] | None = None
    date_created: datetime | None = None
    technical_info: Unconfirmed[str] | None = None
    status: Unconfirmed[str] | None = None
    decision: MobilityDecision | None = None
    decision_to_link: MobilityDecision | None = None


class Mobility(USOSModel):
    """
    Class representing a stay of a student at another university.
    """

    described_by = ("mobility/mobility",)

    id: str | None = None
    user: User | None = None
    faculty: Faculty | None = None
    term: Term | None = None
    state: str | None = None
    role: str | None = None
    receiving_institution: MobilityInstitution | None = None
    why_cannot_create_la: Unconfirmed[str] | None = None
    esi: Unconfirmed[str] | None = None
    start_date: Unconfirmed[date] | None = None
    end_date: Unconfirmed[date] | None = None
    extended_date: Unconfirmed[date] | None = None
    isced_code: Unconfirmed[str] | None = None
    declared_language: MobilityLanguage | None = None
    declared_language_level: Unconfirmed[str] | None = None
    contact_person: MobilityExternalUser | None = None
    mobility_window: Unconfirmed[Any] | None = None
    learning_agreements: list[LearningAgreement] | None = None
    application_programme: StudentProgramme | None = None
    application_year_of_study: Unconfirmed[int] | None = None
    student_programme: StudentProgramme | None = None
    year_of_study: Unconfirmed[int] | None = None
    supervisor: User | None = None
    organizational_supervisor: User | None = None


class MobilityCourseMatch(USOSModel):
    """
    Class representing a course found for a learning agreement.
    """

    described_by = ("mobility/search_course.items",)

    id: str | None = None
    name: LangDict | None = None
    ects_credits: Unconfirmed[float] | None = None
    match: str | None = None
