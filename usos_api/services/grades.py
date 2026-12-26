from typing import Any, TypedDict

from ..models import CourseEditionGrades, Grade, GradeType
from .base import Fields, Service


class CourseGrades(TypedDict):
    """The grades of a course: by course unit and exam session, and for the whole course."""

    course_units_grades: dict[str, dict[str, Grade]]
    course_grades: list[Grade]


class GradeService(Service):
    """
    Final grades of the current user, and the types of grades.
    """

    async def get_grades_by_terms(
        self, term_ids: list[str] | str, fields: list[str] | None = None
    ) -> dict[str, dict[str, CourseGrades]]:
        """
        Get grades by terms.

        USOS API: `grades/terms2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#terms2>`__, scopes: ``grades``.

        :param term_ids: The IDs of the terms to get grades for, or a single term ID.
        :param fields: The fields to include in the response.
        :return: The grades.
        """
        term_ids = [term_ids] if isinstance(term_ids, str) else term_ids
        if not term_ids:
            return {}
        fields = fields or [
            "value_symbol",
            "passes",
            "value_description",
            "exam_id",
            "exam_session_number",
            "counts_into_average",
        ]

        response = await self.connection.post(
            "services/grades/terms2",
            term_ids=term_ids,
            fields=fields,
        )

        new_response = {}
        for term_id, courses in response.items():
            new_response[term_id] = self._process_courses(courses or {})

        return new_response

    def _process_courses(self, courses: dict[str, Any]) -> dict[str, CourseGrades]:
        """
        Process courses to extract grades.

        :param courses: The courses to process.
        :return: The processed courses with grades.
        """
        processed_courses: dict[str, CourseGrades] = {}
        for course_id, grades in courses.items():
            course_units_grades = self._process_course_units_grades(
                grades["course_units_grades"] or {}
            )
            course_grades = self._process_course_grades(grades["course_grades"] or [])
            processed_courses[course_id] = {
                "course_units_grades": course_units_grades,
                "course_grades": course_grades,
            }
        return processed_courses

    def _process_course_units_grades(
        self, course_units_grades: dict[str, Any]
    ) -> dict[str, dict[str, Grade]]:
        """
        Process course units grades.

        :param course_units_grades: The course units grades to process.
        :return: The processed course units grades.
        """
        processed_units_grades = {}
        for unit_id, units in course_units_grades.items():
            processed_units_grades[unit_id] = {
                exam_session_number: Grade(**grade)
                for unit in units
                for exam_session_number, grade in unit.items()
                if grade
            }
        return processed_units_grades

    def _process_course_grades(self, course_grades: list[Any]) -> list[Grade]:
        """
        Process course grades.

        :param course_grades: The course grades to process.
        :return: The processed course grades.
        """
        return [
            Grade(**grade)
            for session in course_grades
            for grade in session.values()
            if grade
        ]

    async def get_grade(
        self,
        exam_id: str | int,
        session_number: int,
        user_id: str | int | None = None,
        fields: Fields = None,
    ) -> Grade | None:
        """
        Get the grade from one session of an exam report.

        USOS API: `grades/grade <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade>`__, scopes: ``grades``.

        :param exam_id: ID of the exam report.
        :param session_number: The number of the session.
        :param user_id: ID of the user; the current user if left out.
        :param fields: The fields you want to get.
        :return: The grade, or None if there is none.
        """
        response = await self.connection.post(
            "services/grades/grade",
            exam_id=exam_id,
            exam_session_number=session_number,
            user_id=user_id,
            fields=fields,
        )
        return None if response is None else Grade.model_validate(response)

    async def get_exam_grades(
        self,
        exam_id: str | int,
        user_id: str | int | None = None,
        fields: Fields = None,
    ) -> dict[str, Grade]:
        """
        Get the grades from all sessions of an exam report.

        USOS API: `grades/exam <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#exam>`__, scopes: ``grades``.

        :param exam_id: ID of the exam report.
        :param user_id: ID of the user; the current user if left out.
        :param fields: The fields you want to get.
        :return: The grades by session number; sessions without a grade are left out.
        """
        response = await self.connection.post(
            "services/grades/exam", exam_id=exam_id, user_id=user_id, fields=fields
        )
        return {
            key: Grade.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_course_edition_grades(
        self,
        course_id: str,
        term_id: str,
        fields: Fields = None,
    ) -> CourseEditionGrades:
        """
        Get the grades of the current user from a course edition.

        USOS API: `grades/course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#course_edition2>`__, scopes: ``grades``.

        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :param fields: The fields you want to get.
        :return: The grades from the course and from its units.
        """
        response = await self.connection.post(
            "services/grades/course_edition2",
            course_id=course_id,
            term_id=term_id,
            fields=fields,
        )
        return CourseEditionGrades.model_validate(response)

    async def get_latest_grades(
        self,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Grade]:
        """
        Get the grades of the current user that were added or changed lately, the newest first.

        USOS API: `grades/latest <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#latest>`__, scopes: ``grades``.

        :param days: How many days back to look; 7 if left out.
        :param fields: The fields you want to get.
        :return: The grades.
        """
        response = await self.connection.post(
            "services/grades/latest", days=days, fields=fields
        )
        return [Grade.model_validate(item) for item in response]

    async def get_grade_types_index(
        self,
        fields: Fields = None,
    ) -> list[GradeType]:
        """
        Get all grade types.

        USOS API: `grades/grade_type_index <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type_index>`__.

        :param fields: The fields you want to get.
        :return: The grade types.
        """
        response = await self.connection.post(
            "services/grades/grade_type_index", fields=fields
        )
        return [GradeType.model_validate(item) for item in response]

    async def get_grade_type(
        self,
        grade_type_id: str,
        fields: Fields = None,
    ) -> GradeType:
        """
        Get a grade type.

        USOS API: `grades/grade_type <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_type>`__.

        :param grade_type_id: Identifier of the type.
        :param fields: The fields you want to get.
        :return: The grade type.
        """
        response = await self.connection.post(
            "services/grades/grade_type", grade_type_id=grade_type_id, fields=fields
        )
        return GradeType.model_validate(response)

    async def get_grade_types(
        self,
        grade_type_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, GradeType]:
        """
        Get several grade types.

        USOS API: `grades/grade_types <https://apps.usos.pwr.edu.pl/developers/api/services/grades/#grade_types>`__.

        :param grade_type_ids: The grade type IDs.
        :param fields: The fields you want to get.
        :return: The grade types by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/grades/grade_types", grade_type_ids=grade_type_ids, fields=fields
        )
        return {
            key: GradeType.model_validate(value)
            for key, value in response.items()
            if value is not None
        }
