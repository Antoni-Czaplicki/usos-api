from typing import Optional, TypeAlias, TypedDict

from ..models import (
    ClassType,
    Course,
    CourseEdition,
    CourseMatch,
    CourseUnit,
    Page,
    Term,
)
from .base import Fields, Service


class LangDictData(TypedDict, total=False):
    pl: str | None
    en: str | None


class CourseClassTypeDescription(TypedDict, total=False):
    name: LangDictData


CourseClassTypesIndex: TypeAlias = dict[str, CourseClassTypeDescription]
CourseEctsByTerm: TypeAlias = dict[str, dict[str, float | None]]


class CourseService(Service):
    """
    Courses, their editions in a term, their units (lecture, laboratory…) and class groups, and ECTS points.
    """

    async def get_user_courses_ects(self) -> CourseEctsByTerm:
        """
        Get user courses ECTS.

        USOS API: `courses/user_ects_points <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user_ects_points>`__.

        :return: The user courses ECTS.
        """
        response = await self.connection.post("services/courses/user_ects_points")
        return {
            term: {
                course: float(points) if points is not None else None
                for course, points in courses.items()
            }
            for term, courses in response.items()
        }

    async def get_courses(
        self, course_ids: list[str], fields: Optional[list[str]] = None
    ) -> list[Course]:
        """
        Get courses by their IDs.

        USOS API: `courses/courses <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#courses>`__.

        :param course_ids: The IDs of the courses to get.
        :param fields: The fields to include in the response.
        :return: A list of courses.
        """
        if not course_ids:
            return []

        course_ids_str = "|".join(course_ids)
        fields_str = "|".join(fields) if fields else "id|name"

        response = await self.connection.post(
            "services/courses/courses", course_ids=course_ids_str, fields=fields_str
        )

        return [Course.model_validate(course) for course in response.values() if course]

    async def get_user_course_editions(
        self,
        active_terms_only: bool = False,
        ongoing_terms_only: bool = False,
    ) -> list[CourseEdition]:
        """
        Get information on user's courses.

        This is a BETA method. We're looking for beta-testers. Until we find them, there's a substantial probability it won't stay backwards-compatible!
        If you are planning on using this method, please let us know. Then, we will work with you and move it out of beta as soon as we can.

        USOS API: `courses/user <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#user>`__.

        :param active_terms_only: Return only these course editions which are related to the currently active academic terms. Apparently, this parameter does not always work as expected, so you can use `ongoing_terms_only` instead.
        :param ongoing_terms_only: Return only these course editions which are related to the currently ongoing academic terms (filtered locally based on start and finish dates).
        :return: The course editions.
        """
        response = await self.connection.post(
            "services/courses/user",
            fields="course_editions[course_id|course_name|term_id|homepage_url|profile_url|coordinators|lecturers|passing_status|user_groups|grades|attributes]|terms",
            active_terms_only=active_terms_only,
        )

        terms = {term["id"]: Term.model_validate(term) for term in response["terms"]}
        ongoing_terms = {term_id for term_id, term in terms.items() if term.is_ongoing}

        return [
            CourseEdition.model_validate(course_edition)
            for term_id, course_editions in response["course_editions"].items()
            if not ongoing_terms_only or term_id in ongoing_terms
            for course_edition in course_editions
        ]

    async def get_class_types_index(self) -> CourseClassTypesIndex:
        """
        Get class type descriptions indexed by class type ID.

        USOS API: `courses/classtypes_index <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtypes_index>`__.

        :return: A dictionary mapping class type IDs to class type descriptions.
        """
        response: CourseClassTypesIndex = await self.connection.post(
            "services/courses/classtypes_index"
        )
        return response

    async def get_course(
        self,
        course_id: str,
        fields: Fields = None,
    ) -> Course:
        """
        Get a course. For several courses use :meth:`get_courses`.

        USOS API: `courses/course <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course>`__.

        :param course_id: ID of the course.
        :param fields: The fields you want to get.
        :return: The course.
        """
        response = await self.connection.post(
            "services/courses/course", course_id=course_id, fields=fields
        )
        return Course.model_validate(response)

    async def search_courses(
        self,
        lang: str,
        query: str | None = None,
        num: int | None = None,
        start: int | None = None,
        fac_id: str | None = None,
        fac_deep: bool | None = None,
        fields: Fields = None,
    ) -> Page[CourseMatch]:
        """
        Search the courses by name or code.

        USOS API: `courses/search <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#search>`__.

        :param lang: The language of the user, ``pl`` or ``en``.
        :param query: A part of the name or code of the course.
        :param num: The number of results, usually at most 20.
        :param start: The index of the first result, 0 by default.
        :param fac_id: Only courses of the faculty with this ID.
        :param fac_deep: Also courses of the units below this faculty.
        :param fields: The fields you want to get for each course, for example ``id|name|match``.
        :return: The course matches found, one page at a time.
        """
        response = await self.connection.post(
            "services/courses/search",
            lang=lang,
            name=query,
            num=num,
            start=start,
            fac_id=fac_id,
            fac_deep=fac_deep,
            fields=fields,
        )
        return Page[CourseMatch].model_validate(response)

    async def get_course_edition(
        self,
        course_id: str,
        term_id: str,
        fields: Fields = None,
    ) -> CourseEdition:
        """
        Get a course in a term.

        USOS API: `courses/course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition>`__.

        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :param fields: The fields you want to get.
        :return: The course edition.
        """
        response = await self.connection.post(
            "services/courses/course_edition",
            course_id=course_id,
            term_id=term_id,
            fields=fields,
        )
        return CourseEdition.model_validate(response)

    async def get_course_edition_with_units(
        self,
        course_id: str,
        term_id: str,
        fields: Fields = None,
    ) -> CourseEdition:
        """
        Get a course in a term with its course, term and units as objects.

        USOS API: `courses/course_edition2 <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_edition2>`__.

        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :param fields: The fields you want to get.
        :return: The course edition.
        """
        response = await self.connection.post(
            "services/courses/course_edition2",
            course_id=course_id,
            term_id=term_id,
            fields=fields,
        )
        return CourseEdition.model_validate(response)

    async def get_coordinated_course_editions(
        self,
        user_id: str | int | None = None,
        active_terms_only: bool | None = None,
        fields: Fields = None,
    ) -> list[CourseEdition]:
        """
        Get the course editions that a user coordinates.

        USOS API: `courses/coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#coordinator>`__.

        :param user_id: ID of the user; the current user if left out.
        :param active_terms_only: Only course editions from active terms; true if left out.
        :param fields: The fields you want to get.
        :return: The course editions.
        """
        response = await self.connection.post(
            "services/courses/coordinator",
            user_id=user_id,
            active_terms_only=active_terms_only,
            fields=fields,
        )
        return [CourseEdition.model_validate(item) for item in response]

    async def get_course_unit(
        self,
        unit_id: str,
        fields: Fields = None,
    ) -> CourseUnit:
        """
        Get a course unit: the classes of one type in a course edition.

        USOS API: `courses/unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#unit>`__.

        :param unit_id: ID of a unit.
        :param fields: The fields you want to get.
        :return: The course unit.
        """
        response = await self.connection.post(
            "services/courses/unit", unit_id=unit_id, fields=fields
        )
        return CourseUnit.model_validate(response)

    async def get_course_units(
        self,
        unit_ids: list[str],
        fields: Fields = None,
    ) -> dict[str, CourseUnit]:
        """
        Get several course units.

        USOS API: `courses/units <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#units>`__.

        :param unit_ids: The unit IDs.
        :param fields: The fields you want to get.
        :return: The course units by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/courses/units", unit_ids=unit_ids, fields=fields
        )
        return {
            key: CourseUnit.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def get_course_unit_with_groups(
        self,
        course_unit_id: str,
        fields: Fields = None,
    ) -> CourseUnit:
        """
        Get a course unit with its course edition and groups as objects.

        USOS API: `courses/course_unit <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#course_unit>`__.

        :param course_unit_id: ID of the course unit.
        :param fields: The fields you want to get.
        :return: The course unit.
        """
        response = await self.connection.post(
            "services/courses/course_unit", course_unit_id=course_unit_id, fields=fields
        )
        return CourseUnit.model_validate(response)

    async def get_class_type(
        self,
        class_type_id: str,
    ) -> ClassType:
        """
        Get a type of classes.

        USOS API: `courses/classtype <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#classtype>`__.

        :param class_type_id: ID of the type.
        :return: The class type.
        """
        response = await self.connection.post(
            "services/courses/classtype", id=class_type_id
        )
        return ClassType.model_validate(response)

    async def is_participant(
        self,
        course_id: str,
        term_id: str,
    ) -> bool:
        """
        Check if the current user takes part in a course edition.

        USOS API: `courses/is_participant <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_participant>`__.

        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :return: True or False.
        """
        response: bool = await self.connection.post(
            "services/courses/is_participant", course_id=course_id, term_id=term_id
        )
        return response

    async def is_lecturer(
        self,
        course_id: str,
        term_id: str,
        user_id: str | int | None = None,
    ) -> bool:
        """
        Check if a user is a lecturer of a course edition.

        USOS API: `courses/is_lecturer <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_lecturer>`__.

        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :param user_id: ID of the user; the current user if left out.
        :return: True or False.
        """
        response: bool = await self.connection.post(
            "services/courses/is_lecturer",
            course_id=course_id,
            term_id=term_id,
            user_id=user_id,
        )
        return response

    async def is_coordinator(
        self,
        course_id: str,
        term_id: str,
        user_id: str | int | None = None,
    ) -> bool:
        """
        Check if a user is a coordinator of a course edition.

        USOS API: `courses/is_coordinator <https://apps.usos.pwr.edu.pl/developers/api/services/courses/#is_coordinator>`__.

        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :param user_id: ID of the user; the current user if left out.
        :return: True or False.
        """
        response: bool = await self.connection.post(
            "services/courses/is_coordinator",
            course_id=course_id,
            term_id=term_id,
            user_id=user_id,
        )
        return response
