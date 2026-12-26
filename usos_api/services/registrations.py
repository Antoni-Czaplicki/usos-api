from datetime import date
from typing import Any

from ..models import (
    CoursesCart,
    Ranking,
    Registration,
    RegistrationCourse,
    RegistrationRound,
    RegistrationRoundCourse,
    TokenRegistration,
    TokenRegistrationCourse,
    TokenRegistrationRound,
)
from .base import Fields, Service


class RegistrationService(Service):
    """
    Registrations for courses: rounds, the cart, tokens and rankings.
    """

    async def get_user_registrations(
        self, active_only: bool = True, fields: list[str] | None = None
    ) -> list[Registration]:
        """
        Get user registrations.

        USOS API: `registrations/user_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_registrations>`__, scopes: ``studies``.

        :param active_only: Whether to return only active registrations.
        :param fields: Selector of result fields you are interested in (optional, default is specified fields).
        :return: The user registrations.
        """
        response = await self.connection.post(
            "services/registrations/user_registrations",
            fields=fields or None,
            active_only=active_only,
        )
        return [Registration.model_validate(registration) for registration in response]

    async def get_registration(
        self, registration_id: str, fields: list[str] | None = None
    ) -> Registration:
        """
        Get a registration.

        USOS API: `registrations/registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration>`__.

        :param registration_id: The ID of the registration.
        :param fields: Selector of result fields you are interested in (optional, default is specified fields).
        :return: The registration.
        """

        response = await self.connection.post(
            "services/registrations/registration",
            id=registration_id,
            fields=fields or None,
        )
        return Registration.model_validate(response)

    async def register_to_course(
        self,
        round_id: str,
        course_id: str,
        term_id: str,
        user_programme_id: str | None = None,
        user_stage_id: str | None = None,
    ) -> dict[str, Any]:
        """
        Register to a course.

        USOS API: `registrations/register <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#register>`__, scopes: ``studies``.

        :param round_id: Registration round ID.
        :param course_id: Course code.
        :param term_id: Cycle code.
        :param user_programme_id: User program ID (optional).
        :param user_stage_id: User stage ID (optional).
        :return: Empty dict on success.
        """
        response: dict[str, Any] = await self.connection.post(
            "services/registrations/register",
            round_id=round_id,
            course_id=course_id,
            term_id=term_id,
            user_programme_id=user_programme_id or None,
            user_stage_id=user_stage_id or None,
        )
        return response

    async def get_courses_cart(
        self, fields: list[str] | None = None
    ) -> list[CoursesCart]:
        """
        Get user courses cart with registrations information.

        USOS API: `registrations/courses_cart <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#courses_cart>`__.

        :param fields: Selector of result fields you are interested in (optional, default is specified fields).
        :return: A CoursesCartResponse object.
        """
        if fields is None:
            fields = [
                "links",
                "course",
                "term",
                "user_registration_status",
                "is_registration_valid",
                "choice_number",
                "limits",
                "is_linkage_required",
                "registrations_count",
                "registration_status",
                "active_registration_round_id",
            ]
        response = await self.connection.post(
            "services/registrations/courses_cart", fields=fields or None
        )
        return [CoursesCart.model_validate(course) for course in response]

    async def unregister_from_course(
        self,
        round_id: str,
        course_id: str,
        term_id: str,
    ) -> None:
        """
        Unregister from a course.

        USOS API: `registrations/unregister <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#unregister>`__, scopes: ``studies``.

        :param round_id: ID of the round.
        :param course_id: ID of the course.
        :param term_id: ID of the term.
        """
        await self.connection.post(
            "services/registrations/unregister",
            round_id=round_id,
            course_id=course_id,
            term_id=term_id,
        )

    async def get_faculty_registrations(
        self,
        faculty_id: str,
        active_only: bool | None = None,
        user_related: bool | None = None,
        fields: Fields = None,
    ) -> list[Registration]:
        """
        Get the registrations of a faculty.

        USOS API: `registrations/faculty_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_registrations>`__.

        :param faculty_id: ID of the faculty.
        :param active_only: Only active registrations; true if left out.
        :param user_related: Only registrations for the current user.
        :param fields: The fields you want to get.
        :return: The registrations.
        """
        response = await self.connection.post(
            "services/registrations/faculty_registrations",
            faculty_id=faculty_id,
            active_only=active_only,
            user_related=user_related,
            fields=fields,
        )
        return [Registration.model_validate(item) for item in response]

    async def get_registration_rounds(
        self,
        registration_id: str,
        fields: Fields = None,
    ) -> list[RegistrationRound]:
        """
        Get the rounds of a registration.

        USOS API: `registrations/course_registration_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#course_registration_rounds>`__.

        :param registration_id: ID of the registration.
        :param fields: The fields you want to get.
        :return: The registration rounds.
        """
        response = await self.connection.post(
            "services/registrations/course_registration_rounds",
            registration_id=registration_id,
            fields=fields,
        )
        return [RegistrationRound.model_validate(item) for item in response]

    async def get_registration_round(
        self,
        round_id: str,
        fields: Fields = None,
    ) -> RegistrationRound:
        """
        Get a round of a registration.

        USOS API: `registrations/registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round>`__.

        :param round_id: ID of the round.
        :param fields: The fields you want to get.
        :return: The registration round.
        """
        response = await self.connection.post(
            "services/registrations/registration_round", id=round_id, fields=fields
        )
        return RegistrationRound.model_validate(response)

    async def search_rounds(
        self,
        start_date: date,
        end_date: date,
        faculty_id: str | None = None,
        user_related: bool | None = None,
        fields: Fields = None,
    ) -> list[RegistrationRound]:
        """
        Find the rounds of registrations in a period.

        USOS API: `registrations/search_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_rounds>`__.

        :param start_date: Only rounds that end after this day.
        :param end_date: Only rounds that start before this day, at most one month later.
        :param faculty_id: Only rounds of this faculty.
        :param user_related: Only rounds for the current user.
        :param fields: The fields you want to get.
        :return: The registration rounds.
        """
        response = await self.connection.post(
            "services/registrations/search_rounds",
            start_date=start_date,
            end_date=end_date,
            faculty_id=faculty_id,
            user_related=user_related,
            fields=fields,
        )
        return [RegistrationRound.model_validate(item) for item in response]

    async def get_round_courses(
        self,
        round_id: str,
        fields: Fields = None,
    ) -> list[RegistrationRoundCourse]:
        """
        Get the courses of a round with the numbers of places and registered people.

        USOS API: `registrations/registration_round_courses <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_round_courses>`__.

        :param round_id: ID of the round.
        :param fields: The fields you want to get.
        :return: The registration round courses.
        """
        response = await self.connection.post(
            "services/registrations/registration_round_courses",
            registration_round_id=round_id,
            fields=fields,
        )
        return [RegistrationRoundCourse.model_validate(item) for item in response]

    async def get_registration_course(
        self,
        registration_id: str,
        course_id: str,
        term_id: str,
        fields: Fields = None,
    ) -> RegistrationCourse:
        """
        Get a course of a registration.

        USOS API: `registrations/registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#registration_course>`__.

        :param registration_id: ID of the registration.
        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :param fields: The fields you want to get.
        :return: The registration course.
        """
        response = await self.connection.post(
            "services/registrations/registration_course",
            registration_id=registration_id,
            course_id=course_id,
            term_id=term_id,
            fields=fields,
        )
        return RegistrationCourse.model_validate(response)

    async def get_ranking(
        self,
        ranking_code: str,
        fields: Fields = None,
    ) -> Ranking:
        """
        Get a ranking that decides who gets a place.

        USOS API: `registrations/ranking <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#ranking>`__.

        :param ranking_code: The code of the ranking.
        :param fields: The fields you want to get.
        :return: The ranking.
        """
        response = await self.connection.post(
            "services/registrations/ranking", ranking_code=ranking_code, fields=fields
        )
        return Ranking.model_validate(response)

    async def get_user_token_registrations(
        self,
        active_only: bool | None = None,
        fields: Fields = None,
    ) -> list[TokenRegistration]:
        """
        Get the token registrations of the current user.

        USOS API: `registrations/user_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#user_token_registrations>`__, scopes: ``studies``.

        :param active_only: Only active registrations; true if left out.
        :param fields: The fields you want to get.
        :return: The token registrations.
        """
        response = await self.connection.post(
            "services/registrations/user_token_registrations",
            active_only=active_only,
            fields=fields,
        )
        return [TokenRegistration.model_validate(item) for item in response]

    async def get_faculty_token_registrations(
        self,
        faculty_id: str,
        active_only: bool | None = None,
        user_related: bool | None = None,
        fields: Fields = None,
    ) -> list[TokenRegistration]:
        """
        Get the token registrations of a faculty.

        USOS API: `registrations/faculty_token_registrations <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#faculty_token_registrations>`__.

        :param faculty_id: ID of the faculty.
        :param active_only: Only active registrations; true if left out.
        :param user_related: Only registrations for the current user.
        :param fields: The fields you want to get.
        :return: The token registrations.
        """
        response = await self.connection.post(
            "services/registrations/faculty_token_registrations",
            faculty_id=faculty_id,
            active_only=active_only,
            user_related=user_related,
            fields=fields,
        )
        return [TokenRegistration.model_validate(item) for item in response]

    async def get_token_registration(
        self,
        registration_id: str,
        fields: Fields = None,
    ) -> TokenRegistration:
        """
        Get a token registration.

        USOS API: `registrations/token_registration <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration>`__.

        :param registration_id: ID of the token registration.
        :param fields: The fields you want to get.
        :return: The token registration.
        """
        response = await self.connection.post(
            "services/registrations/token_registration",
            id=registration_id,
            fields=fields,
        )
        return TokenRegistration.model_validate(response)

    async def get_token_registration_round(
        self,
        round_id: str,
        fields: Fields = None,
    ) -> TokenRegistrationRound:
        """
        Get a round of a token registration.

        USOS API: `registrations/token_registration_round <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_round>`__.

        :param round_id: ID of the round.
        :param fields: The fields you want to get.
        :return: The token registration round.
        """
        response = await self.connection.post(
            "services/registrations/token_registration_round",
            id=round_id,
            fields=fields,
        )
        return TokenRegistrationRound.model_validate(response)

    async def get_token_registration_course(
        self,
        registration_id: str,
        course_id: str,
        term_id: str,
        fields: Fields = None,
    ) -> TokenRegistrationCourse:
        """
        Get a course of a token registration.

        USOS API: `registrations/token_registration_course <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#token_registration_course>`__.

        :param registration_id: ID of the token registration.
        :param course_id: ID of the course.
        :param term_id: ID of the term.
        :param fields: The fields you want to get.
        :return: The token registration course.
        """
        response = await self.connection.post(
            "services/registrations/token_registration_course",
            registration_id=registration_id,
            course_id=course_id,
            term_id=term_id,
            fields=fields,
        )
        return TokenRegistrationCourse.model_validate(response)

    async def search_token_rounds(
        self,
        start_date: date,
        end_date: date,
        faculty_id: str | None = None,
        user_related: bool | None = None,
        fields: Fields = None,
    ) -> list[TokenRegistrationRound]:
        """
        Find the rounds of token registrations in a period.

        USOS API: `registrations/search_token_rounds <https://apps.usos.pwr.edu.pl/developers/api/services/registrations/#search_token_rounds>`__.

        :param start_date: Only rounds that end after this day.
        :param end_date: Only rounds that start before this day, at most one month later.
        :param faculty_id: Only rounds of this faculty.
        :param user_related: Only rounds for the current user.
        :param fields: The fields you want to get.
        :return: The token registration rounds.
        """
        response = await self.connection.post(
            "services/registrations/search_token_rounds",
            start_date=start_date,
            end_date=end_date,
            faculty_id=faculty_id,
            user_related=user_related,
            fields=fields,
        )
        return [TokenRegistrationRound.model_validate(item) for item in response]
