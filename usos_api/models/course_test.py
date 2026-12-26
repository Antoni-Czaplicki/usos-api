from datetime import datetime
from typing import Any, Optional

from .course import CourseEdition
from .exam_report import GradeType, GradeValue
from .group import ClassGroup
from .user import User
from .base import USOSModel, Unconfirmed
from .lang_dict import LangDict


class StudentPoints(USOSModel):
    """
    Class representing the points that a student got in a task of a course test.
    """

    described_by = ("crstests/student_point",)

    points: Unconfirmed[float] | None = None
    automatic_points: Unconfirmed[float] | None = None
    automatic_error: Unconfirmed[dict[str, Any]] | None = None
    comment: Unconfirmed[str] | None = None
    grader: User | None = None
    student: User | None = None
    last_changed: Unconfirmed[datetime] | None = None
    is_editable: bool | None = None


class StudentTestGrade(USOSModel):
    """
    Class representing the grade that a student got in a course test.
    """

    described_by = ("crstests/student_grade",)

    grade_value: GradeValue | None = None
    automatic_grade_value: GradeValue | None = None
    automatic_error: Unconfirmed[dict[str, Any]] | None = None
    is_editable: bool | None = None
    private_comment: Unconfirmed[str] | None = None
    comment: Unconfirmed[str] | None = None
    grader: User | None = None
    last_changed: datetime | None = None
    student: User | None = None


class TaskNodeDetails(USOSModel):
    """
    Class representing what only a task of a course test has.
    """

    described_by = ("crstests/task_node_details",)

    points_min: float | None = None
    points_max: float | None = None
    points_precision: Unconfirmed[int] | None = None
    dependencies: dict[str, Any] | None = None
    variables: str | None = None
    algorithm: str | None = None
    algorithm_description: LangDict | None = None
    students_points: StudentPoints | None = None
    all_students_points: list[StudentPoints] | None = None


class FolderNodeDetails(USOSModel):
    """
    Class representing what only a folder of a course test has.
    """

    described_by = ("crstests/folder_node_details",)

    points_min: Unconfirmed[float] | None = None
    points_max: Unconfirmed[float] | None = None
    students_points: StudentPoints | None = None


class GradeNodeDetails(USOSModel):
    """
    Class representing what only a grade of a course test has.
    """

    described_by = ("crstests/grade_node_details",)

    grade_type: Unconfirmed[GradeType] | None = None
    dependencies: dict[str, Any] | None = None
    variables: str | None = None
    algorithm: str | None = None
    algorithm_description: LangDict | None = None
    students_grade: StudentTestGrade | None = None
    all_students_grades: list[StudentTestGrade] | None = None


class CourseTestNode(USOSModel):
    """
    Class representing a part of a course test. The parts form a tree: folders with tasks and grades.
    """

    described_by = ("crstests/node2",)

    id: str | None = None
    course_test: Optional["CourseTest"] = None
    parent_id: str | None = None
    root_id: str | None = None
    order: int | None = None
    name: LangDict | None = None
    description: LangDict | None = None
    results_visible_to_students: bool | None = None
    rules_visible_to_students: bool | None = None
    type: str | None = None
    my_permissions: list[dict[str, Any]] | None = None
    permissions: dict[str, Any] | None = None
    subnodes: Optional[list["CourseTestNode"]] = None
    subnodes_deep: Optional[list["CourseTestNode"]] = None
    task_node_details: TaskNodeDetails | None = None
    folder_node_details: FolderNodeDetails | None = None
    grade_node_details: GradeNodeDetails | None = None
    stats: Unconfirmed[list["NodeStats"]] | None = None
    students_points: StudentPoints | None = None


class CourseTest(USOSModel):
    """
    Class representing a course test: the tasks, points and grades of a course.
    """

    described_by = ("crstests/course_test",)

    course_edition: CourseEdition | None = None
    is_limited_to_groups: bool | None = None
    class_groups: list[ClassGroup] | None = None
    is_public_template: bool | None = None
    root: CourseTestNode | None = None


class NodeStats(USOSModel):
    """
    Class representing how often a value was given in a part of a course test.
    """

    described_by = ("crstests/node_stats",)

    value: Unconfirmed[str] | None = None
    number_of_values: Unconfirmed[int] | None = None


class AlgorithmResult(USOSModel):
    """
    Class representing the result of a trial run of an algorithm.
    """

    described_by = ("crstests/test_algorithm",)

    result: Unconfirmed[Any] | None = None
    error: dict[str, Any] | None = None


class NodePoints(USOSModel):
    """
    Class representing the points of the current user in one part of a course test.
    """

    described_by = ("crstests/user_points",)

    node_id: str | None = None
    student_id: str | None = None
    grader_id: str | None = None
    points: float | None = None
    last_changed: datetime | None = None
    comment: str | None = None


class NodeGrade(USOSModel):
    """
    Class representing the grade of the current user in one part of a course test.
    """

    described_by = ("crstests/user_grades",)

    node_id: str | None = None
    student_id: str | None = None
    grader_id: str | None = None
    grade: GradeValue | None = None
    last_changed: datetime | None = None
    private_comment: str | None = None
    public_comment: str | None = None
