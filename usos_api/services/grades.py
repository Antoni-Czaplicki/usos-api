from typing import Any, TypedDict

from ..models import Grade
from .base import Service


class CourseGrades(TypedDict):
    """The grades of a course: by course unit and exam session, and for the whole course."""

    course_units_grades: dict[str, dict[str, Grade]]
    course_grades: list[Grade]


class GradeService(Service):
    """
    A service for grade-related operations.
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
