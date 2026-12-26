from ..exceptions import USOSAPIException
from ..models import (
    EmploymentFunction,
    EmploymentGroup,
    EmploymentPosition,
    LangDict,
    Page,
    Position,
    UserMatch,
)
from ..models.user import User
from .base import Fields, Service


class UserService(Service):
    """
    People: the current user, other students and staff, employment, and photos.
    """

    async def get_user(
        self, user_id: int | None = None, fields: list[str] | None = None
    ) -> User:
        """
        Get a user by their ID or the currently authorized user.

        USOS API: `users/user <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user>`__.

        :param user_id: The ID of the user to get. If None, the currently authorized user will be returned.
        :param fields: The fields to include in the response. Whole list of fields can be found `here <https://apps.usos.pwr.edu.pl/developers/api/services/users/#user>`_.
        :return: The user.
        """

        if fields is None:
            fields = [
                "id",
                "first_name",
                "last_name",
                "sex",
                "email",
                "student_number",
                "student_programmes",
                "student_status",
                "staff_status",
                "has_photo",
                "photo_urls[original]",
            ]  # Default fields
        response = await self.connection.post(
            "services/users/user", user_id=user_id, fields=fields
        )
        if response is None:
            raise USOSAPIException(f"The user {user_id} does not exist.")
        return User.model_validate(response)

    async def get_users(
        self,
        user_ids: list[str] | list[int],
        fields: Fields = None,
    ) -> dict[str, User]:
        """
        Get several users.

        USOS API: `users/users <https://apps.usos.pwr.edu.pl/developers/api/services/users/#users>`__.

        :param user_ids: IDs of the users.
        :param fields: The fields you want to get.
        :return: The users by ID; those that do not exist are left out.
        """
        response = await self.connection.post(
            "services/users/users", user_ids=user_ids, fields=fields
        )
        return {
            key: User.model_validate(value)
            for key, value in response.items()
            if value is not None
        }

    async def search_users(
        self,
        lang: str,
        query: str | None = None,
        among: list[str] | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[UserMatch]:
        """
        Search the users by name.

        USOS API: `users/search2 <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search2>`__.

        :param lang: The language of the user, ``pl`` or ``en``.
        :param query: The text to search for.
        :param among: Groups of people to search: ``all``, ``students``, ``current_students``, ``staff``, ``current_staff``, ``current_teachers``; all if left out.
        :param num: The number of results, usually at most 20.
        :param start: The index of the first result, 0 by default.
        :param fields: The fields you want to get.
        :return: The user matches found, one page at a time.
        """
        response = await self.connection.post(
            "services/users/search2",
            lang=lang,
            query=query,
            among=among,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[UserMatch].model_validate(response)

    async def add_to_search_history(
        self,
        user_id: str | int,
    ) -> None:
        """
        Remember a user, so that searches of the current user show this user first.

        USOS API: `users/search_history_affect <https://apps.usos.pwr.edu.pl/developers/api/services/users/#search_history_affect>`__.

        :param user_id: ID of the user.
        """
        await self.connection.post(
            "services/users/search_history_affect", user_id=user_id
        )

    async def get_staff_index(
        self,
        fac_ids: list[str],
        teachers_only: bool | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[User]:
        """
        Get the staff of faculties.

        USOS API: `users/staff_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#staff_index>`__.

        :param fac_ids: The faculty IDs (usually a single faculty).
        :param teachers_only: Leave out staff who are not active teachers.
        :param num: The number of results, at most 100; 20 if left out.
        :param start: The index of the first result, 0 by default.
        :param fields: The fields you want to get.
        :return: The users found, one page at a time.
        """
        response = await self.connection.post(
            "services/users/staff_index",
            fac_ids=fac_ids,
            teachers_only=teachers_only,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[User].model_validate(response)

    async def get_student_index(
        self,
        programme_ids: list[str] | None = None,
        country_id: str | None = None,
        num: int | None = None,
        start: int | None = None,
        fields: Fields = None,
    ) -> Page[User]:
        """
        Get the students of study programmes.

        USOS API: `users/student_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#student_index>`__.

        :param programme_ids: The programme IDs (usually a single programme).
        :param country_id: ``mine`` for students from the country of the current user; other countries need an administrative key.
        :param num: The number of results, at most 100; 20 if left out.
        :param start: The index of the first result, 0 by default.
        :param fields: The fields you want to get.
        :return: The users found, one page at a time.
        """
        response = await self.connection.post(
            "services/users/student_index",
            programme_ids=programme_ids,
            country_id=country_id,
            num=num,
            start=start,
            fields=fields,
        )
        return Page[User].model_validate(response)

    async def get_employment_functions(
        self,
        user_id: str | int | None = None,
        include_past: str | None = None,
        fields: Fields = None,
    ) -> list[EmploymentFunction]:
        """
        Get the functions of a staff member, for example dean.

        USOS API: `users/employment_functions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_functions>`__.

        :param user_id: ID of the user; the current user if left out.
        :param include_past: ``true``, ``false`` or ``auto``, which adds past functions if you may see them; auto if left out.
        :param fields: The fields you want to get.
        :return: The employment functions.
        """
        response = await self.connection.post(
            "services/users/employment_functions",
            user_id=user_id,
            include_past=include_past,
            fields=fields,
        )
        return [EmploymentFunction.model_validate(item) for item in response]

    async def get_employment_positions(
        self,
        user_id: str | int | None = None,
        include_past: bool | None = None,
        fields: Fields = None,
    ) -> list[EmploymentPosition]:
        """
        Get the positions of a staff member, for example assistant professor.

        USOS API: `users/employment_positions <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_positions>`__.

        :param user_id: ID of the user; the current user if left out.
        :param include_past: Also past positions; needs an administrative key.
        :param fields: The fields you want to get.
        :return: The employment positions.
        """
        response = await self.connection.post(
            "services/users/employment_positions",
            user_id=user_id,
            include_past=include_past,
            fields=fields,
        )
        return [EmploymentPosition.model_validate(item) for item in response]

    async def get_position(
        self,
        position_id: str,
        fields: Fields = None,
    ) -> Position:
        """
        Get a position of staff members.

        USOS API: `users/position <https://apps.usos.pwr.edu.pl/developers/api/services/users/#position>`__.

        :param position_id: ID of a position.
        :param fields: The fields you want to get.
        :return: The position.
        """
        response = await self.connection.post(
            "services/users/position", id=position_id, fields=fields
        )
        return Position.model_validate(response)

    async def get_employment_groups_index(
        self,
        fields: Fields = None,
    ) -> list[EmploymentGroup]:
        """
        Get all employment groups.

        USOS API: `users/employment_groups_index <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_groups_index>`__.

        :param fields: The fields you want to get.
        :return: The employment groups.
        """
        response = await self.connection.post(
            "services/users/employment_groups_index", fields=fields
        )
        return [EmploymentGroup.model_validate(item) for item in response]

    async def get_employment_group(
        self,
        group_id: str,
        fields: Fields = None,
    ) -> EmploymentGroup:
        """
        Get an employment group.

        USOS API: `users/employment_group <https://apps.usos.pwr.edu.pl/developers/api/services/users/#employment_group>`__.

        :param group_id: ID of a group.
        :param fields: The fields you want to get.
        :return: The employment group.
        """
        response = await self.connection.post(
            "services/users/employment_group", id=group_id, fields=fields
        )
        return EmploymentGroup.model_validate(response)

    async def get_photo(
        self,
        user_id: str | int | None = None,
        blank_photo: bool | None = None,
    ) -> bytes:
        """
        Get the photo of a user.

        USOS API: `photos/photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#photo>`__.

        :param user_id: ID of the user; the current user if left out.
        :param blank_photo: Get an empty picture instead of an error if the current user may not see the photo.
        :return: The content of the file.
        """
        return await self.connection.download(
            "services/photos/photo", user_id=user_id, blank_photo=blank_photo
        )

    async def can_see_photo(
        self,
        user_id: str | int | None = None,
    ) -> bool:
        """
        Check if a user has a photo that the current user can see.

        USOS API: `photos/can_see_photo <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#can_see_photo>`__.

        :param user_id: ID of the user; the current user if left out.
        :return: True or False.
        """
        response = await self.connection.post(
            "services/photos/can_see_photo", user_id=user_id
        )
        return bool(response["can_see_photo"])

    async def get_photo_visibility(
        self,
    ) -> LangDict:
        """
        Get a description of who can see the photo of the current user.

        USOS API: `photos/my_photo_visibility <https://apps.usos.pwr.edu.pl/developers/api/services/photos/#my_photo_visibility>`__, scopes: ``photo``.

        :return: One or two sentences for this user.
        """
        response = await self.connection.post("services/photos/my_photo_visibility")
        return LangDict.model_validate(response["desc_for_user"])

    async def change_user(
        self,
        user_id: str | None = None,
        email: str | None = None,
        alternative_email: str | None = None,
        homepage_url: str | None = None,
        phone_numbers: list[str] | None = None,
        mobile_numbers: list[str] | None = None,
        room_id: str | None = None,
        revenue_office_id: str | None = None,
    ) -> None:
        """
        Change the data of a user. An ordinary application can change only ``alternative_email``, with the scope ``edit_user_attrs``; the rest needs an administrative key. What is left out stays as it is.

        USOS API: `users/change <https://apps.usos.pwr.edu.pl/developers/api/services/users/#change>`__.

        :param user_id: ID of the user; the current user if left out.
        :param email: The e-mail address.
        :param alternative_email: The second e-mail address.
        :param homepage_url: The address of the home page.
        :param phone_numbers: The official phone numbers, at most two, only for employees.
        :param mobile_numbers: The mobile phone numbers.
        :param room_id: ID of the office, only for employees.
        :param revenue_office_id: ID of the tax office.
        """
        await self.connection.post(
            "services/users/change",
            user_id=user_id,
            email=email,
            alt_email=alternative_email,
            homepage_url=homepage_url,
            phone_numbers=phone_numbers,
            mobile_numbers=mobile_numbers,
            room_id=room_id,
            revenue_office_id=revenue_office_id,
        )
