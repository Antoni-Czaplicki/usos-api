from datetime import date

from ..models import Activity
from .base import Fields, Service


class TimetableService(Service):
    """
    Timetables of people, rooms, groups and courses.
    """

    async def get_user_timetable(
        self,
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get all activities of the current user, as a student and as a teacher.

        USOS API: `tt/user <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#user>`__, scopes: ``studies``.

        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/user", start=start, days=days, fields=fields
        )
        return [Activity.model_validate(item) for item in response]

    async def get_student_timetable(
        self,
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get the activities related to the studies of the current user.

        USOS API: `tt/student <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#student>`__, scopes: ``studies``.

        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/student", start=start, days=days, fields=fields
        )
        return [Activity.model_validate(item) for item in response]

    async def get_staff_timetable(
        self,
        user_id: str | int | None = None,
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get the public activities of a staff member, by default of the current user.

        USOS API: `tt/staff <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#staff>`__.

        :param user_id: ID of a staff member.
        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/staff", user_id=user_id, start=start, days=days, fields=fields
        )
        return [Activity.model_validate(item) for item in response]

    async def get_room_timetable(
        self,
        room_id: str,
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get the activities in a room.

        USOS API: `tt/room <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#room>`__.

        :param room_id: ID of the room.
        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/room", room_id=room_id, start=start, days=days, fields=fields
        )
        return [Activity.model_validate(item) for item in response]

    async def get_course_edition_timetable(
        self,
        course_id: str,
        term_id: str,
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get the activities of a course in a term.

        USOS API: `tt/course_edition <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_edition>`__.

        :param course_id: ID of the course.
        :param term_id: ID of the term during which the course edition is run.
        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/course_edition",
            course_id=course_id,
            term_id=term_id,
            start=start,
            days=days,
            fields=fields,
        )
        return [Activity.model_validate(item) for item in response]

    async def get_course_editions_timetable(
        self,
        course_editions: list[tuple[str, str]],
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get the activities of several courses.

        USOS API: `tt/course_editions <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#course_editions>`__.

        :param course_editions: The IDs of the course and the term of each course edition.
        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/course_editions",
            course_edition_ids=[key for edition in course_editions for key in edition],
            start=start,
            days=days,
            fields=fields,
        )
        return [Activity.model_validate(item) for item in response]

    async def get_group_timetable(
        self,
        unit_id: str,
        group_number: int,
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get the activities of a class group.

        USOS API: `tt/classgroup <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup>`__.

        :param unit_id: ID of class group's "parent" course unit.
        :param group_number: Group number of the class.
        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/classgroup",
            unit_id=unit_id,
            group_number=group_number,
            start=start,
            days=days,
            fields=fields,
        )
        return [Activity.model_validate(item) for item in response]

    async def get_groups_timetable(
        self,
        groups: list[tuple[str, int]],
        start: date | None = None,
        days: int | None = None,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get the activities of several class groups.

        USOS API: `tt/classgroups <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroups>`__.

        :param groups: The ID of the course unit and the number of each group.
        :param start: The first day; today if left out.
        :param days: The number of days, at most 7; 7 if left out.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/classgroups",
            classgroup_ids=[key for group in groups for key in group],
            start=start,
            days=days,
            fields=fields,
        )
        return [Activity.model_validate(item) for item in response]

    async def get_all_group_activities(
        self,
        unit_id: str,
        group_number: int,
        fields: Fields = None,
    ) -> list[Activity]:
        """
        Get all activities of a class group in the whole term.

        USOS API: `tt/classgroup_dates2 <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates2>`__.

        :param unit_id: ID of class group's "parent" course unit.
        :param group_number: Group number of the class.
        :param fields: The fields you want to get.
        :return: The activities.
        """
        response = await self.connection.post(
            "services/tt/classgroup_dates2",
            unit_id=unit_id,
            group_number=group_number,
            fields=fields,
        )
        return [Activity.model_validate(item) for item in response]

    async def get_group_dates(
        self,
        unit_id: str,
        group_number: int,
    ) -> list[str]:
        """
        Get the dates of all activities of a class group.

        USOS API: `tt/classgroup_dates <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#classgroup_dates>`__.

        :param unit_id: ID of class group's "parent" course unit.
        :param group_number: Group number of the class.
        :return: The dates.
        """
        response: list[str] = await self.connection.post(
            "services/tt/classgroup_dates", unit_id=unit_id, group_number=group_number
        )
        return response

    async def get_calendar_file(
        self,
        user_id: str | int,
        lang: str,
        key: str | None = None,
    ) -> bytes:
        """
        Get the coming activities of a user as an iCalendar file.

        USOS API: `tt/upcoming_ical <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_ical>`__.

        :param user_id: ID of the user. With an access token it has to be the current user.
        :param lang: The language of the user, ``pl`` or ``en``.
        :param key: Optional secret key generated for this user.
        :return: The content of the file.
        """
        return await self.connection.download(
            "services/tt/upcoming_ical", user_id=user_id, lang=lang, key=key
        )

    async def get_calendar_address(
        self,
        lang: str,
    ) -> str:
        """
        Get a private address of the calendar of the current user, for calendar applications.

        USOS API: `tt/upcoming_share <https://apps.usos.pwr.edu.pl/developers/api/services/tt/#upcoming_share>`__, scopes: ``studies``.

        :param lang: The language of the user, ``pl`` or ``en``.
        :return: The address. Whoever has it can read the timetable.
        """
        response = await self.connection.post("services/tt/upcoming_share", lang=lang)
        return str(response["webcal_url"])
