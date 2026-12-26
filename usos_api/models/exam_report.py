from datetime import datetime
from collections.abc import Mapping, Sequence
from typing import Any, TypeAlias

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict
from .course import Course, CourseEdition, CourseUnit
from .usos_bool import USOSBool
from .user import User


class ExternalObject(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str | int | None = None
    name: LangDict | str | None = None


class GradeValue(USOSModel):
    described_by = ("examrep2/grade_value", "grades/grade_type.values")

    grade_type: ExternalObject | None = None
    order_key: float | str | None = None
    symbol: str | None = None
    passes: USOSBool | None = None
    decimal_value: float | None = None
    name: LangDict | None = None

    @field_validator("decimal_value", mode="before")
    @classmethod
    def _parse_decimal_value(cls, value: Any) -> Any:
        """``grades/grade_type`` writes the number as a text, with the word None for grades like NK or zal."""
        return None if value == "None" else value


class GradeType(USOSModel):
    described_by = ("examrep2/grade_type", "grades/grade_type")

    id: str | None = None
    name: LangDict | None = None
    values: list[GradeValue] | None = None
    is_current: USOSBool | None = None


class ExamReportType(USOSModel):
    described_by = ("examrep2/examrep_type",)

    id: str | None = None
    name: LangDict | None = None
    grade_type: GradeType | None = None


class ExamReport2StudentGrade(USOSModel):
    described_by = ("examrep2/student_grade",)

    grade_value: GradeValue | None = None
    comment: Unconfirmed[str] | None = None
    private_comment: Unconfirmed[str] | None = None
    user: ExternalObject | None = None
    grader: ExternalObject | None = None
    last_updated: datetime | None = None
    is_editable: USOSBool | None = None
    resignation: USOSBool | None = None
    inactive_links: USOSBool | None = None
    why_cannot_edit: str | None = None
    date_acquisition: datetime | None = None
    examrep_session: ExternalObject | None = None


class ExamReport2UserGrade(USOSModel):
    described_by = ("examrep2/user_grade",)

    grade_value: GradeValue | None = None
    comment: Unconfirmed[str] | None = None
    user: ExternalObject | None = None
    grader: ExternalObject | None = None
    last_updated: datetime | None = None


def grades_by_user(value: Any) -> dict[str, ExamReport2StudentGrade] | None:
    if value is None or isinstance(value, dict):
        return value
    if isinstance(value, list):
        parsed_grades: dict[str, ExamReport2StudentGrade] = {}
        for index, raw_grade in enumerate(value):
            grade = ExamReport2StudentGrade.model_validate(raw_grade)
            user_id = grade.user.id if grade.user is not None else None
            parsed_grades[str(user_id if user_id is not None else index)] = grade
        return parsed_grades
    raise ValueError("Expected grade dictionary, grade list or None.")


class ExamReport2Session(USOSModel):
    described_by = ("examrep2/examrep_session",)

    examrep_id: str | int | None = None
    number: Unconfirmed[int] | None = None
    status: Unconfirmed[str] | None = None
    description: LangDict | None = None
    deadline: datetime | None = None
    is_open: USOSBool | None = None
    is_acquisition_date_required: USOSBool | None = None
    all_grades: dict[str, ExamReport2StudentGrade] | None = None
    issuer_grade: ExamReport2UserGrade | None = None
    read_access: list[ExternalObject] | None = None
    write_access: list[ExternalObject] | None = None

    @field_validator("all_grades", mode="before")
    @classmethod
    def _parse_all_grades(cls, value: Any) -> dict[str, ExamReport2StudentGrade] | None:
        return grades_by_user(value)


class ExamReport2(USOSModel):
    described_by = ("examrep2/examrep",)

    id: str | int | None = None
    description: LangDict | None = None
    counts_into_average: USOSBool | None = None
    grade_type: GradeType | None = None
    is_general_report: USOSBool | None = None
    sessions: list[ExamReport2Session] | None = None
    edit_access: Unconfirmed[Any] = None  # a flag; the reference does not say more
    course_edition: ExternalObject | None = None
    course_unit: ExternalObject | None = None
    active_sessions: list[ExamReport2Session] | None = None


class ExamReportSessionAccess(USOSModel):
    described_by = ("examrep2/examrep_session_access",)

    cause: str | None = None
    groups: list[ExternalObject] | None = None
    exam_groups: list[ExternalObject] | None = None
    unassigned: USOSBool | None = None


class ExamReport2ClassGroup(USOSModel):
    """
    Class representing the grades of a class group.

    A user has one grade in every session of the exam report. ``student_grades`` has all of them. ``grades`` is a
    dictionary by the ID of the user, so it keeps only the last one.
    """

    described_by = ("examrep2/class_group",)

    class_group: ExternalObject | None = None
    grades: dict[str, ExamReport2StudentGrade] | None = None
    student_grades: list[ExamReport2StudentGrade] | None = None

    @model_validator(mode="before")
    @classmethod
    def _keep_all_grades(cls, data: Any) -> Any:
        if isinstance(data, dict) and isinstance(data.get("grades"), list):
            return {"student_grades": data["grades"], **data}
        return data

    @field_validator("grades", mode="before")
    @classmethod
    def _parse_grades(cls, value: Any) -> dict[str, ExamReport2StudentGrade] | None:
        return grades_by_user(value)


class ExamReportCourse(Course):
    pass


class ExamReportCourseUnit(CourseUnit):
    pass


class ExamReportGradeDistributionItem(USOSModel):
    described_by = ("examrep/exam.grades_distribution",)

    grade_symbol: Unconfirmed[str] | None = None
    percentage: Unconfirmed[float] | None = None


class ExamReportIssuerGrade(USOSModel):
    described_by = ("grades/grade",)

    value_symbol: Unconfirmed[str] | None = None
    passes: USOSBool | None = None
    value_description: LangDict | None = None
    exam_id: str | int | None = None
    exam_session_number: Unconfirmed[int] | None = None
    counts_into_average: USOSBool | None = None
    comment: Unconfirmed[str] | None = None
    private_comment: Unconfirmed[str] | None = None
    grade_type_id: str | None = None
    date_modified: datetime | None = None
    date_acquisition: datetime | None = None
    modification_author: User | None = None
    course_edition: CourseEdition | None = None
    unit: CourseUnit | None = None
    exam_report: dict[str, Any] | None = None
    user: User | None = None

    @field_validator("modification_author", mode="before")
    @classmethod
    def _parse_modification_author(cls, value: Any) -> User | None:
        if value is None or isinstance(value, User):
            return value
        if isinstance(value, dict):
            return User.model_validate(value)
        if isinstance(value, str | int):
            return User.model_validate({"id": value})
        raise ValueError("Expected user object, user id or None.")


class ExamReportSession(USOSModel):
    described_by = ("examrep/exam_session",)

    number: Unconfirmed[int] | None = None
    examrep_id: str | int | None = None
    status: Unconfirmed[str] | None = None
    description: LangDict | None = None
    deadline: datetime | None = None
    is_editable: USOSBool | None = None
    issuer_grades: list[ExamReportIssuerGrade] | None = None
    grades: dict[str, Any] | None = None

    @field_validator("issuer_grades", mode="before")
    @classmethod
    def _parse_issuer_grades(cls, value: Any) -> list[Any] | None:
        if value is None or isinstance(value, list):
            return value
        if isinstance(value, dict):
            return [value]
        raise ValueError("Expected issuer grade object, issuer grade list or None.")


class ExamReport(USOSModel):
    described_by = ("examrep/exam",)

    id: str | int | None = None
    description: LangDict | None = None
    grade_type: GradeType | None = None
    type_id: Unconfirmed[str] | None = None
    type_description: LangDict | None = None
    counts_into_average: USOSBool | None = None
    term_id: str | None = None
    is_editable: USOSBool | None = None
    course_unit: ExamReportCourseUnit | None = None
    course: ExamReportCourse | None = None
    sessions: list[ExamReportSession] | None = None
    grades_distribution: list[ExamReportGradeDistributionItem] | None = None


UserExamReportsByTerm: TypeAlias = dict[str, dict[str, list[ExamReport]]]
RawUserExamReportsByTerm: TypeAlias = dict[str, dict[str, list[dict[str, Any]]]]
# The older methods send one report, a list, or a dictionary with either of them by the ID of the course unit.
LegacyExamReports: TypeAlias = (
    ExamReport
    | list[ExamReport]
    | dict[str, ExamReport | list[ExamReport] | None]
    | None
)
LegacyUserExamReportsByTerm: TypeAlias = dict[
    str, dict[str, dict[str, LegacyExamReports]]
]
LegacyCourseEditionExamReport: TypeAlias = dict[str, LegacyExamReports]


def parse_user_exam_reports(
    reports_by_term: Mapping[str, Mapping[str, Sequence[Mapping[str, Any]]]],
) -> UserExamReportsByTerm:
    return {
        term_id: {
            course_id: [ExamReport.model_validate(report) for report in reports]
            for course_id, reports in courses.items()
        }
        for term_id, courses in reports_by_term.items()
    }


def parse_legacy_user_exam_reports(
    reports_by_term: Mapping[str, Mapping[str, Mapping[str, Any]]],
) -> LegacyUserExamReportsByTerm:
    return {
        term_id: {
            course_id: parse_legacy_course_edition_exam_report(reports)
            for course_id, reports in courses.items()
        }
        for term_id, courses in reports_by_term.items()
    }


def parse_legacy_course_edition_exam_report(
    exam_report_data: Mapping[str, Any],
) -> LegacyCourseEditionExamReport:
    return {
        key: _parse_legacy_exam_reports(key, value)
        for key, value in exam_report_data.items()
    }


def _parse_legacy_exam_reports(key: str, value: Any) -> LegacyExamReports:
    if not isinstance(value, dict):
        return _parse_legacy_exam_report(value)
    # ``course_units_exams`` and ``course_units_grades`` are dictionaries by the ID of the course unit.
    if key.startswith("course_units_") or all(
        isinstance(reports, list) for reports in value.values()
    ):
        return {
            unit_id: _parse_legacy_exam_report(reports)
            for unit_id, reports in value.items()
        }
    return ExamReport.model_validate(value)


def _parse_legacy_exam_report(value: Any) -> ExamReport | list[ExamReport] | None:
    if value is None:
        return None
    if isinstance(value, list):
        return [ExamReport.model_validate(report) for report in value]
    return ExamReport.model_validate(value)
