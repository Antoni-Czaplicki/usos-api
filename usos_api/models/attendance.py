from datetime import datetime

from .course import CourseUnit
from .user import User
from .base import Unconfirmed, USOSModel


class AttendanceRegistrationConfig(USOSModel):
    """
    Class representing the ways in which students can register their attendance on a list.
    """

    described_by = ("attendance/attendance_registration_config",)

    warden: Unconfirmed[User] | None = None
    is_qr_allowed: Unconfirmed[str] | None = None
    is_code_allowed: Unconfirmed[str] | None = None
    qr_lifespan: Unconfirmed[int] | None = None
    start_date: Unconfirmed[datetime] | None = None
    end_date: Unconfirmed[datetime] | None = None
    code: Unconfirmed[str] | None = None


class AttendanceQRCode(USOSModel):
    """
    Class representing the content of a QR code with which students register their attendance.
    """

    described_by = ("attendance/get_qr_code",)

    code: Unconfirmed[str] | None = None
    expire_date: Unconfirmed[datetime] | None = None


class AttendanceList(USOSModel):
    """
    Class representing the attendance list of one meeting of a class group.
    """

    described_by = ("attendance/attendance_list2",)

    id: str | None = None
    course_unit: CourseUnit | None = None
    group_number: Unconfirmed[int] | None = None
    date: datetime | None = None
    has_any_entries: Unconfirmed[bool] | None = None
    mode: str | None = None
    attendance_registration: AttendanceRegistrationConfig | None = None


class Attendance(USOSModel):
    """
    Class representing the attendance of one student at one meeting.
    """

    described_by = ("attendance/attendance",)

    student: User | None = None
    warden: User | None = None
    attendance_mode: str | None = None
    comment: Unconfirmed[str] | None = None


class AttendanceSummary(USOSModel):
    """
    Class representing the attendance of a student at all meetings of a course unit.
    """

    described_by = ("attendance/attendance_summaries",)

    student: User | None = None
    attendances: Unconfirmed[int] | None = None
    absences: Unconfirmed[int] | None = None
    justified_absences: Unconfirmed[int] | None = None
    unknown: Unconfirmed[int] | None = None
    total_attendance: Unconfirmed[float] | None = None
    lists_number: Unconfirmed[int] | None = None
    has_unresolved_entries: Unconfirmed[bool] | None = None


class StudentAttendance(USOSModel):
    """
    Class representing an attendance list with the entry of one student.
    """

    described_by = ("attendance/student_attendances",)

    list: AttendanceList | None = None
    attendance: Attendance | None = None
