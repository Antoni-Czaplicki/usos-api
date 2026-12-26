from datetime import datetime

from ..models import (
    Attendance,
    AttendanceList,
    AttendanceQRCode,
    AttendanceRegistrationConfig,
    AttendanceSummary,
    StudentAttendance,
)
from .base import Fields, Service


class AttendanceService(Service):
    """
    Attendance lists. The whole module is in beta, and some universities have an older version of it.
    """

    async def get_attendance_list(
        self,
        list_id: str,
        fields: Fields = None,
    ) -> AttendanceList:
        """
        Get an attendance list.

        USOS API: `attendance/attendance_list2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_list2>`__.

        :param list_id: ID of the list.
        :param fields: The fields you want to get.
        :return: The attendance list.
        """
        response = await self.connection.post(
            "services/attendance/attendance_list2", list_id=list_id, fields=fields
        )
        return AttendanceList.model_validate(response)

    async def get_attendance_lists(
        self,
        list_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, AttendanceList]:
        """
        Get several attendance lists.

        USOS API: `attendance/attendance_lists2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_lists2>`__.

        :param list_ids: IDs of the lists.
        :param fields: The fields you want to get.
        :return: The attendance lists by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/attendance/attendance_lists2", list_ids=list_ids, fields=fields
        )
        return {
            key: AttendanceList.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_lists_of_course_unit(
        self,
        course_unit_id: str,
        general_only: bool | None = None,
        fields: Fields = None,
    ) -> list[AttendanceList]:
        """
        Get the attendance lists of a course unit as a lecturer.

        USOS API: `attendance/course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#course_unit>`__, scopes: ``staff_perspective``.

        :param course_unit_id: ID of the course unit.
        :param general_only: Only the lists that do not belong to a group.
        :param fields: The fields you want to get.
        :return: The attendance lists.
        """
        response = await self.connection.post(
            "services/attendance/course_unit",
            course_unit_id=course_unit_id,
            general_only=general_only,
            fields=fields,
        )
        return [AttendanceList.model_validate(item) for item in response]

    async def get_lists_of_group(
        self,
        course_unit_id: str,
        group_number: int,
        fields: Fields = None,
    ) -> list[AttendanceList]:
        """
        Get the attendance lists of a class group as a lecturer.

        USOS API: `attendance/group2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#group2>`__, scopes: ``staff_perspective``.

        :param course_unit_id: ID of the course unit.
        :param group_number: The number of the group within the course unit.
        :param fields: The fields you want to get.
        :return: The attendance lists.
        """
        response = await self.connection.post(
            "services/attendance/group2",
            course_unit_id=course_unit_id,
            group_number=group_number,
            fields=fields,
        )
        return [AttendanceList.model_validate(item) for item in response]

    async def get_lists_of_lecturer(
        self,
        fields: Fields = None,
    ) -> list[AttendanceList]:
        """
        Get all attendance lists of the current user as a lecturer.

        USOS API: `attendance/user2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#user2>`__, scopes: ``staff_perspective``.

        :param fields: The fields you want to get.
        :return: The attendance lists.
        """
        response = await self.connection.post(
            "services/attendance/user2", fields=fields
        )
        return [AttendanceList.model_validate(item) for item in response]

    async def get_attendances(
        self,
        list_id: str,
        student_ids: list[str] | None = None,
        include_non_members: bool | None = None,
        fields: Fields = None,
    ) -> list[Attendance]:
        """
        Get the entries of an attendance list.

        USOS API: `attendance/attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance>`__.

        :param list_id: ID of the list.
        :param student_ids: Only these students.
        :param include_non_members: Also students who are no longer on the list.
        :param fields: The fields you want to get.
        :return: The entries.
        """
        response = await self.connection.post(
            "services/attendance/attendance",
            list_id=list_id,
            student_ids=student_ids,
            include_non_members=include_non_members,
            fields=fields,
        )
        return [Attendance.model_validate(item) for item in response]

    async def get_student_attendances(
        self,
        course_unit_id: str,
        student_id: str | None = None,
        fields: Fields = None,
    ) -> list[StudentAttendance]:
        """
        Get the attendance of a student at the meetings of a course unit.

        USOS API: `attendance/student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#student_attendances>`__.

        :param course_unit_id: ID of the course unit.
        :param student_id: ID of the student; the current user if left out.
        :param fields: The fields you want to get.
        :return: The attendance lists with the entry of the student.
        """
        response = await self.connection.post(
            "services/attendance/student_attendances",
            course_unit_id=course_unit_id,
            student_id=student_id,
            fields=fields,
        )
        return [StudentAttendance.model_validate(item) for item in response]

    async def get_summaries(
        self,
        course_unit_id: str,
        student_ids: list[str] | None = None,
        fields: Fields = None,
    ) -> list[AttendanceSummary]:
        """
        Get how often students were present at the meetings of a course unit.

        USOS API: `attendance/attendance_summaries <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_summaries>`__, scopes: ``staff_perspective``.

        :param course_unit_id: ID of the course unit.
        :param student_ids: Only these students.
        :param fields: The fields you want to get.
        :return: The summaries.
        """
        response = await self.connection.post(
            "services/attendance/attendance_summaries",
            course_unit_id=course_unit_id,
            student_ids=student_ids,
            fields=fields,
        )
        return [AttendanceSummary.model_validate(item) for item in response]

    async def get_registration_config(
        self,
        list_id: str,
        fields: Fields = None,
    ) -> AttendanceRegistrationConfig:
        """
        Get the ways in which students can register their attendance on a list.

        USOS API: `attendance/attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#attendance_registration_config>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        :param fields: The fields you want to get.
        :return: The settings.
        """
        response = await self.connection.post(
            "services/attendance/attendance_registration_config",
            list_id=list_id,
            fields=fields
            or [
                "is_qr_allowed",
                "is_code_allowed",
                "qr_lifespan",
                "start_date",
                "end_date",
                "code",
            ],
        )
        return AttendanceRegistrationConfig.model_validate(response)

    async def get_qr_code(
        self,
        list_id: str,
        fields: Fields = None,
    ) -> AttendanceQRCode:
        """
        Get the content of the QR code with which students register their attendance. A new code is made if there is none or the last one has expired.

        USOS API: `attendance/get_qr_code <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#get_qr_code>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        :param fields: The fields you want to get.
        :return: The code.
        """
        response = await self.connection.post(
            "services/attendance/get_qr_code", list_id=list_id, fields=fields
        )
        return AttendanceQRCode.model_validate(response)

    async def register_attendance(
        self,
        code: str,
        method: str,
        list_id: str | None = None,
        fields: Fields = None,
    ) -> AttendanceList:
        """
        Register the current user as present.

        USOS API: `attendance/register_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#register_attendance>`__.

        :param code: The code from the lecturer.
        :param method: ``code`` if the user typed the code, ``qr_code`` if it was scanned.
        :param list_id: ID of the attendance list, needed with the method ``code``.
        :param fields: The fields you want to get.
        :return: The attendance list.
        """
        response = await self.connection.post(
            "services/attendance/register_attendance",
            code=code,
            method=method,
            list_id=list_id,
            fields=fields,
        )
        return AttendanceList.model_validate(response)

    async def create_attendance_list(
        self,
        course_unit_id: str,
        date: datetime,
        mode: str,
        group_number: int | None = None,
    ) -> str:
        """
        Make an attendance list.

        USOS API: `attendance/create_attendance_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_attendance_list>`__, scopes: ``staff_perspective``.

        :param course_unit_id: ID of the course unit.
        :param date: The date and time of the meeting.
        :param mode: How the meeting is held: ``intramural``, ``remote`` or ``hybrid``.
        :param group_number: The number of the group within the course unit.
        :return: ID of the attendance list.
        """
        response = await self.connection.post(
            "services/attendance/create_attendance_list",
            course_unit_id=course_unit_id,
            date=date,
            mode=mode,
            group_number=group_number,
        )
        return str(response["list_id"])

    async def create_lists_from_timetable(
        self,
        course_unit_id: str,
        group_numbers: list[int],
        default_mode: str,
        dry_run: bool | None = None,
    ) -> int | None:
        """
        Make attendance lists for all meetings of class groups from the timetable.

        USOS API: `attendance/create_from_tt2 <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#create_from_tt2>`__, scopes: ``staff_perspective``.

        :param course_unit_id: ID of the course unit.
        :param group_numbers: The numbers of the groups within the course unit.
        :param default_mode: How the meetings are held: ``intramural``, ``remote`` or ``hybrid``.
        :param dry_run: Only count the lists and do not make them.
        :return: The number of lists that would be made with ``dry_run``, otherwise None.
        """
        response = await self.connection.post(
            "services/attendance/create_from_tt2",
            course_unit_id=course_unit_id,
            group_numbers=group_numbers,
            default_mode=default_mode,
            dry_run=dry_run,
        )
        number: int | None = response.get("lists_number")
        return number

    async def change_list_mode(
        self,
        list_id: str,
        mode: str,
    ) -> None:
        """
        Change how the meeting of an attendance list is held. The list has to be empty.

        USOS API: `attendance/change_list_mode <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#change_list_mode>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        :param mode: How the meeting is held: ``intramural``, ``remote`` or ``hybrid``.
        """
        await self.connection.post(
            "services/attendance/change_list_mode", list_id=list_id, mode=mode
        )

    async def delete_attendance_list(
        self,
        list_id: str,
    ) -> None:
        """
        Delete an attendance list. The list has to be empty.

        USOS API: `attendance/delete_list <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_list>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        """
        await self.connection.post("services/attendance/delete_list", list_id=list_id)

    async def update_attendance(
        self,
        list_id: str,
        student_id: str,
        attendance_mode: str,
        comment: str | None = None,
    ) -> None:
        """
        Change the entry of a student on an attendance list.

        USOS API: `attendance/update_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        :param student_id: ID of the student.
        :param attendance_mode: ``intramural``, ``remote``, ``justified_absence`` or ``absence``.
        :param comment: A comment.
        """
        await self.connection.post(
            "services/attendance/update_attendance",
            list_id=list_id,
            student_id=student_id,
            attendance_mode=attendance_mode,
            comment=comment,
        )

    async def update_attendances(
        self,
        list_id: str,
        attendance_mode: str,
        target_group: str | None = None,
    ) -> None:
        """
        Change the entries of many students on an attendance list at once. Comments stay as they are.

        USOS API: `attendance/update_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendances>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        :param attendance_mode: ``intramural``, ``remote``, ``justified_absence`` or ``absence``.
        :param target_group: ``all`` students or only those with ``unknown_status``; the latter if left out.
        """
        await self.connection.post(
            "services/attendance/update_attendances",
            list_id=list_id,
            attendance_mode=attendance_mode,
            target_group=target_group,
        )

    async def update_student_attendances(
        self,
        course_unit_id: str,
        attendance_mode: str,
        student_id: str | None = None,
        target_lists: str | None = None,
    ) -> None:
        """
        Change the entries of a student on all lists of a course unit at once.

        USOS API: `attendance/update_student_attendances <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_student_attendances>`__, scopes: ``staff_perspective``.

        :param course_unit_id: ID of the course unit.
        :param attendance_mode: ``presence``, ``absence`` or ``justified_absence``.
        :param student_id: ID of the student.
        :param target_lists: ``all`` lists or only those with ``unknown_status``; the latter if left out.
        """
        await self.connection.post(
            "services/attendance/update_student_attendances",
            course_unit_id=course_unit_id,
            attendance_mode=attendance_mode,
            student_id=student_id,
            target_lists=target_lists,
        )

    async def delete_attendance(
        self,
        list_id: str,
        student_id: str,
    ) -> None:
        """
        Delete the entry of a student from an attendance list.

        USOS API: `attendance/delete_attendance <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#delete_attendance>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        :param student_id: ID of the student.
        """
        await self.connection.post(
            "services/attendance/delete_attendance",
            list_id=list_id,
            student_id=student_id,
        )

    async def update_registration_config(
        self,
        list_id: str,
        is_qr_allowed: bool,
        is_code_allowed: bool,
        qr_lifespan: int,
        start_date: datetime,
        end_date: datetime,
        code: str | None = None,
    ) -> None:
        """
        Change the ways in which students can register their attendance on a list.

        USOS API: `attendance/update_attendance_registration_config <https://apps.usos.pwr.edu.pl/developers/api/services/attendance/#update_attendance_registration_config>`__, scopes: ``staff_perspective``.

        :param list_id: ID of the list.
        :param is_qr_allowed: Let students register with a QR code.
        :param is_code_allowed: Let students register by typing a code.
        :param qr_lifespan: How many seconds a QR code is valid.
        :param start_date: When the registration opens.
        :param end_date: When the registration closes.
        :param code: The code that students type, needed if ``is_code_allowed`` is true.
        """
        await self.connection.post(
            "services/attendance/update_attendance_registration_config",
            list_id=list_id,
            is_qr_allowed=is_qr_allowed,
            is_code_allowed=is_code_allowed,
            qr_lifespan=qr_lifespan,
            start_date=start_date,
            end_date=end_date,
            code=code,
        )
