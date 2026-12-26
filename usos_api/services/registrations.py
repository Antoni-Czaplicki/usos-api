from typing import Any

from ..models import CoursesCart, Registration
from .base import Service


class RegistrationService(Service):
    """
    A service for registration-related operations.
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
