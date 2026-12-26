from datetime import date

from ..models import AdmissionCondition, Exam, ExamGroup, ExamSlot, ExaminationSession
from .base import Fields, Service


class ExamService(Service):
    """
    Exams for which students register, with their groups and time slots.
    """

    async def get_student_exams(
        self,
        fields: Fields = None,
    ) -> list[Exam]:
        """
        Get the exams of the current user.

        Without ``fields`` a server can refuse the call, because some of the default fields are only for administrators.
        ``fields=["id", "name", "groups[number]"]`` works.

        USOS API: `exams/student_exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#student_exams>`__, scopes: ``studies``.

        :param fields: The fields you want to get.
        :return: The exams.
        """
        response = await self.connection.post(
            "services/exams/student_exams", fields=fields
        )
        return [Exam.model_validate(item) for item in response]

    async def get_exam(
        self,
        exam_id: str,
        fields: Fields = None,
    ) -> Exam:
        """
        Get an exam.

        USOS API: `exams/exam <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam>`__.

        :param exam_id: ID of the exam.
        :param fields: The fields you want to get.
        :return: The exam.
        """
        response = await self.connection.post(
            "services/exams/exam", id=exam_id, fields=fields
        )
        return Exam.model_validate(response)

    async def get_exams(
        self,
        exam_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, Exam]:
        """
        Get several exams.

        USOS API: `exams/exams <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exams>`__.

        :param exam_ids: IDs of the exams.
        :param fields: The fields you want to get.
        :return: The exams by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/exams/exams", ids=exam_ids, fields=fields
        )
        return {
            key: Exam.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def search_exams(
        self,
        start_date: date,
        end_date: date,
        faculty_id: str | None = None,
        user_related: bool | None = None,
        fields: Fields = None,
    ) -> list[Exam]:
        """
        Find the exams with registration in a period.

        Without ``fields`` a server can refuse the call, because some of the default fields are only for administrators.
        ``fields=["id", "name", "groups[number]"]`` works.

        USOS API: `exams/search_exams_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#search_exams_registrations>`__.

        :param start_date: Only registrations that end after this day.
        :param end_date: Only registrations that start before this day, at most one month later.
        :param faculty_id: Only registrations of this faculty.
        :param user_related: Only registrations for the current user.
        :param fields: The fields you want to get.
        :return: The exams.
        """
        response = await self.connection.post(
            "services/exams/search_exams_registrations",
            start_date=start_date,
            end_date=end_date,
            faculty_id=faculty_id,
            user_related=user_related,
            fields=fields,
        )
        return [Exam.model_validate(item) for item in response]

    async def get_exam_group(
        self,
        exam_id: str,
        group_number: int,
        fields: Fields = None,
    ) -> ExamGroup:
        """
        Get a group of an exam with its slots.

        USOS API: `exams/group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#group>`__.

        :param exam_id: ID of the exam.
        :param group_number: The number of the group within the exam.
        :param fields: The fields you want to get.
        :return: The exam group.
        """
        response = await self.connection.post(
            "services/exams/group",
            exam_id=exam_id,
            group_number=group_number,
            fields=fields,
        )
        return ExamGroup.model_validate(response)

    async def get_exam_group_with_attendees(
        self,
        exam_id: str,
        group_number: int,
        fields: Fields = None,
    ) -> ExamGroup:
        """
        Get a group of an exam with the people who take it.

        USOS API: `exams/exam_group <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#exam_group>`__.

        :param exam_id: ID of the exam.
        :param group_number: The number of the group within the exam.
        :param fields: The fields you want to get.
        :return: The exam group.
        """
        response = await self.connection.post(
            "services/exams/exam_group",
            exam_id=exam_id,
            group_number=group_number,
            fields=fields,
        )
        return ExamGroup.model_validate(response)

    async def get_exam_slot(
        self,
        exam_id: str,
        group_number: int,
        slot_number: int,
        fields: Fields = None,
    ) -> ExamSlot:
        """
        Get a time slot of an exam group.

        USOS API: `exams/slot <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#slot>`__.

        :param exam_id: ID of the exam.
        :param group_number: The number of the group within the exam.
        :param slot_number: The number of the slot.
        :param fields: The fields you want to get.
        :return: The exam slot.
        """
        response = await self.connection.post(
            "services/exams/slot",
            exam_id=exam_id,
            group_number=group_number,
            slot_number=slot_number,
            fields=fields,
        )
        return ExamSlot.model_validate(response)

    async def get_admission_condition(
        self,
        exam_id: str,
        exam_report_id: str,
        fields: Fields = None,
    ) -> AdmissionCondition:
        """
        Get the grade that is needed to be admitted to an exam.

        USOS API: `exams/condition <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#condition>`__.

        :param exam_id: ID of the exam.
        :param exam_report_id: ID of the exam report.
        :param fields: The fields you want to get.
        :return: The admission condition.
        """
        response = await self.connection.post(
            "services/exams/condition",
            exam_id=exam_id,
            examrep_id=exam_report_id,
            fields=fields,
        )
        return AdmissionCondition.model_validate(response)

    async def get_examination_session(
        self,
        session_id: str,
        fields: Fields = None,
    ) -> ExaminationSession:
        """
        Get an examination session.

        USOS API: `exams/examination_session <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_session>`__.

        :param session_id: ID of the examination session.
        :param fields: The fields you want to get.
        :return: The examination session.
        """
        response = await self.connection.post(
            "services/exams/examination_session", id=session_id, fields=fields
        )
        return ExaminationSession.model_validate(response)

    async def get_examination_sessions(
        self,
        session_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, ExaminationSession]:
        """
        Get several examination sessions.

        USOS API: `exams/examination_sessions <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#examination_sessions>`__.

        :param session_ids: IDs of the examination sessions.
        :param fields: The fields you want to get.
        :return: The examination sessions by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/exams/examination_sessions", ids=session_ids, fields=fields
        )
        return {
            key: ExaminationSession.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_administered_sessions(
        self,
        fields: Fields = None,
    ) -> dict[str, list[ExaminationSession]]:
        """
        Get the examination sessions that the current user administers.

        USOS API: `exams/administrator <https://apps.usos.pwr.edu.pl/developers/api/services/exams/#administrator>`__, scopes: ``staff_perspective``.

        :param fields: The fields you want to get.
        :return: The examination sessions by the ID of the faculty.
        """
        response = await self.connection.post(
            "services/exams/administrator", fields=fields
        )
        return {
            key: [ExaminationSession.model_validate(item) for item in value]
            for key, value in response.items()
        }
