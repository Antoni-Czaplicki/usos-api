from datetime import datetime
from typing import Any

from .course import Course
from .exam_report import ExamReport, ExamReportSession, GradeValue
from .geo import Room
from .programme import Faculty
from .term import Term
from .user import User
from .base import Unconfirmed, USOSModel
from .lang_dict import LangDict


class ExamSlot(USOSModel):
    """
    Class representing a time slot of an exam group.
    """

    described_by = ("exams/slot",)

    number: Unconfirmed[int] | None = None
    capacity: Unconfirmed[int] | None = None
    attendees_count: Unconfirmed[int] | None = None
    attendees: list[str] | None = None
    start: Unconfirmed[datetime] | None = None
    end: Unconfirmed[datetime] | None = None


class ExamGroup(USOSModel):
    """
    Class representing a group of an exam: people who take it in the same room and time.
    """

    described_by = (
        "exams/group",
        "exams/exam_group",
    )

    exam_id: str | None = None
    number: Unconfirmed[int] | None = None
    exam_start: datetime | None = None
    exam_end: datetime | None = None
    capacity: Unconfirmed[int] | None = None
    number_of_slots: Unconfirmed[int] | None = None
    slots: list[ExamSlot] | None = None
    examiners: list[dict[str, Any]] | None = None
    room: Room | None = None
    is_examiner: bool | None = None
    register_until: datetime | None = None
    unregister_until: datetime | None = None
    registration_start: datetime | None = None
    attendees: list[User] | None = None


class AdmissionCondition(USOSModel):
    """
    Class representing a grade that is needed to be admitted to an exam.
    """

    described_by = ("exams/condition",)

    examrep: ExamReport | None = None
    grade_value: Unconfirmed[GradeValue] | None = None


class Exam(USOSModel):
    """
    Class representing an exam for which students register.
    """

    described_by = ("exams/exam",)

    id: str | None = None
    examination_session_id: str | None = None
    term: Term | None = None
    course: Course | str | None = (
        None  # The reference calls it an ID and links to an object
    )
    registration_start: datetime | None = None
    registration_end: datetime | None = None
    examiners_visible: bool | None = None
    name: LangDict | None = None
    description: LangDict | None = None
    groups: list[ExamGroup] | None = None
    code: Unconfirmed[str] | None = None
    has_priorities: bool | None = None
    preferences_limit: Unconfirmed[int] | None = None
    micro_round_length: Unconfirmed[int] | None = None
    micro_break_length: Unconfirmed[int] | None = None
    register_until: datetime | None = None
    unregister_until: datetime | None = None
    exchange_until: datetime | None = None
    examrep_session: ExamReportSession | None = None
    students_count: Unconfirmed[int] | None = None
    admission_conditions: dict[str, AdmissionCondition] | None = None
    admitted_students: list[str] | None = None
    unadmitted_students: dict[str, list[str]] | None = None


class ExaminationSession(USOSModel):
    """
    Class representing an examination session: the exams of one faculty in one period.
    """

    described_by = ("exams/examination_session",)

    id: str | None = None
    name: LangDict | None = None
    description: LangDict | None = None
    status: Unconfirmed[str] | None = None
    exams: list[Exam] | None = None
    faculty: Faculty | None = None
