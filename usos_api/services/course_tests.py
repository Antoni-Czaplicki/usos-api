from typing import Any

from ..models import (
    AlgorithmResult,
    CourseTest,
    CourseTestNode,
    FolderNodeDetails,
    GradeNodeDetails,
    NodeGrade,
    NodePoints,
    NodeStats,
    StudentPoints,
    StudentTestGrade,
    TaskNodeDetails,
)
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

    async def get_task_details(
        self,
        node_id: str,
        fields: Fields = None,
    ) -> TaskNodeDetails:
        """
        Get what only a task has: the limits of points and the algorithm.

        USOS API: `crstests/task_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#task_node_details>`__, scopes: ``crstests``.

        :param node_id: ID of the task.
        :param fields: The fields you want to get.
        :return: The details.
        """
        response = await self.connection.post(
            "services/crstests/task_node_details", id=node_id, fields=fields
        )
        return TaskNodeDetails.model_validate(response)

    async def get_folder_details(
        self,
        node_id: str,
        fields: Fields = None,
    ) -> FolderNodeDetails:
        """
        Get what only a folder has: the sums of points.

        USOS API: `crstests/folder_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#folder_node_details>`__, scopes: ``crstests``.

        :param node_id: ID of the folder.
        :param fields: The fields you want to get.
        :return: The details.
        """
        response = await self.connection.post(
            "services/crstests/folder_node_details",
            id=node_id,
            fields=fields or ["points_min", "points_max", "students_points"],
        )
        return FolderNodeDetails.model_validate(response)

    async def get_grade_details(
        self,
        node_id: str,
        fields: Fields = None,
    ) -> GradeNodeDetails:
        """
        Get what only a grade has: its type and the algorithm.

        USOS API: `crstests/grade_node_details <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#grade_node_details>`__, scopes: ``crstests``.

        :param node_id: ID of the part of the test with the grade.
        :param fields: The fields you want to get.
        :return: The details.
        """
        response = await self.connection.post(
            "services/crstests/grade_node_details",
            id=node_id,
            fields=fields
            or [
                "grade_type",
                "dependencies",
                "variables",
                "algorithm",
                "algorithm_description",
                "students_grade",
            ],
        )
        return GradeNodeDetails.model_validate(response)

    async def get_node_stats(
        self,
        node_id: str,
    ) -> list[NodeStats]:
        """
        Get how often each value was given in a part of a test.

        USOS API: `crstests/node_stats <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#node_stats>`__, scopes: ``crstests``.

        :param node_id: ID of the part of the test.
        :return: The values with their numbers.
        """
        response = await self.connection.post(
            "services/crstests/node_stats", node_id=node_id
        )
        return [NodeStats.model_validate(item) for item in response]

    async def get_points_of_nodes(
        self,
        node_ids: list[str],
    ) -> list[NodePoints]:
        """
        Get the points of the current user in several tasks at once.

        USOS API: `crstests/user_points <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_points>`__, scopes: ``crstests``.

        :param node_ids: IDs of the tasks, all from one test.
        :return: The points; tasks without points are left out.
        """
        response = await self.connection.post(
            "services/crstests/user_points", node_ids=node_ids
        )
        return [NodePoints.model_validate(item) for item in response]

    async def get_grades_of_nodes(
        self,
        node_ids: list[str],
    ) -> list[NodeGrade]:
        """
        Get several grades of the current user from a test at once.

        USOS API: `crstests/user_grades <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#user_grades>`__, scopes: ``crstests``, ``grades``.

        :param node_ids: IDs of the parts with grades, all from one test.
        :return: The grades; parts without a grade are left out.
        """
        response = await self.connection.post(
            "services/crstests/user_grades", node_ids=node_ids
        )
        return [NodeGrade.model_validate(item) for item in response]

    async def get_groups(
        self,
        root_id: str,
    ) -> list[dict[str, Any]]:
        """
        Get the class groups of a test.

        USOS API: `crstests/groups <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#groups>`__.

        :param root_id: ID of the root of the test.
        :return: Dictionaries with ``course_unit_id`` and ``group_number``.
        """
        response = await self.connection.post(
            "services/crstests/groups", root_id=root_id
        )
        return list(response)

    async def get_public_templates(
        self,
    ) -> list[dict[str, Any]]:
        """
        Get all public templates of tests.

        USOS API: `crstests/public_templates <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#public_templates>`__.

        :return: The roots of the templates as they came.
        """
        response = await self.connection.post("services/crstests/public_templates")
        return list(response)

    async def test_algorithm(
        self,
        node_id: str,
        algorithm: str,
        variables: str | None = None,
        parameters: str | None = None,
    ) -> AlgorithmResult:
        """
        Try an algorithm for points or grades without saving it.

        USOS API: `crstests/test_algorithm <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#test_algorithm>`__, scopes: ``crstests``.

        :param node_id: ID of the task or the grade.
        :param algorithm: The source of the algorithm.
        :param variables: The variables of the algorithm.
        :param parameters: The values of the variables, for example ``a=1;b=2``.
        :return: The result.
        """
        response = await self.connection.post(
            "services/crstests/test_algorithm",
            node_id=node_id,
            algorithm=algorithm,
            variables=variables,
            parameters=parameters,
        )
        return AlgorithmResult.model_validate(response)

    async def subscribe(
        self,
        node_id: str,
    ) -> None:
        """
        Give the current user access to a test as a lecturer of the course.

        USOS API: `crstests/subscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#subscribe>`__.

        :param node_id: ID of the root of the test.
        """
        await self.connection.post("services/crstests/subscribe", node_id=node_id)

    async def unsubscribe(
        self,
        node_id: str,
    ) -> None:
        """
        Take away the access of the current user to a test.

        USOS API: `crstests/unsubscribe <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#unsubscribe>`__.

        :param node_id: ID of the root of the test.
        """
        await self.connection.post("services/crstests/unsubscribe", node_id=node_id)

    async def update_test(
        self,
        node_id: str,
        name_pl: str | None = None,
        name_en: str | None = None,
        description_pl: str | None = None,
        description_en: str | None = None,
        results_visible_to_students: bool | None = None,
        rules_visible_to_students: bool | None = None,
        is_public: bool | None = None,
        limit_to_groups: str | None = None,
    ) -> None:
        """
        Change a test. What is left out stays as it is.

        USOS API: `crstests/change_root_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_properties>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the root of the test.
        :param name_pl: The Polish name.
        :param name_en: The English name.
        :param description_pl: The Polish description.
        :param description_en: The English description.
        :param results_visible_to_students: Show the results to students.
        :param rules_visible_to_students: Show the rules to students.
        :param is_public: Show the template to other users; only for templates.
        :param limit_to_groups: The class groups that have the test, for example ``(1234|1)``, or ``false`` for all groups.
        """
        await self.connection.post(
            "services/crstests/change_root_node_properties",
            node_id=node_id,
            name_pl=name_pl,
            name_en=name_en,
            description_pl=description_pl,
            description_en=description_en,
            results_visible_to_students=results_visible_to_students,
            rules_visible_to_students=rules_visible_to_students,
            public=is_public,
            limit_to_groups=limit_to_groups,
        )

    async def update_folder(
        self,
        node_id: str,
        name_pl: str | None = None,
        name_en: str | None = None,
        description_pl: str | None = None,
        description_en: str | None = None,
        results_visible_to_students: bool | None = None,
        rules_visible_to_students: bool | None = None,
    ) -> None:
        """
        Change a folder of a test. What is left out stays as it is.

        USOS API: `crstests/change_folder_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_properties>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the folder.
        :param name_pl: The Polish name.
        :param name_en: The English name.
        :param description_pl: The Polish description.
        :param description_en: The English description.
        :param results_visible_to_students: Show the results to students.
        :param rules_visible_to_students: Show the rules to students.
        """
        await self.connection.post(
            "services/crstests/change_folder_node_properties",
            node_id=node_id,
            name_pl=name_pl,
            name_en=name_en,
            description_pl=description_pl,
            description_en=description_en,
            results_visible_to_students=results_visible_to_students,
            rules_visible_to_students=rules_visible_to_students,
        )

    async def update_task(
        self,
        node_id: str,
        name_pl: str | None = None,
        name_en: str | None = None,
        results_visible_to_students: bool | None = None,
        rules_visible_to_students: bool | None = None,
        algorithm: str | None = None,
        variables: str | None = None,
        dependencies: dict[str, str] | None = None,
        algorithm_description_pl: str | None = None,
        algorithm_description_en: str | None = None,
        points_precision: int | None = None,
        points_min: float | None = None,
        points_max: float | None = None,
    ) -> None:
        """
        Change a task of a test. What is left out stays as it is.

        USOS API: `crstests/change_task_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_properties>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the task.
        :param name_pl: The Polish name.
        :param name_en: The English name.
        :param results_visible_to_students: Show the results to students.
        :param rules_visible_to_students: Show the rules to students.
        :param algorithm: The source of the algorithm that works out the value.
        :param variables: The variables of the algorithm.
        :param dependencies: The names of other parts of the test in the algorithm, by the ID of the part.
        :param algorithm_description_pl: The Polish description of the algorithm.
        :param algorithm_description_en: The English description of the algorithm.
        :param points_precision: The number of digits after the decimal point, from 0 to 3.
        :param points_min: The lowest number of points, 0 or less.
        :param points_max: The highest number of points, more than 0.
        """
        await self.connection.post(
            "services/crstests/change_task_node_properties",
            node_id=node_id,
            name_pl=name_pl,
            name_en=name_en,
            results_visible_to_students=results_visible_to_students,
            rules_visible_to_students=rules_visible_to_students,
            algorithm=algorithm,
            variables=variables,
            dependencies=dependencies,
            algorithm_description_pl=algorithm_description_pl,
            algorithm_description_en=algorithm_description_en,
            points_precision=points_precision,
            points_min=points_min,
            points_max=points_max,
        )

    async def update_grade_node(
        self,
        node_id: str,
        name_pl: str | None = None,
        name_en: str | None = None,
        results_visible_to_students: bool | None = None,
        rules_visible_to_students: bool | None = None,
        algorithm: str | None = None,
        variables: str | None = None,
        dependencies: dict[str, str] | None = None,
        algorithm_description_pl: str | None = None,
        algorithm_description_en: str | None = None,
    ) -> None:
        """
        Change the settings of a grade in a test. What is left out stays as it is.

        USOS API: `crstests/change_grade_node_properties <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_properties>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the part of the test with the grade.
        :param name_pl: The Polish name.
        :param name_en: The English name.
        :param results_visible_to_students: Show the results to students.
        :param rules_visible_to_students: Show the rules to students.
        :param algorithm: The source of the algorithm that works out the value.
        :param variables: The variables of the algorithm.
        :param dependencies: The names of other parts of the test in the algorithm, by the ID of the part.
        :param algorithm_description_pl: The Polish description of the algorithm.
        :param algorithm_description_en: The English description of the algorithm.
        """
        await self.connection.post(
            "services/crstests/change_grade_node_properties",
            node_id=node_id,
            name_pl=name_pl,
            name_en=name_en,
            results_visible_to_students=results_visible_to_students,
            rules_visible_to_students=rules_visible_to_students,
            algorithm=algorithm,
            variables=variables,
            dependencies=dependencies,
            algorithm_description_pl=algorithm_description_pl,
            algorithm_description_en=algorithm_description_en,
        )

    async def update_test_permissions(
        self,
        node_id: str,
        permissions: dict[str, list[dict[str, Any]]],
        remove_from_subtree: dict[str, list[dict[str, Any]]] | None = None,
    ) -> None:
        """
        Change who can do what with a test.

        USOS API: `crstests/change_root_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_root_node_permissions>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the root of the test.
        :param permissions: The new permissions by the ID of the user, in the form that the reference describes.
        :param remove_from_subtree: Permissions to take away in all parts below, in the same form.
        """
        await self.connection.post(
            "services/crstests/change_root_node_permissions",
            node_id=node_id,
            set=permissions,
            remove_from_subtree=remove_from_subtree,
        )

    async def update_folder_permissions(
        self,
        node_id: str,
        permissions: dict[str, list[dict[str, Any]]],
        remove_from_subtree: dict[str, list[dict[str, Any]]] | None = None,
    ) -> None:
        """
        Change who can do what with a folder of a test.

        USOS API: `crstests/change_folder_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_folder_node_permissions>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the folder.
        :param permissions: The new permissions by the ID of the user, in the form that the reference describes.
        :param remove_from_subtree: Permissions to take away in all parts below, in the same form.
        """
        await self.connection.post(
            "services/crstests/change_folder_node_permissions",
            node_id=node_id,
            set=permissions,
            remove_from_subtree=remove_from_subtree,
        )

    async def update_task_permissions(
        self,
        node_id: str,
        permissions: dict[str, list[dict[str, Any]]],
        remove_from_subtree: dict[str, list[dict[str, Any]]] | None = None,
    ) -> None:
        """
        Change who can do what with a task of a test.

        USOS API: `crstests/change_task_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_task_node_permissions>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the task.
        :param permissions: The new permissions by the ID of the user, in the form that the reference describes.
        :param remove_from_subtree: Permissions to take away in all parts below, in the same form.
        """
        await self.connection.post(
            "services/crstests/change_task_node_permissions",
            node_id=node_id,
            set=permissions,
            remove_from_subtree=remove_from_subtree,
        )

    async def update_grade_node_permissions(
        self,
        node_id: str,
        permissions: dict[str, list[dict[str, Any]]],
        remove_from_subtree: dict[str, list[dict[str, Any]]] | None = None,
    ) -> None:
        """
        Change who can do what with a grade in a test.

        USOS API: `crstests/change_grade_node_permissions <https://apps.usos.pwr.edu.pl/developers/api/services/crstests/#change_grade_node_permissions>`__, scopes: ``crstests``, ``staff_perspective``.

        :param node_id: ID of the part of the test with the grade.
        :param permissions: The new permissions by the ID of the user, in the form that the reference describes.
        :param remove_from_subtree: Permissions to take away in all parts below, in the same form.
        """
        await self.connection.post(
            "services/crstests/change_grade_node_permissions",
            node_id=node_id,
            set=permissions,
            remove_from_subtree=remove_from_subtree,
        )
