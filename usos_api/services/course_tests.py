from typing import Any

from ..models import CourseTest, CourseTestNode, StudentPoints, StudentTestGrade
from .base import Fields, Service


class CourseTestService(Service):
    """
    Course tests: the points and grades that students get during a course.
    """

    async def get_student_tests(
        self,
        active_terms_only: bool | None = None,
        fields: Fields = None,
    ) -> list[CourseTest]:
        """
        Get the tests of the courses that the current user attends.

        USOS API: `crstests/participant2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#participant2>`__, scopes: ``crstests``.

        :param active_terms_only: Only tests from active terms; true if left out.
        :param fields: The fields you want to get.
        :return: The course tests.
        """
        response = await self.connection.post(
            "services/crstests/participant2",
            active_terms_only=active_terms_only,
            fields=fields,
        )
        return [CourseTest.model_validate(item) for item in response]

    async def get_lecturer_tests(
        self,
        active_terms_only: bool | None = None,
        include_templates: bool | None = None,
        fields: Fields = None,
    ) -> list[CourseTest]:
        """
        Get the tests that the current user can grade as a lecturer.

        USOS API: `crstests/lecturer2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#lecturer2>`__, scopes: ``crstests``.

        :param active_terms_only: Only tests from active terms; true if left out.
        :param include_templates: Also templates of tests.
        :param fields: The fields you want to get.
        :return: The course tests.
        """
        response = await self.connection.post(
            "services/crstests/lecturer2",
            active_terms_only=active_terms_only,
            include_templates=include_templates,
            fields=fields,
        )
        return [CourseTest.model_validate(item) for item in response]

    async def get_tests_of_student(
        self,
        student_id: str,
        fields: Fields = None,
    ) -> list[CourseTest]:
        """
        Get the tests of a student that the current user can see as a lecturer.

        USOS API: `crstests/examinee <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#examinee>`__, scopes: ``crstests``, ``staff_perspective``.

        :param student_id: ID of the student.
        :param fields: The fields you want to get.
        :return: The course tests.
        """
        response = await self.connection.post(
            "services/crstests/examinee", student_id=student_id, fields=fields
        )
        return [CourseTest.model_validate(item) for item in response]

    async def get_test(
        self,
        test_id: str,
        fields: Fields = None,
    ) -> CourseTest:
        """
        Get a test.

        USOS API: `crstests/course_test <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#course_test>`__, scopes: ``crstests``.

        :param test_id: ID of the test.
        :param fields: The fields you want to get.
        :return: The course test.
        """
        response = await self.connection.post(
            "services/crstests/course_test", id=test_id, fields=fields
        )
        return CourseTest.model_validate(response)

    async def get_node(
        self,
        node_id: str,
        fields: Fields = None,
    ) -> CourseTestNode:
        """
        Get a part of a test with the parts below it.

        USOS API: `crstests/node2 <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node2>`__, scopes: ``crstests``.

        :param node_id: ID of the part of the test.
        :param fields: The fields you want to get.
        :return: The course test node.
        """
        response = await self.connection.post(
            "services/crstests/node2", node_id=node_id, fields=fields
        )
        return CourseTestNode.model_validate(response)

    async def get_points(
        self,
        node_id: str,
        fields: Fields = None,
    ) -> StudentPoints:
        """
        Get the points of the current user in a task.

        USOS API: `crstests/student_point <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_point>`__, scopes: ``crstests``.

        :param node_id: ID of the part of the test.
        :param fields: The fields you want to get.
        :return: The student points.
        """
        response = await self.connection.post(
            "services/crstests/student_point", node_id=node_id, fields=fields
        )
        return StudentPoints.model_validate(response)

    async def get_grade(
        self,
        node_id: str,
        fields: Fields = None,
    ) -> StudentTestGrade:
        """
        Get a grade of the current user from a test.

        USOS API: `crstests/student_grade <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#student_grade>`__, scopes: ``crstests``.

        :param node_id: ID of the part of the test.
        :param fields: The fields you want to get.
        :return: The student test grade.
        """
        response = await self.connection.post(
            "services/crstests/student_grade", node_id=node_id, fields=fields
        )
        return StudentTestGrade.model_validate(response)

    async def update_points(
        self,
        new_points: dict[str, dict[str, Any]],
        node_id: str,
    ) -> None:
        """
        Give points to students. Points that somebody else changed in the meantime are not overwritten, the API answers with an error.

        USOS API: `crstests/update_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_points>`__, scopes: ``crstests``, ``staff_perspective``.

        :param new_points: The new points by the ID of the student, in the form that the reference describes.
        :param node_id: ID of the part of the test.
        """
        await self.connection.post(
            "services/crstests/update_points", new_points=new_points, node_id=node_id
        )

    async def update_grades(
        self,
        node_id: str,
        new_grades: dict[str, dict[str, Any]],
    ) -> None:
        """
        Give grades to students. Grades that somebody else changed in the meantime are not overwritten, the API answers with an error.

        USOS API: `crstests/update_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#update_grades>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the part of the test.
        :param new_grades: The new grades by the ID of the student, in the form that the reference describes.
        """
        await self.connection.post(
            "services/crstests/update_grades", node_id=node_id, new_grades=new_grades
        )
